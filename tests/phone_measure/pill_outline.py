"""Extract only the numeric reference for the Dec 5 Clock pill at rest and in flight."""

import argparse
import json
import sys
from pathlib import Path

import numpy as np

from frames import nearest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from compare_pill_outline import profile


def measure(clip):
    _, rest = nearest(clip, 6.157)
    cx = 403
    paper, fill = (
        np.median(rest[2770:2790, 502:514]),
        np.median(rest[2752:2758, 397:410]),
    )
    ys = np.flatnonzero(rest[2728:2850, cx] > (paper + fill) / 2)
    top, h = 2728 + int(ys[0]), int(ys[-1] - ys[0] + 1)
    result = {}
    for name, time in (("moving", 5.8365), ("rest", 6.157)):
        pts, frame = nearest(clip, time)
        fill = float(np.median(frame[top + 4 : top + 8, cx - 3 : cx + 4]))
        bg = float(np.median(frame[top + 4 : top + 8, 502:514]))
        result[name] = {
            "pts_s": float(pts),
            "top_px": top,
            "height_px": h,
            **profile(frame, cx, top, h, 3, (fill + bg) / 2),
        }
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("clip")
    print(json.dumps(measure(parser.parse_args().clip), indent=2))
