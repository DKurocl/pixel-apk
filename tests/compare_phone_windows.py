"""Measure generated popup, dialog, sheet, held tab and Back films against the phone."""
import csv
import json
from pathlib import Path
import sys

import numpy as np
from PIL import Image
from compare_phone_motion import clock, compare, crossing, luma, read_frames

def first_after(t,v,level):
    for i in range(1,len(t)):
        if v[i-1] < level <= v[i]:
            return float(np.interp(level,v[i-1:i+1],t[i-1:i+1]))
    raise ValueError(f"Missing threshold {level}")

def role_windows(base,phone,out,details):
    for role in ("menu","dialog","editor"):
        folder=base/"window-films"/role
        frames=json.loads((folder/"frames.json").read_text());t=clock(frames);v=[];prev=None;heights=[]
        first=next(r["t_ms"] for r in frames if r["window"]);changed=0
        for f in frames:
            if not f["window"]:v.append(np.nan);continue
            with Image.open(folder/f["file"]) as im:a=np.asarray(im.convert("RGBA"))
            changed+=prev is not None and not np.array_equal(a,prev)
            prev=a
            if role=="menu":
                # The popup has rounded corners. Sample its actual backdrop each frame.
                rgb = a[:, :, :3].astype(float)
                contrast = np.max(np.abs(rgb - rgb[0, 0]), axis=2)
                ys,xs=np.where(contrast>2)
                v.append(xs.max()-xs.min()+1 if len(xs) else 0)
                heights.append(int(np.ptp(ys)) + 1 if len(ys) else 0)
            elif role=="editor":
                mid=a.shape[1]//2;ys=np.flatnonzero((a[:,mid,3]>200)&(a[:,mid,0]>15))
                v.append(ys[0]/3 if len(ys) else a.shape[0]/3)
            else:v.append(float(np.median(a[:,:,3]))/255)
        v=np.asarray(v);vis=np.isfinite(v)
        details[role]={"first_present_ms":first,"changed_window_frames":int(changed),"samples":len(frames)}
        if role=="dialog":
            details[role].update(phone_open_10_to_90_ms=68,phone_close_90_to_10_ms=76,
                system_compositor_gain="unavailable from the Compose dialog window",kit_window_opaque_frames=int(np.sum(v==1)))
        elif role=="menu":
            ref=np.array([list(map(float,l.split()[1:])) for l in (phone/"calculator-menu.txt").read_text().splitlines()[1:] if l.startswith("menu ")])
            ref=ref[(ref[:,0]>=12.987)&(ref[:,0]<=13.38)]
            extent = np.column_stack([v[vis], heights])
            if tuple(extent[-1]) != (588, 780) or np.any(np.diff(extent, axis=0) < -1):
                raise AssertionError(f"Menu contour or opening direction changed: {extent.tolist()}")
            details[role]["rest_width_height_px"] = extent[-1].astype(int).tolist()
            details[role]["peak_overrun_xy_px"] = (extent.max(axis=0) - extent[-1]).astype(int).tolist()
            size=v/v[-1];width=ref[:,3]/588
            if max(size[vis])-min(size[vis])<.1:raise ValueError("Missing menu opening")
            po=first_after(ref[:,0]*1000,width,.8);ko=first_after(t[vis],size[vis],.8)
            compare("menu.width-at-reference-size",ref[:,0]*1000,width*196,t[vis],size[vis]*196,po,ko,1,"computed dp at 196 dp",out)
        else:
            ref=np.loadtxt(phone/"clock-editor.txt",skiprows=1)
            ref=ref[(ref[:,0]>=1.95231)&(ref[:,0]<=2.46)&(ref[:,2]>=20)]
            remaining=(ref[:,1]-997)/3;kit=v[vis]-v[-1];kt=t[vis]
            # Align both moving sheets at the same distance from their resting edge.
            po=first_after(ref[:,0]*1000,-remaining,-100);ko=first_after(kt,-kit,-100)
            compare("editor.remaining-y",ref[:,0]*1000,remaining,kt,kit,po,ko,1,"dp",out)
    folder=base/"phone-films/tab-hold";frames=read_frames(folder);t=clock(frames)
    before=luma(folder/"before.png");width=[];intensity=[]
    for f in frames:
        im=luma(folder/f"{f['index']:04}.png")
        diff=(im-before)[18:114,321:489]
        # The central glyph is present throughout; use only the pill's clear bands.
        diff[12:84,48:120]=0
        ys,xs=np.where(diff>2)
        width.append((xs.max()-xs.min()+1)/3 if len(xs) else 0);intensity.append(float(np.clip(diff,0,None).sum()))
    details["ripple"]={"max_width_dp":max(width),"phone_width_50_ms":76,"phone_width_90_ms":127,"phone_fade_98_to_2_ms":349}
    if max(width)>1 and max(intensity)>0:
        ref=np.loadtxt(phone/"clock-tab-press.txt",skiprows=1);ref=ref[(ref[:,0]>=4.89104)&(ref[:,0]<=5.2)]
        ko=next(at for at,w in zip(t,width) if w>0)
        compare("ripple.visible-width",ref[:,0]*1000,ref[:,1]/3,t,width,4891.04,ko,1,"dp",out)
    else:details["ripple"]["status"]="no observable ripple pixels under virtual clock"
    # Stable holds use the whole plateau in each physical recording.
    data=np.genfromtxt(phone/"settings-holds.csv",delimiter=",",names=True)
    for scene,role,start,end in [(0,"left",5.5,7.8),(1,"left",23.40,24.20),(2,"right",35.05,35.60)]:
        fold=base/"phone-films"/("hold-"+role);f=read_frames(fold);t=clock(f)
        k=np.array([v["values"]["foreground"]["scale"] for v in f]);x=np.array([v["values"]["foreground"]["offsetXdp"] for v in f])
        hold=(t>=64)&(t<=192)
        window=data[(data["scene"]==scene)&(data["pts_s"]>=start)&(data["pts_s"]<=end)&(data["ecc"]>=.9)]
        if not len(window) or np.ptp(k[hold])>1e-5:raise ValueError("Missing stable Back plateau")
        for tag,observed,kit in [("scale-width",window["sx"]*448,k[hold].mean()*448),("center-x",window["center_x_dp"],x[hold].mean())]:
            for at,val in zip(window["pts_s"],observed):out.append([f"hold-{scene}.{tag}",round(at*1000,3),None,"dp",round(val,4),round(kit,4),round(kit-val,4),1,abs(kit-val)<=1])
        af=t>=192;progress=(k[af]-k[hold].mean())/(1-k[hold].mean())
        kit_ms=first_after(t[af],progress,.9)-first_after(t[af],progress,.01)
        physical_ms=[117,125,125][scene]
        details["cancel-"+str(scene)]={"kit_1_to_90_ms":round(kit_ms,2),"phone_1_to_90_ms":physical_ms,"error_ms":round(kit_ms-physical_ms,2)}
    for key in ("cancel-0", "cancel-1", "cancel-2"):
        if abs(details[key]["error_ms"])>1000/120:raise AssertionError(f"Cancel timing outside one phone frame: {key}")
    if any(not row[-1] for row in out if row[0].startswith("hold-")):
        raise AssertionError("Full hold exceeds 1 dp")
    return details

def run(base,phone,dest):
    rows=[];details=role_windows(base,phone,rows,{})
    with (dest/"window-motion.csv").open("w",newline="") as f:
        w=csv.writer(f);w.writerow(["scenario","phone_pts_ms","aligned_age_ms","unit","phone","kit","kit_minus_phone","tolerance","within"]);w.writerows(rows)
    for name in sorted(set(r[0] for r in rows)):
        g=[r for r in rows if r[0]==name];details[name]={"within":int(sum(bool(r[-1]) for r in g)),"samples":len(g),"max_abs_error":round(max(abs(r[6]) for r in g),4)}
    print(json.dumps(details,indent=2));(dest/"window-motion.json").write_text(json.dumps(details,indent=2)+"\n")
if __name__=="__main__":run(*map(Path,sys.argv[1:]))
