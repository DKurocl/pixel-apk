"""Measure the globe within the 24 dp icon crop in the 1344 px Clock recordings."""
import argparse
import csv
import json
from pathlib import Path
import subprocess

import numpy as np

COLUMNS = ["ink40_px", "ink50_px", "ink60_px", "width_px", "height_px", "upper_clear_px", "lower_clear_px"]


def coverage(image):
    if image.shape != (72, 72):
        raise ValueError("Expected a 24 dp globe at density 3")
    paper, ink = np.percentile(image, [35, 95])
    if ink - paper < 30:
        raise ValueError("Missing globe contrast")
    masks = [image > paper + fraction * (ink - paper) for fraction in (.4, .5, .6)]
    y, x = np.nonzero(masks[1])
    box = masks[1][y.min():y.max()+1, x.min():x.max()+1]
    height, width = box.shape
    upper = int((~box[10:15, 14:-14]).sum())
    lower = int((~box[-15:-10, 14:-14]).sum())
    return [*(int(mask.sum()) for mask in masks), width, height, upper, lower]


def record(event, clip):
    clock = subprocess.check_output([
        "ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
        "frame=best_effort_timestamp_time", "-of", "csv=p=0", str(clip)
    ], text=True)
    times = np.array([float(value.strip(",")) for value in clock.split()])
    raw = subprocess.check_output([
        "ffmpeg", "-v", "error", "-i", str(clip), "-vf", "crop=72:72:367:2758",
        "-fps_mode", "passthrough", "-enc_time_base", "1:1000000",
        "-f", "rawvideo", "-pix_fmt", "gray", "-"
    ])
    images = np.frombuffer(raw, np.uint8).reshape(-1, 72, 72)
    if len(times) != len(images) or np.any(np.diff(times) <= 0):
        raise ValueError("Unexpected frame count or non-monotonic video timestamps")
    samples = []
    for pts, image in zip(times, images):
        age = (pts - event["ink_s"]) * 1000
        if -60 <= age <= 610:
            samples.append([event["event"], round(pts, 6), round(age, 3), *coverage(image)])
    if not samples:
        raise ValueError(f"No frames for {event['event']}")
    return samples


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("summary", type=Path)
    parser.add_argument("out", type=Path)
    parser.add_argument("clips", nargs="+", type=Path)
    args = parser.parse_args()
    events = json.loads(args.summary.read_text())
    data = []
    for event in events:
        if event["event"].endswith("-world"):
            stamp = event["event"].split("-")[0]
            clips = [clip for clip in args.clips if stamp in clip.stem.split("-")]
            if len(clips) != 1:
                parser.error(f"Expected one source recording for {stamp}")
            data.extend(record(event, clips[0]))
    if not data:
        parser.error("No globe visits in input summary")
    with args.out.open("w", newline="", encoding="utf8") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(["event", "pts_s", "age_from_label_ms", *COLUMNS])
        writer.writerows(data)
