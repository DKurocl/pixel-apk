"""Fit public interface labels in a private screen recording. Only numerical results are exported."""
import argparse,json
from pathlib import Path

import numpy as np
from PIL import Image,ImageDraw,ImageFont

# Search regions exclude icons, adjacent rows, personal names and notifications.
ROLES=[
    ("page title","settings-display","Display and touch",(241,239,930,334),22),
    ("section","settings-display","Brightness",(60,430,409,504),14),
    ("row title","settings-display","Brightness level",(80,572,630,642),16),
    ("summary","settings-display","60%",(80,642,290,710),14),
    ("bar label","clock-world","World clock",(271,2845,540,2909),11),
]
def trim(a):
    ys,xs=np.where(a)
    if not len(ys):raise ValueError("Missing text ink")
    return (int(xs.min()),int(ys.min()),int(xs.max()+1),int(ys.max()+1))

def model(font,label,track):
    # Work at 2x the phone pixel grid. Use each prefix advance including
    # kerning, then report the baseline relative to the tight ink box.
    tmp=Image.new("L",(1650,310));draw=ImageDraw.Draw(tmp);base=210
    for i,ch in enumerate(label):
        x=12+font.getlength(label[:i+1])-font.getlength(ch)+i*track*6
        draw.text((x,base),ch,font=font,anchor="ls",fill=255)
    sim=np.asarray(tmp.resize((825,155),Image.Resampling.LANCZOS))>=128
    l,t,r,b=trim(sim)
    return sim[t:b,l:r],base/2-t

def fit(path,stills):
    results=[]
    for role,screen,label,box,prior in ROLES:
        im=np.asarray(Image.open(stills/(screen+".png")).crop(box).convert("L"),float)
        bg=np.percentile(im,20);ink=np.percentile(im,98)
        targets=[]
        for fraction in (.4,.5,.6):
            mask=im>=bg+fraction*(ink-bg);l,t,r,b=trim(mask);targets.append((mask[t:b,l:r],l,t,r,b))
        scored=[]
        for sp in np.arange(prior-2,prior+2.01,.25):
            for weight in range(300,751,50):
                font=ImageFont.truetype(str(path),round(sp*6))
                font.set_variation_by_axes([float(sp),weight,0])
                for tr in (0,.1,.2,.3,.4,.5):
                    candidate,offset=model(font,label,tr)
                    actual=targets[1][0]
                    h=min(actual.shape[0],candidate.shape[0]);w=min(actual.shape[1],candidate.shape[1])
                    intersection=np.sum(actual[:h,:w]&candidate[:h,:w]);union=np.sum(actual)+np.sum(candidate)-intersection
                    scored.append((1-intersection/union,sp,weight,tr,offset))
        scored.sort();loss,sp,weight,tr,offset=scored[0]
        close=[q for q in scored if q[0]<=loss+.025];_,l,t,r,b=targets[1]
        results.append(dict(role=role,screen=screen,public_label=label,search_px=box,ink_px=[box[0]+l,box[1]+t,box[0]+r,box[1]+b],
            fit_sp=float(sp),fit_weight=weight,fit_tracking_sp=tr,fit_baseline_y_px=box[1]+t+offset,mask_iou=round(1-float(loss),4),
            plausible_sp=[float(min(q[1] for q in close)),float(max(q[1] for q in close))],
            threshold_extent_spread_px=int(np.ptp([z[1:] for z in targets],axis=0).max())))
    return results
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for name in ("font","stills","output"):p.add_argument(name,type=Path)
    a=p.parse_args();a.output.write_text(json.dumps(fit(a.font,a.stills),indent=2)+"\n")
