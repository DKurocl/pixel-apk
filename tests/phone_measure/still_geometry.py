"""Extract reproducible geometric landmarks from local Pixel stills; emit numbers only."""
import argparse
import csv
import json
from pathlib import Path

import numpy as np
from PIL import Image

# Approximate interior sample positions and search windows in the original
# 1344 x 2992 capture. Boundaries are discovered from the colour transitions.
# x,y inside feature, and a crop limiting which surface is being identified.
SURFACES = {
    "settings-root": [("search",920,320,(0,190,1344,460)),("account",1030,616,(0,460,1344,735)),("first grouped row",1048,850,(0,730,1344,1199))],
    "settings-group": [("first row",1048,475,(0,330,1344,590)),("middle row",1048,695,(0,584,1344,812)),("last row",1048,2250,(0,2138,1344,2390))],
    "settings-switches": [("upper row",1048,1420,(0,1280,1344,1597)),("lower row",1048,1710,(0,1591,1344,1920))],
    "settings-display": [("first row",1048,630,(0,500,1344,754)),("middle row",1048,845,(0,748,1344,976))],
    "settings-dialog": [("dialog",1080,1400,(45,900,1300,2250))],
    "clock-alarms": [("alarm card",900,650,(0,480,1344,1060)),("floating action",1135,2547,(960,2300,1344,2710))],
    "clock-expanded-editor": [("editor",935,1170,(0,905,1344,2992))],
    "clock-world": [("selected pill",349,2790,(278,2720,530,2880))],
    "clock-timers": [("timer card",1048,650,(0,365,1344,2060)),("selected pill",620,2790,(550,2720,800,2880))],
    "clock-stopwatch": [("start button",1048,1740,(0,1500,1344,1975)),("selected pill",885,2790,(815,2720,1070,2880))],
    "clock-bedtime": [("schedule card",1155,930,(0,370,1344,1114))],
    "clock-time-picker": [("dialog",800,2135,(70,690,1275,2390))],
    "clock-fab": [("floating action",1135,2547,(960,2300,1344,2710))],
}


# Coordinates bracket smooth edges away from text. The radius estimate
# uses a colour projection independent of the connected-component threshold.
CORNERS = {
    "settings-group": ((48,368),(20,405),(180,390)),
    "settings-switches": ((48,1322),(20,1380),(160,1360)),
    "settings-display": ((48,532),(20,589),(180,558)),
    "clock-time-picker": ((216,810),(190,880),(365,855)),
    "clock-fab": ((1056,2440),(1025,2520),(1170,2480)),
    "clock-timers": ((48,404),(22,460),(180,432)),
}


def corner_fit(im, anchor, bg_point, fill_point):
    def rgb(point):
        x,y=point
        return np.median(im[y-2:y+3,x-2:x+3],axis=(0,1))
    paper=rgb(bg_point)
    delta=rgb(fill_point)-paper
    x,y=anchor
    projection=(im[y:y+115,x:x+145]-paper)@delta/(delta@delta)
    fits=[]
    for fraction in (.4,.5,.6):
        edge=[]
        for yy,row in enumerate(projection):
            xs=np.flatnonzero(row>=fraction)
            if len(xs) and 1<xs[0]<125:edge.append((xs[0],yy+.5))
        dx,dy=np.array(edge).T
        candidates=np.arange(5,130,.05)
        rms=np.sqrt(np.mean((np.hypot(dx[:,None]-candidates,dy[:,None]-candidates)-candidates)**2,axis=0))
        k=int(rms.argmin())
        fits.append(dict(fraction=fraction,radius_dp=round(float(candidates[k]/3),3),rms_px=round(float(rms[k]),3)))
    return dict(anchor_px=anchor,background_px=bg_point,fill_px=fill_point,thresholds=fits)


