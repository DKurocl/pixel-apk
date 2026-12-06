"""Print numeric VFR motion-burst intervals for local clips without exporting images."""

import sys
from pathlib import Path
import subprocess

import numpy as np
from frames import times


def scan(file):
    pts = times(str(file))
    w, h = 84, 187
    cmd = [
        "ffmpeg",
        "-v",
        "error",
        "-i",
        str(file),
        "-map",
        "0:v:0",
        "-vf",
        f"scale={w}:{h}:flags=area,format=gray",
        "-fps_mode",
        "passthrough",
        "-f",
        "rawvideo",
        "-",
    ]
    starts = []
    previous = None
    with subprocess.Popen(cmd, stdout=subprocess.PIPE) as task:
        count = 0
        while True:
            raw = task.stdout.read(w * h)
            if not raw:
                break
            if len(raw) != w * h:
                raise ValueError("Incomplete video frame")
            image = np.frombuffer(raw, dtype=np.uint8).astype(np.int16)
            if previous is None or np.abs(image - previous).mean() >= 0.30:
                starts.append(count)
            previous = image
            count += 1
        if task.wait() != 0 or count != len(pts):
            raise ValueError(f"Decoder/PTS mismatch for {file.name}")
    a = pts[starts]
    b = np.r_[a[1:], pts[-1] + 0.01]
    rests = np.flatnonzero(b - a >= 0.6)
    bursts = []
    if not len(rests):
        bursts.append((a[0], b[-1]))
    else:
        if a[rests[0]] > 0.06:
            bursts.append((a[0], a[rests[0]]))
        bursts.extend((b[i], a[j]) for i, j in zip(rests, rests[1:]) if b[i] < a[j])
        if b[-1] > b[rests[-1]] + 0.06:
            bursts.append((b[rests[-1]], b[-1]))
    print(
        file.name,
        count,
        f"{pts[-1]:.6f}",
        " ".join(f"{x:.3f}..{y:.3f}" for x, y in bursts),
    )


if __name__ == "__main__":
    for arg in sys.argv[1:]:
        p = Path(arg)
        for file in sorted(p.glob("screen-*.mp4")) if p.is_dir() else [p]:
            scan(file)
