"""Compare source-timed prototype geometry with registered Pixel frames at their actual PTS."""
import csv
import json
import math
import sys
from bisect import bisect_left
from pathlib import Path


def sample(frames, t, key):
    times = [f["t_ms"] for f in frames]
    i = bisect_left(times, t)
    if i == 0 or i == len(times):
        return None
    left, right = frames[i - 1:i + 1]
    if right["t_ms"] - left["t_ms"] > 16.01:
        raise ValueError("Uncalibrated film gap")
    def values(f):
        v = f["values"]
        if key == "foreground":
            if "page:Child" not in v:
                return None
            a = v[key]
            return a["scale"], a["offsetXdp"], a["opacity"]
        a = v.get("under:root")
        if a is None:
            if "page:root" in v and "page:Child" not in v:
                return 1., 0., 1.
            return None
        return a["scale"], a["offsetXdp"], 1 - a["shadeOpacity"]
    a, b = values(left), values(right)
    if a is None or b is None:
        return None
    frac = (t-left["t_ms"])/(right["t_ms"]-left["t_ms"])
    return tuple(v + (w-v)*frac for v,w in zip(a,b))


def compare(root, phone):
    for name in ("b1", "b2"):
        frames = json.loads((root / ("pixel-"+name) / "frames.json").read_text())["frames"]
        release = max(f["t_ms"] for f in frames if not f["values"]["gesture"]["released"])
        rows = list(csv.DictReader((phone / (name+".csv")).open(encoding="utf8")))
        print(f"### Pixel {name.upper()}\n")
        print("Age from inferred release. Phone and film values are scale/X dp/gain. Closing opacity is film-only. Width error = 448 dp times scale error. Fixed +16 ms column evaluates the same phone time one render frame later.\n")
        print("| PTS s | Age ms | Layer | Phone | Film at event age | Width/X error dp | Film at +16 ms | Width/X error dp (+16) |")
        print("| --- | --- | --- | --- | --- | --- | --- | --- |")
        counts = {}
        for row in rows:
            age=float(row["age_ms"])
            for key, label, prefix in [("foreground","close","c"),("under:root","enter","e")]:
                if not row[prefix+"_scale"] or float(row[prefix+"_cc"]) <= (.95 if prefix=="c" else .96):
                    continue
                actual=(float(row[prefix+"_scale"]),float(row[prefix+"_x_dp"]))
                gain=row.get("e_gain","") if prefix=="e" else ""
                phone_value=f"{actual[0]:.4f}/{actual[1]:.1f}/"+(gain or "-")
                cols=[]
                for shift in (0,16):
                    v=sample(frames,release+age+shift,key)
                    if v is None:
                        cols+=["unavailable","-"]
                        continue
                    dw,dx=(v[0]-actual[0])*448,v[1]-actual[1]
                    data=counts.setdefault((label,shift),[])
                    data.append((dw,dx))
                    cols += [f"{v[0]:.4f}/{v[1]:.1f}/{v[2]:.3f}",f"{dw:+.1f}/{dx:+.1f}"]
                print("| "+" | ".join([row["pts_s"],f"{age:.1f}",label,phone_value,*cols])+" |")
        for (layer, shift),d in counts.items():
            passed=sum(max(abs(w),abs(x))<=1 for w,x in d)
            rms=lambda i: math.sqrt(sum(r[i]**2 for r in d)/len(d))
            print(f"\n{name} {layer}, fixed shift +{shift} ms: {passed}/{len(d)} inside 1 dp for both width and centre; width RMS {rms(0):.2f} dp, centre RMS {rms(1):.2f} dp.")
        print()


if __name__ == "__main__":
    compare(Path(sys.argv[1]),Path(sys.argv[2]))
