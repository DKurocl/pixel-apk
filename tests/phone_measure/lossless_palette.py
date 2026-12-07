"""Sample selected flat interior pixels or the most frequent ink after background."""
from collections import Counter
from pathlib import Path
import json,sys
from PIL import Image

# Shot, rectangle and rank in the exact RGB histogram. Antialiasing is retained.
ROLES={
"page":(3,(2,600,38,710),0),"group":(3,(800,570,1010,620),0),
"search":(5,(710,255,1010,380),0),"title":(3,(85,590,495,640),1),
"summary":(3,(88,650,250,692),1),"section":(3,(65,444,305,500),1),
"body":(6,(65,390,1250,460),1),"back":(3,(62,222,176,341),0),
"backInk":(3,(62,222,176,341),2),"onTrack":(3,(1100,838,1145,886),0),
"onThumb":(3,(1175,832,1190,847),0),"onIcon":(3,(1186,847,1213,869),1),
"offTrack":(3,(1182,2335,1227,2372),0),"offThumb":(3,(1120,2323,1131,2335),0),
"offIcon":(3,(1118,2340,1144,2365),1),"offOutline":(3,(1151,2302,1181,2311),0),
"dialog":(4,(700,1800,950,1900),0),"field":(4,(480,1550,800,1570),0),
"button":(4,(1030,2020,1168,2075),0),"buttonInk":(4,(1030,2020,1168,2075),1)}
def run(folder):
    out={}
    for role,(id,roi,rank) in ROLES.items():
        with Image.open(next(folder.glob(f"{id:02}-*.png"))) as im:
            c=Counter(im.convert("RGB").crop(roi).get_flattened_data())
        color,count=c.most_common(rank+1)[rank]
        out[role]=dict(source="png",shot=id,roi_px=roi,rgb=color,matching_pixels=count)
    return out
if __name__=="__main__":
    Path(sys.argv[2]).write_text(json.dumps(run(Path(sys.argv[1])),indent=2)+"\n")
