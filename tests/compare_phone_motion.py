"""Sample rendered movies at phone PTS. Per-axis errors remain visible at fixed tolerances."""
from pathlib import Path
import csv
import json
import sys

import numpy as np
from PIL import Image

def read_frames(folder):
    return json.loads((folder/"frames.json").read_text())["frames"]

def clock(rows):
    return np.array([r["t_ms"] for r in rows],float)

def crossing(t,v,level):
    for i in range(1,len(t)):
        if v[i-1]<=level<v[i]:
            return float(t[i-1]+(t[i]-t[i-1])*(level-v[i-1])/(v[i]-v[i-1]))
    raise ValueError(f"Curve never crosses {level}")

def compare(name,pts,measured,t,kit,phone_zero,kit_zero,tolerance,unit,rows,mask=None):
    age=pts-phone_zero
    valid=(age+kit_zero>=t[0]) & (age+kit_zero<=t[-1])
    if mask is not None:valid &= mask
    sampled=np.interp(age[valid]+kit_zero,t,kit)
    if not valid.any():raise ValueError(f"No common observations for {name}")
    for at,ms,observed,value in zip(pts[valid],age[valid],measured[valid],sampled):
        error=value-observed
        rows.append([name,round(at,3),round(ms,3),unit,round(observed,4),round(value,4),round(error,4),tolerance,abs(error)<=tolerance])

def luma(file):
    with Image.open(file) as im:return np.asarray(im.convert("L"),float)

def page(film,phone,out):
    ref=np.loadtxt(phone/"settings-open.txt",skiprows=1)
    rows=[r for r in read_frames(film/"page-forward") if all(k in r["values"] for k in ("page:Child","page:root"))]
    t=clock(rows); child=[r["values"]["page:Child"] for r in rows]
    k=np.array([p["opacity"] for p in child]);a=ref[:,4]
    # Anchor once per transition by crossing half foreground contrast. This
    # measures trajectory, not latency from the hidden physical input event.
    pt=ref[:,0]*1000; po=crossing(pt,a,.5);ko=crossing(t,k,.5)
    reliable=(a>.1)&(a<.9)&(abs(ref[:,2]-ref[:,1]-96)<=1)&(ref[:,6]-ref[:,5]>1)
    for name,remote,local,eps,unit in [
        ("page-open.child-x",ref[:,2],[p["offsetXdp"] for p in child],1,"dp"),
        ("page-open.parent-x",ref[:,1],[r["values"]["page:root"]["offsetXdp"] for r in rows],1,"dp"),
        ("page-open.child-alpha",a,k,.05,"alpha")]:
        compare(name,pt,remote,t,local,po,ko,eps,unit,out,reliable)
    return {"alignment":"half foreground contribution","phone_pts_ms":po,"film_ms":ko}

def switches(film,extra,phone,out):
    data=np.loadtxt(phone/"settings-switch.txt",skiprows=1)
    turns=[];high=True
    for pts,score,x,_,_ in data:
        if score<85:continue
        if (high and x<124) or (not high and x>155):
            turns.append((pts,high));high=not high
    if len(turns)!=6:raise ValueError("Expected six measured switch traversals")
    for i,(pts,decreasing) in enumerate(turns):
        data2=data[(data[:,0]>pts-.215)&(data[:,0]<pts+.220)&(data[:,1]>=85)]
        pt=data2[:,0]*1000
        remote=(169.5-data2[:,2])/3 if decreasing else (data2[:,2]-109.5)/3
        folder=extra/"switch-off" if decreasing else film/"switch-toggle"
        rows=read_frames(folder);t=clock(rows);x=np.array([r["values"]["thumb"]["centerXdp"] for r in rows])
        progress=abs(x-x[0]);ko=crossing(t,progress,10);po=crossing(pt,remote,10)
        compare(f"switch-{i+1}",pt,remote,t,progress,po,ko,1,"dp",out)

def bar(film,phone,out):
    with (phone/"clock-pill.txt").open() as f:ref=list(csv.DictReader(f,delimiter=" ",skipinitialspace=True))
    rows=read_frames(film/"tab-bar");t=clock(rows)
    ko=next(r["t_ms"] for r in rows if r["values"]["tab:Apps"]["selected"])
    for layer,tag in [("old","tab:Home"),("new","tab:Apps")]:
        data=[r for r in ref if r["layer"]==layer];pt=np.array([float(r["pts_s"])*1000 for r in data])
        for field,key,tol,unit in [("affine_width_dp","widthDp",1,"dp"),("affine_alpha","opacity",.05,"alpha")]:
            y=np.array([float(r[field]) for r in data]);v=np.array([r["values"][tag][key] for r in rows])
            contrast=np.array([float(r["affine_alpha"]) for r in data])
            compare("clock-pill-"+layer+"."+key,pt,y,t,v,5778.17,ko,tol,unit,out,
                    np.isfinite(y)&((contrast>.15) if unit=="dp" else np.full(len(y),True)))

