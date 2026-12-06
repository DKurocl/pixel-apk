"""Compare optical motion in Clock tab icons at the original presentation times."""
import csv
import json
from pathlib import Path
import sys

import numpy as np
from PIL import Image, ImageFilter

GLYPHS={"alarm":"alarm","world":"language","timer":"hourglass_empty","stopwatch":"timer","bedtime":"bedtime"}

def phase(folder):
    frames=json.loads((folder/"frames.json").read_text())["frames"]
    times=np.array([r["t_ms"] for r in frames])
    ink=next(i for i,r in enumerate(frames) if r["values"]["tab:Next"]["selected"])
    masks=[]
    for r in frames:
        with Image.open(folder/f"{r['index']:04}.png") as frame:
            # 180 dp, two tabs. Sample the 24 dp glyph of the second.
            if frame.size!=(540,192):raise ValueError(f"Unexpected Clock film geometry {frame.size}")
            glyph=frame.crop((369,30,441,102)).convert("L")
            binary=glyph.point(lambda v:255 if v>135 else 0)
            masks.append(np.asarray(binary.filter(ImageFilter.GaussianBlur(1)),dtype=float)/255)
    distances=np.abs(np.diff(masks,axis=0)).sum(axis=(1,2))
    distances[:ink]=0
    measured=np.r_[0,np.cumsum(np.maximum(0,distances-1))]
    if measured[-1]<30:return times-times[ink],np.zeros(len(times)),None,None
    measured/=measured[-1]
    start,end=np.searchsorted(measured,[.025,.975])
    return times-times[ink],measured,int(times[start]-times[ink]),int(times[end]-times[ink])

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
if __name__=="__main__":compare(*map(Path,sys.argv[1:]))