def measure(im, x, y, crop):
    x0,y0,x1,y1=crop
    target=np.median(im[y-3:y+4,x-3:x+4],axis=(0,1))
    diff=np.max(np.abs(im[y0:y1,x0:x1]-target),axis=2)
    fits=[]
    for tolerance in (3,4,5):
        mask=diff<=tolerance
        # An interior icon or text can split a scanline. Take the two exterior
        # transitions, restricted to the same eight-connected component.
        import cv2
        n,labels,stats,_=cv2.connectedComponentsWithStats(mask.astype('uint8'),8)
        index=labels[y-y0,x-x0]
        if not index:continue
        inside=labels==index
        ys=np.flatnonzero(inside[:,x-x0]);xs=np.flatnonzero(inside[y-y0])
        if not len(ys) or not len(xs):continue
        # Small ink islands cannot extend the outline; stats include the rest
        # of this connected surface beyond the central horizontal scanline.
        l,t,w,h=map(int,stats[index,:4]);r=l+w;b=t+h
        if h<12 or w<18:continue
        # Radius from the top-left quarter-circle, using the first boundary
        # pixel of each scanline. Reject clipped corners or poor circular fits.
        points=[]
        for yy in range(t,min(b,t+min(125,h//2))):
            xx=np.flatnonzero(inside[yy,l:r])
            if len(xx) and 1<int(xx[0])<125:points.append((float(xx[0])+.5,float(yy-t)+.5))
        radius=None;residual=None
        if len(points)>=5:
            dx,dy=np.array(points).T
            rr=np.arange(2,152,.25)
            distances=np.hypot(dx[:,None]-rr,dy[:,None]-rr)-rr
            errors=np.sqrt(np.mean(distances**2,axis=0))
            k=int(np.argmin(errors))
            if errors[k] < 1.6:radius=float(rr[k]);residual=float(errors[k])
        fits.append(([l+x0,t+y0,r+x0,b+y0],radius,residual))
    if len(fits)!=3:return None
    bounds=np.array([v[0] for v in fits])
    if np.ptp(bounds,axis=0).max()>3:return None
    l,t,r,b=map(int,np.median(bounds,axis=0))
    clipped=[side for side,hit in zip(('left','top','right','bottom'),(l==x0,t==y0,r==x1,b==y1)) if hit]
    radii=[f[1] for f in fits if f[1] is not None]
    return dict(bounds_px=[l,t,r,b],size_dp=[round((r-l)/3,2),round((b-t)/3,2)],scan_seed_px=[x,y],
        approximate_rgb=target.astype(int).tolist(),clipped=clipped,edge_spread_px=int(np.ptp(bounds,axis=0).max()),
        top_left_radius_dp=round(float(np.median(radii))/3,2) if len(radii)==3 and max(radii)-min(radii)<=3 and not ('top' in clipped or 'left' in clipped) else None)


def picker_surface(im):
    # The dialog has disconnected regions around the time dial. Independently
    # sample through five columns and three rows which span its outer surface.
    x,y=800,2135
    fill=np.median(im[y-2:y+3,x-2:x+3],axis=(0,1))
    errors=np.max(abs(im-fill),axis=2)
    samples=[]
    for threshold in (3,4,5):
        mask=errors<=threshold
        vertical=[np.flatnonzero(mask[740:2380,xx])+740 for xx in (325,570,650,800,1010)]
        horizontal=[np.flatnonzero(mask[yy,150:1195])+150 for yy in (1000,1350,2100)]
        if any(len(v)<2 for v in [*vertical,*horizontal]):raise ValueError("Picker edge not resolved")
        for h in horizontal:
            for v in vertical:samples.append((h[0],v[0],h[-1]+1,v[-1]+1))
    spread=int(np.ptp(samples,axis=0).max())
    if spread>3:raise ValueError("Picker outline depends on threshold")
    l,t,r,b=map(int,np.median(samples,axis=0))
    return dict(bounds_px=[l,t,r,b],size_dp=[(r-l)/3,(b-t)/3],scan_seed_px=[x,y],
        approximate_rgb=fill.astype(int).tolist(),clipped=[],edge_spread_px=spread,top_left_radius_dp=None)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('stills',type=Path);p.add_argument('output',type=Path)
    a=p.parse_args();rows={}
    pts={r['scene']:float(r['actual_pts_s']) for r in csv.DictReader((a.stills/'frames.csv').open())}
    for screen,features in SURFACES.items():
        with Image.open(a.stills/(screen+'.png')) as image:
            if image.size!=(1344,2992):raise ValueError(f'{screen}: wrong viewport')
            rgb=np.asarray(image.convert('RGB'),dtype=np.int16)
        rows[screen]=dict(pts_s=pts[screen],features={k:measure(rgb,x,y,crop) for k,x,y,crop in features})
        if screen=="clock-time-picker":rows[screen]["features"]["dialog"]=picker_surface(rgb)
        if screen in CORNERS:rows[screen]["corner"]=corner_fit(rgb,*CORNERS[screen])
    a.output.write_text(json.dumps(rows,indent=2)+'\n',encoding='utf8')


if __name__=='__main__':main()
