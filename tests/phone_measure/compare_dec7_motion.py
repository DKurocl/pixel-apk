"""Compare kit film measurements at the original December 7 presentation times."""
import csv
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from compare_phone_motion import compare, crossing


def bedtime(folder, refs, rows):
    film = json.loads((folder / "frames.json").read_text())["frames"]
    origin = next(r["t_ms"] for r in film if r["values"]["tab:Next"]["selected"])
    age = np.array([r["t_ms"] - origin for r in film])
    areas = []
    for r in film:
        with Image.open(folder / f"{r['index']:04}.png") as frame:
            region = frame.convert("L").crop((380,22,413,48))
            areas.append(int((np.asarray(region) >= 135).sum()))
    a = np.array(areas)
    idx = np.flatnonzero(a >= 6)
    if not len(idx) or idx[-1] + 1 >= len(age):
        raise RuntimeError("Missing visible start or settled end of Bedtime Z")
    data = np.genfromtxt(refs / "bedtime.csv", delimiter=",", names=True)
    data = data[data["threshold"] == 135]
    for start in [0.994244,4.587456,8.120511,12.346833]:
        visit = data[(data["pts_s"] >= start-.01) & (data["pts_s"] < start+.88)]
        pt = 1000 * (visit["pts_s"] - start)
        count = visit["mark_area_px"]
        active = np.flatnonzero(count >= 6)
        phone = pt[active[0]], pt[active[-1]+1]
        kit = age[idx[0]], age[idx[-1]+1]
        print("Bedtime Z, measured optical start/end ms, phone and kit", start, phone, kit)
        if max(abs(float(o)-float(k)) for o,k in zip(phone,kit)) > 24:
            raise AssertionError("Bedtime Z outside cross-render timing envelope")
        compare("bedtime.area",visit["pts_s"]*1000,count,age,a,start*1000,0,12,"px",rows)


def window(name, reports, refs, rows):
    role = "menu" if name=="065410" else "editor"
    folder = reports / "window-films" / role
    frames = json.loads((folder / "frames.json").read_text())
    t, values = [], []
    for r in frames:
        if not r["window"]:
            continue
        with Image.open(folder / r["file"]) as im:
            a = np.asarray(im.convert("RGBA"))
        t.append(r["t_ms"])
        if role == "menu":
            delta = np.max(np.abs(a[:,:,:3].astype(float) - a[0,0,:3]),axis=2)
            y,x = np.where(delta > 2)
            values.append((np.ptp(x)+1)/3 if len(x) else 0)
        else:
            col = a[:,a.shape[1]//2]
            shown = np.flatnonzero((col[:,3]>200) & (col[:,0]>15))
            values.append((shown[0] if len(shown) else len(col))/3)
    pt = np.genfromtxt(refs / (name + ".csv"), delimiter=",", names=True)
    if role == "menu":
        pt = pt[(pt["pts_s"]>2.48)&(pt["pts_s"]<2.88)]
        phone, local, level = pt["menu_visible_w_px"]/3, np.asarray(values), 140
    else:
        pt = pt[(pt["pts_s"]>1.03)&(pt["pts_s"]<1.53)&(pt["handle_y_px"]<2670)&(pt["handle_luma_score"]>25)]
        phone = -(pt["handle_y_px"]-1196)/3
        local = -(np.asarray(values)-values[-1])
        level = -75
    times = pt["pts_s"]*1000
    po,ko = crossing(times,phone,level),crossing(t,local,level)
    compare(role+".opening",times,phone,np.asarray(t),local,po,ko,3,"dp on 8px phone grid",rows)


def main(reports, refs, out):
    rows=[]
    bedtime(reports/"clock-films"/"bedtime",refs,rows)
    for tag in ("065410","065140"):
        window(tag,reports,refs,rows)
    with out.open("w",newline="") as f:
        writer=csv.writer(f)
        writer.writerow(["scenario","pts_ms","age_ms","unit","phone","kit","error","tolerance","within"])
        writer.writerows(rows)
    for name in sorted(set(r[0] for r in rows)):
        subset=[r for r in rows if r[0]==name]
        print(name,"within diagnostic tolerance",sum(bool(r[-1]) for r in subset),"/",len(subset))


if __name__=="__main__":
    main(*map(Path,sys.argv[1:]))
