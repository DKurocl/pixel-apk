"""Fit black scrims and candidate pressed ink mixtures in gamma-coded RGB."""
from pathlib import Path
from collections import Counter
import json,sys
import numpy as np
from PIL import Image
def analyse(folder):
    def image(n):
        return Image.open(next(folder.glob(f"{n:02}-*.png"))).convert("RGB")
    def rgb(n,box):
        return np.array(Counter(image(n).crop(box).get_flattened_data()).most_common(1)[0][0])
    def model(a,b,ink):
        d=ink-a
        alpha=float((b-a)@d/(d@d))
        return dict(rest=a.tolist(),pressed=b.tolist(),assumed_layer=ink.tolist(),computed_alpha=round(alpha,4),max_channel_residual=float(max(abs(b-np.rint(a+d*alpha)))))
    page=(4,650,35,710); card=(700,580,925,750)
    scrims={name:model(rgb(base,roi),rgb(top,roi),np.zeros(3,int)) for name,base,top,roi in [
        ("dns",3,4,page),("picker",19,12,page),("sheet-page",19,13,page),("sheet-card",19,13,card)]}
    layers={}
    for name,base,top,off,on,ink in [
        ("settings",3,3,(600,578,815,715),(600,1650,815,1800),[48,50,59]),
        ("clock-card",19,11,card,card,[228,229,240]),
        ("number",7,9,(710,1991,810,2020),(710,1991,810,2020),[228,229,240]),
        ("operator",9,7,(1033,1991,1137,2020),(1033,1991,1137,2020),[228,229,240]),
        ("overflow",7,10,(1209,269,1235,292),(1209,269,1235,292),[169,170,181])]:
        layers[name]=model(rgb(base,off),rgb(top,on),np.array(ink))
    roi=(680,1968,997,2274)
    count=int(np.any(np.asarray(image(8).crop(roi))!=np.asarray(image(9).crop(roi)),axis=2).sum())
    return dict(source="png",scrims=scrims,inferred_press_models=layers,key_roi=roi,changed_pixels_08_09=count)
if __name__=="__main__":
    Path(sys.argv[2]).write_text(json.dumps(analyse(Path(sys.argv[1])),indent=2)+"\n")
