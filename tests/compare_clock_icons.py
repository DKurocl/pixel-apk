"""Compare optical motion in Clock tab icons at the original presentation times."""
import csv
import json
from pathlib import Path
import sys

import numpy as np
from PIL import Image, ImageFilter
from phone_measure.globe_ink import COLUMNS, coverage

GLYPHS={"alarm":"alarm","world":"language","timer":"hourglass_empty","stopwatch":"timer","bedtime":"bedtime"}

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/".agents/skills/pixel-apk/scripts"))
from bar_timing import matches_clock

def glyph_image(folder, index):
    with Image.open(folder/f"{index:04}.png") as frame:
        if frame.size != (540, 192):
            raise ValueError(f"Unexpected Clock film geometry {frame.size}")
        return frame.crop((369, 30, 441, 102)).convert("L")

def phase(folder):
    frames=json.loads((folder/"frames.json").read_text())["frames"]
    times=np.array([r["t_ms"] for r in frames])
    ink=next(i for i,r in enumerate(frames) if r["values"]["tab:Next"]["selected"])
    masks=[]
    for r in frames:
        glyph = glyph_image(folder, r["index"])
        binary = glyph.point(lambda v:255 if v>135 else 0)
        masks.append(np.asarray(binary.filter(ImageFilter.GaussianBlur(1)),dtype=float)/255)
    distances=np.abs(np.diff(masks,axis=0)).sum(axis=(1,2))
    distances[:ink]=0
    measured=np.r_[0,np.cumsum(np.maximum(0,distances-1))]
    if measured[-1]<30:return times-times[ink],np.zeros(len(times)),None,None
    measured/=measured[-1]
    start,end=np.searchsorted(measured,[.025,.975])
    return times-times[ink],measured,int(times[start]-times[ink]),int(times[end]-times[ink])

def compare_globe_ink(folder, source, out):
    frames = json.loads((folder/"frames.json").read_text())["frames"]
    origin = next(r["t_ms"] for r in frames if r["values"]["tab:Next"]["selected"])
    samples = []
    for frame in frames:
        image = np.asarray(glyph_image(folder, frame["index"]))
        samples.append([frame["t_ms"]-origin, *coverage(image)])

    columns = ["age_from_label_ms", *COLUMNS]
    with (out/"globe-ink-film.csv").open("w", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(columns)
        writer.writerows(samples)
    with source.open() as stream:
        observations = list(csv.DictReader(stream))
    summary = []
    def metrics(rows):
        resting = [r["ink50_px"] for r in rows if r["age_from_label_ms"] >= 500]
        moving = [r["ink50_px"] for r in rows if 0 <= r["age_from_label_ms"] <= 450]
        return {"settled_px": float(np.median(resting)), "peak_px": max(moving),
                "min_open_px": min(min(r["upper_clear_px"], r["lower_clear_px"]) for r in rows)}
    target = [dict(zip(columns, row)) for row in samples]
    kit = metrics(target)
    for event in sorted({r["event"] for r in observations}):
        rows = [{k: float(r[k]) for k in columns} for r in observations if r["event"] == event]
        phone = metrics(rows)
        if any(r["width_px"] != 60 or r["height_px"] != 60 for r in [*rows, *target]):
            raise AssertionError("Globe silhouette changed")
        # Separate regression limits for ink coverage and a filled-in polar opening.
        ok = (all(abs(kit[k]-phone[k]) <= .03*phone[k] for k in ("settled_px", "peak_px"))
              and kit["min_open_px"] >= .8*phone["min_open_px"])
        summary.append({"event": event, "phone": phone, "kit": kit, "pass": ok})
    if len(summary) != 2:
        raise ValueError("Expected both independent globe recordings")
    (out/"globe-ink-comparison.json").write_text(json.dumps(summary, indent=2)+"\n")
    for row in summary:
        print("Globe ink", row)
    return all(row["pass"] for row in summary)

def compare(root,refs,out):
    out.mkdir(exist_ok=True,parents=True)
    measured=json.loads((refs/"summary.json").read_text());results=[]
    for event in measured:
        name=event["event"];role=name.split("-")[-1];times,values,start,end=phase(root/GLYPHS[role])
        row={"event":name,"kit_start_ms":start,"kit_end_ms":end}
        if event.get("shape_status") or start is None:
            row["verdict"]="unresolved shape change";results.append(row);continue
        with (refs/(name+".csv")).open() as stream:points=list(csv.DictReader(stream))
        ages=np.array([float(p["age_from_label_ms"]) for p in points]);p=np.array([float(r["cumulative_shape_change"]) for r in points])
        keep=(ages>=0)&(ages<=min(times[-1],max(event["shape_end_ms"],end)+16))
        kit=np.interp(ages[keep],times,values);phone=p[keep]
        with (out/(name+".csv")).open("w",newline="") as stream:
            w=csv.writer(stream);w.writerow(["phone_pts_s","age_ms","phone_phase","kit_phase","difference"])
            for r,age,x,y in zip(np.array(points)[keep],ages[keep],phone,kit):w.writerow([r["pts_s"],age,round(x,5),round(y,5),round(y-x,5)])
        row.update(phone_start_ms=event["shape_start_ms"],phone_end_ms=event["shape_end_ms"],
                   start_error_ms=round(start-event["shape_start_ms"],3),end_error_ms=round(end-event["shape_end_ms"],3),
                   phase_rms=round(float(np.mean((kit-phone)**2)**.5),4),threshold_spread_ms=event["threshold_spread_ms"])
        row["timing_within_phone_frame"]=max(abs(row["start_error_ms"]),abs(row["end_error_ms"]))<=1000/120
        results.append(row)
    (out/"icon-comparison.json").write_text(json.dumps(results,indent=2)+"\n")
    for r in results:print(r)
    for folder in GLYPHS.values():
        frames=json.loads((root/folder/"frames.json").read_text())["frames"]
        starts=[next(f["t_ms"] for f in frames if check(f["values"])) for check in (
            lambda v:v["tab:Next"]["selected"],lambda v:v["symbol:"+folder]["fill"]>.01,
            lambda v:v["tab:Next"]["opacity"]>.04)]
        print("Measured family onset (label, icon, capsule)",folder,starts)
        if not matches_clock(*starts):raise AssertionError("Family tab timing against Clock")
    ink_pass = compare_globe_ink(root/"language", refs/"globe-ink.csv", out)
    globes = [r for r in results if r["event"].endswith("-world")]
    if len(globes) != 2 or any(abs(r["start_error_ms"]) > 1000/120 for r in globes):
        raise AssertionError("Globe onset outside one recorded phone frame")
    timed = [r for r in results if r["event"].endswith(("-timer", "-stopwatch"))]
    if len(timed) != 3 or not all(r.get("timing_within_phone_frame") for r in timed):
        raise AssertionError("Hourglass or stopwatch timing outside one recorded phone frame")
    sweeps = [r for r in results if r["event"].endswith(("-world", "-stopwatch"))]
    if len(sweeps) != 3 or not all(r.get("phase_rms", 1) <= .03 for r in sweeps) or not ink_pass:
        raise AssertionError("Clock sweep or globe ink regression")
if __name__=="__main__":compare(*map(Path,sys.argv[1:]))
