"""Measure destination replacement by PTS; exclude status, navigation and tab bar."""
import argparse
import json
from pathlib import Path

import numpy as np
from frames import frames


def measure(clip, start, end, roi):
    pts, images = frames(str(clip), start, end, scale=.25)
    if len(images) < 3:
        raise ValueError("Insufficient frames in interval")
    x, y, right, bottom = (int(v / 4) for v in roi)
    stack = np.asarray(images, dtype=np.float32)[:, y:bottom, x:right]
    old, new = stack[0], stack[-1]
    delta = new - old
    mask = np.abs(delta) >= 12
    if mask.sum() < 64:
        raise ValueError("Insufficient contrast between endpoints")
    d = delta[mask]
    diff = stack[:, mask] - old[mask]
    phase = np.sum(diff * d, axis=1) / np.sum(d * d)
    residue = np.sqrt(np.mean((diff - phase[:, None] * d)**2, axis=1))
    rows = [{"pts_s": round(float(t), 6), "projected_fraction": round(float(p), 4),
             "rms_gray": round(float(r), 3)} for t, p, r in zip(pts, phase, residue)]
    # A stable destination must remain above the arrival threshold.
    last_old = np.where(phase <= .1)[0][-1]
    first_new = np.where(np.minimum.accumulate(phase[::-1])[::-1] >= .9)[0][0]
    return {"source": "video", "clip": clip.stem, "roi_px": roi, "contrast_pixels": int(mask.sum()),
        "classification": "measured PTS and luma, computed projection and threshold interval",
        "last_old_s": rows[last_old]["pts_s"], "stable_new_s": rows[first_new]["pts_s"],
        "interval_ms": round(float((pts[first_new] - pts[last_old]) * 1000), 2),
        "intervening_frames": int(first_new - last_old - 1), "frames": rows}


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("clip", type=Path)
    ap.add_argument("start", type=float)
    ap.add_argument("end", type=float)
    ap.add_argument("--roi", type=int, nargs=4, default=[40, 210, 1304, 2420])
    ap.add_argument("--output", type=Path, required=True)
    args = ap.parse_args()
    result = measure(args.clip, args.start, args.end, args.roi)
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print({key: value for key, value in result.items() if key != "frames"})
