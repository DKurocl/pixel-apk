"""Measure the top corners of the closing Settings page in two independent full holds."""

import argparse
import csv
from pathlib import Path

import numpy as np
from scipy.optimize import least_squares

from frames import frames, times


def boundary(line, threshold):
    # Walk out from inside the page to the last below-threshold sample.
    below = np.flatnonzero(line <= threshold)
    if not len(below) or below[-1] == len(line) - 1:
        return np.nan
    i = below[-1]
    return i + (threshold - line[i]) / (float(line[i + 1]) - line[i])


def corner(frame, x, y, threshold):
    crop = frame[y - 5 : y + 174, x - 5 : x + 174]
    left = np.nanmedian([boundary(line, threshold) for line in crop[156:170]])
    top = np.nanmedian([boundary(line, threshold) for line in crop.T[156:170]])
    ys = np.arange(14, 88)
    xs = np.array([boundary(crop[i], threshold) for i in ys])
    valid = np.isfinite(xs)
    if valid.sum() < 60 or not np.isfinite(left + top):
        raise ValueError("Corner or straight edge not visible")
    dx, dy = xs[valid] - left, ys[valid] - top

    def residual(radius):
        return np.hypot(dx - radius, dy - radius) - radius

    radius = least_squares(residual, [120], loss="soft_l1").x[0]
    rms = np.sqrt(np.mean(residual(radius) ** 2))
    if rms > 2:
        raise ValueError(f"Unreliable contour: RMS {rms:.2f} px")
    return radius, rms


def measure(clip, registration):
    with registration.open(encoding="utf8") as fh:
        rows = {round(float(row["pts_s"]), 5): row for row in csv.DictReader(fh)}
    pts = times(clip)
    ids = [
        int(np.searchsorted(pts, t, side="right") - 1)
        for t in (23.45, 23.6, 24.1, 35.1, 35.4, 35.55)
    ]
    timestamps, images = frames(clip, 0, 0, idx=ids)
    print("pts_s,corner,threshold,visible_radius_px,contour_rms_px,unscaled_radius_dp")
    for t, image in zip(timestamps, images):
        row = rows[round(float(t), 5)]
        sx, sy = float(row["sx"]), float(row["sy"])
        x, y = float(row["center_x_dp"]) * 3, float(row["center_y_dp"]) * 3
        h, w = image.shape
        for side, frame, delta in (("left", image, x), ("right", image[:, ::-1], -x)):
            for level in (14, 18, 21):
                radius, rms = corner(
                    frame,
                    round(w * (1 - sx) / 2 + delta),
                    round(h * (1 - sy) / 2 + y),
                    level,
                )
                print(
                    f"{t:.6f},{side},{level},{radius:.3f},{rms:.3f},{radius / (3 * sx):.3f}"
                )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("clip")
    parser.add_argument("registration", type=Path)
    args = parser.parse_args()
    measure(args.clip, args.registration)
