"""Measure connected flat surfaces in owner PNGs. Export only coordinates and fitted numbers."""
from pathlib import Path
import sys,json
import cv2
import numpy as np
from PIL import Image
from still_geometry import corner_fit

# Interior seeds. Opposite corners can have different radii; fit only top-left.
PARTS = {
3: {"display-first":(1050,630),"display-second":(1050,843),"checked-track":(1110,850),"checked-thumb":(1180,838),"off-track":(1205,2350),"off-thumb":(1124,2326),"back-disc":(96,250)},
4: {"dns-light":(800,1800),"dns-field":(800,1550),"dns-save":(1110,2002)},
5: {"root-search":(920,320),"root-account":(1030,616),"root-first":(1048,850)},
6: {"security-first":(1000,910)},
10: {"menu":(900,415)},
12: {"picker":(300,1500),"dial":(650,2040)},
13: {"editor":(870,1420),"editor-row":(900,1900),"editor-delete":(85,2787),"editor-save":(1160,2770),"day-chip":(270,1515)},
14: {"snackbar":(850,2268),"snackbar-fab":(1180,2472)},
15: {"swipe-delete":(810,643)},
16: {"stopwatch-action":(1050,1710),"stopwatch-bar":(300,2900)},
17: {"timer-card":(1120,605),"timer-bar":(300,2900)},
18: {"world-bar":(300,2900)},
19: {"alarm-card":(820,653),"alarm-fab":(1140,2475),"alarm-bar":(300,2900),"alarm-pill":(85,2760)},
20: {"dns-dark":(820,1800)}}

def run(folder):
    result={}
    for number,seeds in PARTS.items():
        im=np.asarray(Image.open(next(folder.glob(f"{number:02}-*.png"))).convert("RGB"))
        if im.shape!=(2992,1344,3):raise ValueError(number)
        for name,(x,y) in seeds.items():
            rgb=im[y,x]
            mask=cv2.inRange(im,rgb,rgb)
            _,_,_,(l,t,w,h)=cv2.floodFill(mask,None,(x,y),127)
            radius=None
            if l>=6 and t>=6 and w>18 and h>18:
                ys,xs=np.nonzero(mask[t:t+min(128,h//2),l:l+min(160,w//2)]==127)
                edge=[(min(xs[ys==dy])+.5,dy+.5) for dy in np.unique(ys) if min(xs[ys==dy])>1]
                if len(edge)>=5:
                    dx,dy=np.array(edge).T
                    rr=np.arange(2,160,.1)
                    rms=np.mean((np.hypot(dx[:,None]-rr,dy[:,None]-rr)-rr)**2,axis=0)**.5
                    i=rms.argmin()
                    if rms[i]<1.6:radius=round(rr[i]/3,2)
            result[name]=dict(source="png",shot=number,seed_px=[x,y],bounds_px=[l,t,l+w,t+h],size_dp=[round(w/3,3),round(h/3,3)],flat_rgb=rgb.tolist(),fitted_corner_dp=radius)
    return result

if __name__=="__main__":
    Path(sys.argv[2]).write_text(json.dumps(run(Path(sys.argv[1])),indent=2)+"\n")
