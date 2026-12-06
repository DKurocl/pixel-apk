"""Measure Clock tab motion from VFR frames. No artwork or pixels are exported."""
import argparse,csv,subprocess
from pathlib import Path

import numpy as np
from scipy.ndimage import gaussian_filter
from scipy.optimize import minimize_scalar

def clipped(t):return np.clip(t,0,1)
def cubic(x,a,b,c,d):
    t=np.linspace(0,1,1025);u=1-t
    return np.interp(clipped(x),3*u*u*t*a+3*u*t*t*c+t**3,3*u*u*t*b+3*u*t*t*d+t**3)
def emphasized(x):
    z=clipped(x);left=.166666
    return np.where(z<left,.4*cubic(z/left,.05/left,0,.133333/left,.06/.4),
        .4+.6*cubic((z-left)/(1-left),(.208333-left)/(1-left),.42/.6,(.25-left)/(1-left),1))
def damped(t,z):
    t=np.maximum(t,0)
    if z==1:return 1-np.exp(-t)*(1+t)
    w=np.sqrt(1-z*z);return 1-np.exp(-z*t)*(np.cos(w*t)+z/w*np.sin(w*t))

def trace(clip):
    meta=subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','frame=best_effort_timestamp_time','-of','csv=p=0',str(clip)],text=True)
    t=np.array([float(v) for v in meta.split()])
    raw=subprocess.check_output(['ffmpeg','-v','error','-i',str(clip),'-vf','crop=1344:192:0:2728','-fps_mode','passthrough','-enc_time_base','1:1000000','-f','rawvideo','-pix_fmt','gray','-'])
    frames=np.frombuffer(raw,dtype=np.uint8).reshape(-1,192,1344)
    if len(t)!=len(frames) or np.any(np.diff(t)<=0):raise ValueError('PTS/frame count')
    return t,frames

def analyse(clip,out):
    t,im=trace(clip); xs=np.array([134,403,672,941,1210])
    # The selected pill has a stable bright interior above its central glyph.
    pill=np.array([np.median(im[:,23:28,x-3:x+4],axis=(1,2)) for x in xs]).T
    chosen=np.argmax(pill,axis=1)
    boundaries=np.flatnonzero(np.r_[True,np.diff(chosen)!=0,True])
    runs=[(s,e,int(chosen[s])) for s,e in zip(boundaries,boundaries[1:]) if t[e-1]-t[s]>.36 and np.median(pill[s:e,chosen[s]])>43]
    names=('alarm','world','timer','stopwatch','bedtime')
    out.mkdir(parents=True,exist_ok=True); summaries=[]
    for (a,b,prev),(c,d,new) in zip(runs,runs[1:]):
        if prev==new or t[c]-t[b-1]>.30:continue
        # Exclude the modal editor closing over the Clock bar. Both endpoint
        # surfaces must already have its unobscured resting background level.
        rest=np.median(im[[b-1,d-1],5:10,50:65],axis=(1,2))
        if np.any(abs(rest-24)>3):continue
        ids=np.flatnonzero((t>=t[c]-.12)&(t<=min(t[d-1],t[c]+.65)))
        times=t[ids];cx=xs[new]
        raw=im[ids,:,cx-92:cx+92].astype(float); local=pill[ids,new]
        # Scalar projections for label ink and local pill contrast.
        label=raw[:,124:167,12:-12];first=label[:1];last=np.median(label[-3:],axis=0)
        diff=last-first;den=np.sum(diff**2)
        if den<4000:continue
        lp=np.sum((label-first)*diff,axis=(1,2))/den
        airborne=np.flatnonzero(lp>.5)
        if not len(airborne):continue
        k=airborne[0];inktime=times[k]
        base=float(np.median(local[:max(1,k)]));final=float(np.median(local[-3:]))
        if final-base<8:continue
        pp=(local-base)/(final-base)
        pillk=next((j for j in range(k,len(pp)) if pp[j]>.08),None)
        if pillk is None:continue
        # Shape is the bright glyph within its 24 dp square. The surrounding
        # ripple and changing pill level are below the three ink thresholds.
        stats=[]
        for threshold in [115,135,155]:
            masks=gaussian_filter((raw[:,29:103,55:129]>threshold).astype(np.float32),(0,1,1))
            dist=np.abs(np.diff(masks,axis=0)).sum(axis=(1,2))
            noise=np.percentile(dist[-min(4,len(dist)):],80)
            energy=np.maximum(dist-max(noise,1),0)
            energy[:k]=0  # omit outline-to-filled jump at the ink change
            phase=np.r_[0,np.cumsum(energy)]
            if phase[-1]<30:break
            phase/=phase[-1]
            start=int(np.searchsorted(phase,.025));end=int(np.searchsorted(phase,.975))
            if end<=start:break
            stats.append((start,end,phase))
        if len(stats)!=3:
            summaries.append(dict(event=f"{clip.stem.split('-')[2]}-{round(inktime*1000)}-{names[prev]}-{names[new]}",
                ink_s=round(inktime,5),pill_ms=round((times[pillk]-inktime)*1000,2),
                shape_status="unresolved across thresholds"))
            continue
        start,end,phase=stats[1]
        models={'standard':lambda u:cubic(u,.2,0,0,1),'emphasized':emphasized,'spring-standard':lambda u:damped(u*6,1),'spring-expressive':lambda u:damped(u*6,.9)}
        age=(times-times[start])*1000; active=(age>=0)&(times<=times[end])
        scores={}
        for key,curve in models.items():
            def mse(ms):return float(np.mean((curve(np.maximum(0,age[active])/ms)-phase[active])**2))
            fit=minimize_scalar(mse,bounds=(40,1500),method='bounded');scores[key]=round(np.sqrt(fit.fun),4)
        key=f'{clip.stem.split("-")[2]}-{round(inktime*1000)}-{names[prev]}-{names[new]}'
        with (out/(key+'.csv')).open('w',newline='') as stream:
            wr=csv.writer(stream);wr.writerow(['pts_s','age_from_label_ms','label_projection','pill_projection','cumulative_shape_change'])
            for v in zip(times,(times-inktime)*1000,lp,pp,phase):wr.writerow([round(float(n),5) for n in v])
        summaries.append(dict(event=key,ink_s=round(inktime,5),pill_ms=round((times[pillk]-inktime)*1000,2),
            shape_start_ms=round((times[start]-inktime)*1000,2),shape_end_ms=round((times[end]-inktime)*1000,2),
            threshold_spread_ms=round(max(np.ptp([times[s[i]] for s in stats]) for i in [0,1])*1000,2),
            rms=scores))
    return summaries

if __name__=='__main__':
    import json
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('out',type=Path);p.add_argument('clips',type=Path,nargs='+');a=p.parse_args()
    results=[row for path in a.clips for row in analyse(path,a.out)]
    (a.out/'summary.json').write_text(json.dumps(results,indent=2)+'\n');print(json.dumps(results))
