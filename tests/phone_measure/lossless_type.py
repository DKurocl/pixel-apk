"""Fit a font raster to public labels only. Emit fit ranges and measured ink boxes."""
from pathlib import Path
import sys,json
import numpy as np
from PIL import Image,ImageFont,ImageDraw
from text_geometry import trim

LABELS=[
("page title",3,"Display and touch",(241,239,930,334),22),
("section",3,"Brightness",(60,430,409,504),14),
("row title",3,"Brightness level",(80,572,630,642),16),
("summary",3,"22%",(80,642,290,710),14),
("body",6,"These settings help protect your calls, messages and",(50,390,1310,458),16),
("dialog title",4,"Select Private DNS Mode",(130,975,1195,1090),18),
("dialog body",4,"Automatic",(210,1250,700,1370),14),
("button label",4,"Save",(1020,2008,1180,2082),14),
("bar label",18,"World clock",(271,2845,540,2909),11),
("menu item",10,"Clear history",(866,437,1288,540),16),
("snackbar",14,"Alarm deleted",(55,2270,550,2370),14)]
def fit(folder,fontpath):
    results=[]
    for role,id,label,roi,nominal in LABELS:
        a=np.asarray(Image.open(next(folder.glob(f"{id:02}-*.png"))).crop(roi).convert("L"),float)
        dark=id in (3,6) or (id==4 and role!="button label")
        edge=np.percentile(a,1 if dark else 99)
        paper=np.median(a)
        mask=(a<(paper+edge)/2) if dark else (a>(paper+edge)/2)
        l,t,r,b=trim(mask);target=mask[t:b,l:r]; scores=[]
        for size in np.arange(nominal-2,nominal+2.1,.5):
            font=ImageFont.truetype(str(fontpath),round(size*6))
            for weight in range(350,701,50):
                font.set_variation_by_axes([size,weight,0])
                offsets=[font.getlength(label[:i+1])-font.getlength(ch) for i,ch in enumerate(label)]
                for tracking in (0,.1,.25,.5):
                    im=Image.new("L",(int(font.getlength(label)+len(label)*5+32),208))
                    draw=ImageDraw.Draw(im)
                    for i,ch in enumerate(label):draw.text((12+offsets[i]+i*6*tracking,136),ch,font=font,anchor="ls",fill=255)
                    m=np.asarray(im.resize((im.width//2,104),Image.Resampling.LANCZOS))>=128
                    x,y,right,bt=trim(m);m=m[y:bt,x:right]
                    h,w=np.minimum(m.shape,target.shape)
                    inter=np.sum(m[:h,:w]&target[:h,:w]);score=inter/(target.sum()+m.sum()-inter)
                    scores.append((score,size,weight,tracking,68-y))
        best=max(scores);near=[v for v in scores if v[0]>=best[0]-.02]
        results.append(dict(role=role,shot=id,source="png",ink_px=[roi[0]+l,roi[1]+t,roi[0]+r,roi[1]+b],fit_sp=best[1],fit_weight=best[2],fit_tracking_sp=best[3],iou=round(best[0],3),fit_baseline_y_px=roi[1]+t+best[4],weight_range=[min(q[2] for q in near),max(q[2] for q in near)],tracking_range_sp=[min(q[3] for q in near),max(q[3] for q in near)],line_height_dp=20 if role=="body" else None))
    return results

if __name__=="__main__":
    Path(sys.argv[3]).write_text(json.dumps(fit(Path(sys.argv[1]),Path(sys.argv[2])),indent=2)+"\n")
