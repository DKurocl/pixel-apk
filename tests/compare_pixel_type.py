"""Compare real Compose text metrics to the measured video contours."""
from pathlib import Path
import json,sys
import numpy as np
from PIL import Image

def run(src,reference,out):
    source=json.loads((src/"type.json").read_text());refs=json.loads(reference.read_text())
    with Image.open(src/"type.png") as im:image=np.asarray(im.convert("L"),dtype=float)
    rows=[]
    for ref in refs:
        role=ref["role"];v=source[role];l,t,r,b=map(round,v["bounds_px"]);roi=image[t:b,l:r]
        low,high=np.percentile(roi,[20,98]);yy,xx=np.where(roi>=(low+high)/2)
        if high-low<10 or not len(xx):raise ValueError(f"Missing native text: {role}")
        ink=[int(xx.min()+l),int(yy.min()+t),int(xx.max()+l+1),int(yy.max()+t+1)]
        a=ref["ink_px"];diff=[round(((ink[i+2]-ink[i])-(a[i+2]-a[i]))/3,3) for i in range(2)]
        row={"role":role,"kit_ink_px":ink,"size_sp":v["size_sp"],"line_height_sp":v["line_height_sp"],
             "weight":v["weight"],"tracking_sp":v["tracking_sp"],"ink_width_height_error_dp":diff,
             "phone_fitted_sp_interval":ref["plausible_sp"],"phone_fit_mask_iou":ref["mask_iou"]}
        # Register rows to their top edge, bar labels to the bar top. Physical
        # baselines are inferred from the font fit, not read from Android.
        if role in ("row title","summary","bar label"):
            tag,y=("type-bar",2728) if role=="bar label" else ("type-row",532)
            kit=(v["baseline_px"]-source[tag][1])/3
            target=(ref["fit_baseline_y_px"]-y)/3
            row.update(kit_baseline_dp=round(kit,3),phone_fitted_baseline_dp=round(target,3),baseline_error_dp=round(kit-target,3))
        if role in ("page title","section"):
            geom=json.loads(reference.with_name("google-spacing.json").read_text())
            group=geom["settings-display"]["features"]["first row"]["bounds_px"][1]
            target=(group-ref["fit_baseline_y_px"])/3
            actual=(source["type-row"][1]-v["baseline_px"])/3
            row.update(phone_inferred_baseline_to_group_dp=round(target,3),kit_baseline_to_group_dp=round(actual,3))
            if abs(target-actual)>1:raise AssertionError((role,"baseline to group",target,actual))
            if role=="page title":
                measured=(group-ref["ink_px"][3])/3
                rendered=(source["type-row"][1]-ink[3])/3
                row.update(phone_measured_ink_gap_dp=measured,kit_measured_ink_gap_dp=round(rendered,3))
                if abs(measured-rendered)>1:raise AssertionError(("title ink gap",measured,rendered))
        rows.append(row)
    out.write_text(json.dumps(rows,indent=2)+"\n")
    for r in rows:print(r)
if __name__=="__main__":run(*map(Path,sys.argv[1:]))
