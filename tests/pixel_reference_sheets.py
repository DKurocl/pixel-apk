"""Compare rendered Design Lab parts with measured Pixel outlines at 3 px/dp."""
import argparse
import json
import math
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

# Each plate uses an unscaled render. Its top edge is registered to the opaque
# reference surface. Translation is never used to score margins or spacing.
PARTS = {
    "settings-root": ("search", "search"), "settings-group": ("rows", "first row"),
    "settings-switches": ("switches", "upper row"), "settings-display": ("rows", "first row"),
    "settings-dialog": ("dialog", "dialog"), "clock-alarms": ("card", "alarm card"),
    "clock-expanded-editor": ("sheet", "editor"), "clock-world": ("world", "selected pill"),
    "clock-timers": ("card", "timer card"), "clock-stopwatch": ("stopwatch", "selected pill"),
    "clock-bedtime": ("card", "schedule card"), "clock-time-picker": ("dialog", "dialog"),
    "clock-fab": ("action", "floating action"),
}

def outline(image, xy):
    x, y = xy
    im = np.asarray(image.convert("RGB"), dtype=float)
    bg = np.median(im[-32:, :24], axis=(0, 1))
    fg = np.median(im[y-2:y+3, x-2:x+3], axis=(0, 1))
    delta = fg-bg
    if delta @ delta < 24: raise ValueError(f"Missing rendered surface at {xy}")
    mask = ((im-bg) @ delta) / (delta @ delta) >= .5
    def span(line, pos):
        if not line[pos]: raise ValueError(f"Interior sample outside contour at {xy}")
        left = np.flatnonzero(~line[:pos]); right = np.flatnonzero(~line[pos+1:])
        return (int(left[-1])+1 if len(left) else 0, int(right[0])+pos+1 if len(right) else len(line))
    l,r=span(mask[y],x)
    t,b=span(mask[:,x],y)
    # Locate the surface extremes on additional interior scan lines, away
    # from the central icon. A scan through the round end shortens the height.
    if 70 < r-l < 450:
        spans = [span(mask[:,xx], y) for xx in range(l+8,r-8) if mask[y,xx]]
        t=min(a for a,b in spans); b=max(b for a,b in spans)
    points=[]
    for yy, row in enumerate(mask[t:min(b,t+120),l:r]):
        xs=np.flatnonzero(row)
        if len(xs) and 1 < xs[0] < 125: points.append((xs[0], yy+.5))
    radius=None
    if len(points)>=5:
        xx,yy=np.array(points).T
        rs=np.arange(3,135,.05)
        rms=np.mean((np.hypot(xx[:,None]-rs,yy[:,None]-rs)-rs)**2,axis=0)**.5
        i=int(rms.argmin())
        if rms[i]<1.5:radius=float(rs[i])/3
    return [l,t,r,b],radius

def run(src, reference, out):
    out.mkdir(parents=True,exist_ok=True)
    refs=json.loads(reference.read_text(encoding="utf8"))
    seeds={"rows":(1050,150),"switches":(880,175),"card":(1000,148),"search":(950,113),
           "world":(349,65),"stopwatch":(887,65),"action":(108,153),"dialog":(1140,150),"sheet":(1130,145)}
    parts={};report=[]
    for name,seed in seeds.items():
        im=Image.open(src/(name+".png")).convert("RGB")
        if im.width!=1344:raise ValueError(f"{name}: expected density 3, viewport 448 dp")
        parts[name]=(im,*outline(im,seed))
    for screen,(part,feature) in PARTS.items():
        item=refs[screen]; measured=item["features"][feature]
        im,box,rad=parts[part]
        target=measured["bounds_px"] if measured else None
        row={"screen":screen,"part":part,"reference":feature,"kit_bounds_px":box,"kit_radius_dp":round(rad,3) if rad else None}
        if target:
            row["reference_bounds_px"]=target
            if "corner" in item:
                physical=item["corner"]["thresholds"][1]["radius_dp"]
                if rad is None or abs(rad-physical)>1:raise ValueError(f"{screen}: radius {rad} vs {physical}")
                row["radius_error_dp"]=round(rad-physical,3)
            if screen in ("settings-group","settings-display"):
                delta=[(box[0]-target[0])/3, ((box[2]-box[0])-(target[2]-target[0]))/3,
                       ((box[3]-box[1])-(target[3]-target[1]))/3]
                row["gutter_width_height_error_dp"]=delta
                if max(map(abs,delta))>1:raise ValueError(f"{screen}: {delta}")
        report.append(row)
        size=(1400,520);sheet=Image.new("RGB",size,"#14171c");pen=ImageDraw.Draw(sheet)
        try:font=ImageFont.truetype("DejaVuSans.ttf",22)
        except OSError:font=ImageFont.load_default(size=22)
        pen.text((22,12),screen+"  /  "+feature,font=font,fill="white")
        pen.text((22,56),"Design Lab: "+part,font=font,fill="#b6caf6")
        pen.text((720,56),"Pixel: measured contour",font=font,fill="#b6caf6")
        # At 50 percent preview, each dp occupies 1.5 px on both panels.
        top=max(0,box[1]-30)
        left=im.crop((0,top,1344,top+670)).resize((672,335),Image.Resampling.LANCZOS)
        sheet.paste(left,(14,99))
        if target:
            l,t,r,b=target
            outline_panel=Image.new("RGB",(1344,670),"#1c2026");d=ImageDraw.Draw(outline_panel)
            for key,f in item["features"].items():
                if not f:continue
                x0,y0,x1,y1=f["bounds_px"]; y0+=30-t;y1+=30-t
                curve=0
                if key==feature and "corner" in item:curve=item["corner"]["thresholds"][1]["radius_dp"]
                elif f["top_left_radius_dp"] is not None:curve=f["top_left_radius_dp"]
                # Draw measured edges and the measured top-left arc only.
                radpx=round(3*curve)
                d.line((x0+radpx,y0,x1-1-max(0,radpx),y0),fill="#d5deea",width=3)
                d.line((x0,y0+radpx,x0,y1-1-radpx),fill="#d5deea",width=3)
                d.line((x1-1,y0+radpx,x1-1,y1-1-radpx),fill="#d5deea",width=3)
                d.line((x0+radpx,y1-1,x1-1-radpx,y1-1),fill="#d5deea",width=3)
                if radpx:d.arc((x0,y0,x0+2*radpx,y0+2*radpx),180,270,fill="#d5deea",width=3)
            sheet.paste(outline_panel.resize((672,335),Image.Resampling.LANCZOS),(713,99))
            detail=f"Reference {target}, kit {box} px"
            if "radius_error_dp" in row:detail+=f"   |   radius error {row['radius_error_dp']:+.3f} dp"
        else:detail="Reference contour unresolved at three thresholds."
        pen.text((22,456),detail,font=font,fill="white")
        sheet.save(out/(screen+".png"))
    (out/"geometry.json").write_text(json.dumps(report,indent=2)+"\n",encoding="utf8")
    for r in report:print(r)

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for name in ("src","reference","out"):p.add_argument(name,type=Path)
    a=p.parse_args();run(a.src,a.reference,a.out)