def splash(extra,phone,out):
    folder=extra/"launch-content";fr=read_frames(folder);t=clock(fr)
    settled=luma(folder/"after.png");paper=float(np.median(settled));ys,xs=np.nonzero(abs(settled-paper)>60)
    top,bottom=ys.min()-2,ys.max()+3;left,right=xs.min()-2,xs.max()+3
    glyph=(settled-paper)[top:bottom,left:right];g2=np.sum(glyph**2);loc=[];gain=[]
    for r in fr:
        img=luma(folder/f"{r['index']:04}.png")-paper
        cand=np.array([np.sum(glyph*img[top+dy:bottom+dy,left:right])/g2 for dy in range(66)])
        i=int(cand.argmax());gain.append(cand[i]);loc.append(i/3)
    data=[l.split() for l in (phone/"clock-launch-content.txt").read_text().splitlines()[1:] if l.startswith("title ")]
    a=np.array([list(map(float,r[1:])) for r in data]);pt=a[:,0]*1000
    po=2214.18;valid=(a[:,1]>=.85)&(a[:,2]>=.07)
    compare("launch.title-y",pt,a[:,3],t,loc,po,0,1,"dp",out,valid)
    compare("launch.title-gain",pt,a[:,2],t,gain,po,0,.05,"gain",out,valid)

def snackbar(film,phone,out):
    folder=film/"snackbar-in";fr=read_frames(folder);t=clock(fr)
    final=luma(folder/"after.png");bg=float(np.median(final[:3,:]))
    def geometry(im):
        middle=im.shape[0]//2
        row=im[middle]
        # The centre of this one-label snackbar is uninterrupted panel fill.
        centre=len(row)//2
        surface=float(np.median(row[centre-3:centre+4]))
        if abs(surface-bg)<3:return 0,0
        xs=np.flatnonzero((row-bg)/(surface-bg)>.5)
        region=im[middle-18:middle+20,int(xs[0]+.035*len(row)):int(xs[0]+.21*len(row))]
        # Measure glyph contrast for either ink polarity, relative to its fill.
        ink_contrast=np.max(np.abs(np.percentile(region,[1,99])-surface))
        return float(xs[-1]-xs[0]+1),float(ink_contrast)
    w0,c0=geometry(final)
    if min(w0,c0)<=0:raise ValueError("Snackbar text/surface missing")
    v=np.array([geometry(luma(folder/f"{r['index']:04}.png")) for r in fr])
    a=np.loadtxt(phone/"clock-snackbar.txt",skiprows=1);pt=a[:,0]*1000
    # Fitted glyph contrast and rendered glyph contrast both refer to settled
    # text. Their half-gain crossing supplies one landmark for this scene.
    ok=(pt>=4412)&(a[:,2]>=.75);g=v[:,1]/c0
    po=crossing(pt[ok],a[ok,4],.5);ko=crossing(t,g,.5)
    compare("snackbar.text-gain",pt,a[:,4],t,g,po,ko,.05,"gain",out,ok)
    compare("snackbar.width-fraction",pt,a[:,1]/1296,t,v[:,0]/w0,po,ko,1/432,"fraction of final width",out,ok)

def main(base,phone,out):
    film=base/"film";extra=base/"phone-films";out.mkdir(parents=True,exist_ok=True);rows=[]
    origin=page(film,phone,rows);switches(film,extra,phone,rows);bar(film,phone,rows);splash(extra,phone,rows);snackbar(film,phone,rows)
    with (out/"phone-motion.csv").open("w",newline="") as f:
        w=csv.writer(f);w.writerow(["scenario","phone_pts_ms","aligned_age_ms","unit","phone","kit","kit_minus_phone","tolerance","within"]);w.writerows(rows)
    summary={}
    for name in sorted(set(r[0] for r in rows)):
        group=[r for r in rows if r[0]==name]
        summary[name]={"within":sum(bool(r[-1]) for r in group),"samples":len(group),"max_abs_error":round(max(abs(r[6]) for r in group),4)}
        print(name,summary[name])
    for axis in ("child-x", "parent-x", "child-alpha"):
        result = summary["page-open."+axis]
        if result["samples"] != 6 or result["within"] != 6:
            raise AssertionError(f"Page-open {axis} outside tolerance at the measured timestamps")
    for i,minimum in enumerate([35,35,37,34,37,34],1):
        row=summary[f"switch-{i}"]
        if row["samples"] < minimum or row["within"] != row["samples"]:
            raise AssertionError(f"Switch {i}: intermediate position outside 1 dp or missing film coverage")
    (out/"phone-motion.json").write_text(json.dumps({"page_origin":origin,"scenarios":summary},indent=2)+"\n")
if __name__=="__main__":main(*map(Path,sys.argv[1:]))
