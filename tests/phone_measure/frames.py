"""Decode frames of a screen recording with their packet times.

frames(clip, t0, t1, scale=1.0, gray=True) -> (times [s], list of numpy arrays)
Times come from ffprobe best_effort_timestamp_time. Frames are selected by index, so no frame is dropped or duplicated.
"""

import subprocess
from functools import lru_cache
import numpy as np

W, H = 1344, 2992


@lru_cache(maxsize=16)
def times(clip):
    out = subprocess.run(
        [
            "ffprobe",
            "-v",
            "error",
            "-select_streams",
            "v",
            "-show_entries",
            "frame=best_effort_timestamp_time",
            "-of",
            "csv=p=0",
            clip,
        ],
        capture_output=True,
        text=True,
        check=True,
    ).stdout
    t = np.array([float(x) for x in out.split()])
    if len(t) == 0 or np.any(np.diff(t) <= 0):
        raise ValueError("Missing or unordered presentation timestamps")
    return t


def nearest(clip, t, scale=1.0, gray=True):
    """The frame on screen at time t: the last frame whose time is <= t."""
    tt = times(clip)
    i = int(np.searchsorted(tt, t, side="right") - 1)
    ts, fs = frames(clip, 0, 0, scale=scale, gray=gray, idx=[max(i, 0)])
    return ts[0], fs[0]


def frames(clip, t0, t1, scale=1.0, gray=True, idx=None):
    t = times(clip)
    if idx is None:
        idx = [i for i, p in enumerate(t) if t0 <= p <= t1]
    if len(idx) == 0:
        return np.array([]), []
    w = int(round(W * scale)) // 2 * 2
    h = int(round(H * scale)) // 2 * 2
    sel = (
        f"between(n,{idx[0]},{idx[-1]})"
        if idx[-1] - idx[0] + 1 == len(idx)
        else "+".join(f"eq(n,{i})" for i in idx)
    )
    fmt = "gray" if gray else "rgb24"
    ch = 1 if gray else 3
    vf = f"select='{sel}'" + (f",scale={w}:{h}:flags=area" if scale != 1.0 else "")
    if scale == 1.0:
        w, h = W, H
    raw = subprocess.run(
        [
            "ffmpeg",
            "-v",
            "error",
            "-i",
            clip,
            "-vf",
            vf,
            "-fps_mode",
            "passthrough",
            "-f",
            "rawvideo",
            "-pix_fmt",
            fmt,
            "-",
        ],
        capture_output=True,
        check=True,
    ).stdout
    n = len(raw) // (w * h * ch)
    arr = (
        np.frombuffer(raw[: n * w * h * ch], np.uint8).reshape(n, h, w, ch)
        if ch > 1
        else np.frombuffer(raw[: n * w * h], np.uint8).reshape(n, h, w)
    )
    if n != len(idx):
        raise ValueError(f"{len(idx)} selected, {n} decoded")
    return t[idx][:n], [a for a in arr]
