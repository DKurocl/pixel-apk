"""Isolate Clock's small Z above the pillow, excluding the tap ripple and bed."""
import argparse
import csv
from pathlib import Path

import cv2
import numpy as np
from clock_icon import trace


def mark(frame, threshold):
    # Local to the bottom bar crop in clock_icon.trace. Exclude the bedpost and head.
    area = frame[22:48, 1185:1218]
    count, _, stats, centres = cv2.connectedComponentsWithStats((area >= threshold).astype("uint8"))
    if count < 2:
        return 0, None, None
    i = 1 + int(np.argmax(stats[1:, cv2.CC_STAT_AREA]))
    n = int(stats[i, cv2.CC_STAT_AREA])
    return n, round(float(centres[i, 0] + 1185), 2), round(float(centres[i, 1] + 22 + 2728), 2)


def export(clip, dest):
    times, images = trace(clip)
    with dest.open("w", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(["pts_s","threshold","mark_area_px","center_x_px","center_y_px"])
        for t, frame in zip(times, images):
            for threshold in (115, 135, 155):
                writer.writerow([round(float(t), 6), threshold, *mark(frame, threshold)])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("clip", type=Path)
    parser.add_argument("dest", type=Path)
    args = parser.parse_args()
    export(args.clip, args.dest)
