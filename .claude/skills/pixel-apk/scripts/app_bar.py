"""Measure an app's incoming tab from a cropped, calibrated Compose film."""
import argparse
import json
from pathlib import Path

import numpy as np
from PIL import Image

HISTORY=[(66,32),(75,36),(84,41),(93,44),(101,46),(109,47),(118,49),(127,50),(143,53),(159,54),(185,55.7),(193,56)]

def analyse(folder):
    meta=json.loads((folder/"capture.json").read_text());d=meta["density"];times=meta["times_ms"]
    if len(times)<3 or times!=sorted(set(times)):raise ValueError("Nonmonotone or incomplete film")
    widths=[];alpha=[];lab=[]
    with Image.open(folder/f"{times[-1]}.png") as end:
        final=np.array(end.convert("RGB"),float);height,width=final.shape[:2]
    cx=width//2;cy=round(22*d);edge=max(1,round(2*d));gutter=round(32*d)
    if cx<gutter or height<48*d:raise ValueError("Incoming tab crop is too small")
    paper=np.median(final[cy-edge:cy+edge,cx-gutter:cx-gutter+edge],axis=(0,1))
    fill=np.median(final[round(8*d):round(10*d),cx-edge:cx+edge],axis=(0,1))
    delta=fill-paper
    if delta@delta<24:raise ValueError("Insufficient settled pill contrast")
    for t in times:
        with Image.open(folder/f"{t}.png") as im:rgb=np.array(im.convert("RGB"),float)
        if rgb.shape!=final.shape:raise ValueError("Frame dimensions changed")
        band=rgb[round(40*d):round(57*d)]
        if not lab:old=band.copy()
        lab.append(float(np.abs(band-old).mean()))
        a=float(np.median((rgb[round(8*d):round(10*d),cx-edge:cx+edge]-paper)@delta/(delta@delta)))
        alpha.append(a);w=None
        if a>.04:
            row=rgb[cy,cx-gutter:cx+gutter+1]-paper
            levels=row@delta/(delta@delta)
            clean=np.max(np.abs(row-levels[:,None]*delta),axis=1)<3.5
            xs=np.flatnonzero((np.abs(np.arange(len(row))-gutter)>=8*d)&clean&(levels>=.5*a)&(levels<=1.05))
            if len(xs)>1 and xs[0]<gutter<xs[-1]:w=(xs[-1]-xs[0]+1)/d
        widths.append(w)
    label=next((t for t,v in zip(times,lab) if v>max(lab[-1]*.5,.04)),None)
    visible=next((t for t,a in zip(times,alpha) if a>.04),None)
    if label is None or visible is None:raise ValueError("Missing tab selection or capsule")
    # Width is undefined until the surface has enough contrast. Interpolate only
    # between two measured samples and retain non-observable samples explicitly.
    def table(kit_origin,physical_origin):
        result=[]
        for age,width in HISTORY:
            at=kit_origin+age-physical_origin
            pair=next(((i,i+1) for i in range(len(times)-1) if times[i]<=at<=times[i+1]),None)
            w=None
            if pair:
                i,j=pair
                if at==times[i]:w=widths[i]
                elif at==times[j]:w=widths[j]
                elif widths[i] is not None and widths[j] is not None:w=float(np.interp(at,times[i:j+1],widths[i:j+1]))
            result.append({"clock_ms":age,"kit_ms":at,"clock_dp":width,"kit_dp":None if w is None else round(w,3),"within":None if w is None else bool(abs(w-width)<=1)})
        return result
    return {"ink_ms":label,"first_visible_ms":visible,"visible_delay_ms":visible-label,"samples":len(times),
        "common_ink_origin":table(label,0),"first_visible_origin":table(visible,26),
        "motion_origin":"Not identifiable from a fully transparent surface; the numeric family probe supplies this origin."}

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("film",type=Path);p.add_argument("--json",type=Path);a=p.parse_args()
    result=analyse(a.film);s=json.dumps(result,indent=2)
    print(s)
    if a.json:a.json.write_text(s+"\n",encoding="utf8")
