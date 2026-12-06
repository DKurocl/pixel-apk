"""Compare the visible resting and moving pill outlines, independently of icon and palette."""

import argparse
import json
import math
from pathlib import Path

import numpy as np
from PIL import Image

# Sample both ends of the pill over its height. The icon stays inside the two boundaries.
HEIGHT_FRACTIONS = (
    0.08,
    0.14,
    0.20,
    0.28,
    0.36,
    0.44,
    0.56,
    0.64,
    0.72,
    0.80,
    0.86,
    0.92,
)


def profile(gray, center, top, height, density, threshold):
    center = round(center)
    widths = []
    for fraction in (*HEIGHT_FRACTIONS, 0.5):
        line = gray[round(top + fraction * (height - 1))]
        span = round(32 * density)
        origin = center - span
        region = line[origin : center + span + 1]
        above = np.flatnonzero(region >= threshold)
        if not len(above) or above[0] == 0 or above[-1] == len(region) - 1:
            raise ValueError("Missing or clipped indicator contour")
        left, right = int(above[0]), int(above[-1])

        def edge(a, b):
            return a + (b - a) * (threshold - float(region[a])) / (
                float(region[b]) - float(region[a])
            )

        widths.append((edge(right, right + 1) - edge(left - 1, left)) / density)
    return {"width_dp": widths[-1], "chords_dp": widths[:-1]}


def compare(film, reference):
    with (film / "spec.json").open(encoding="utf8") as f:
        density = json.load(f)["density"]
    with (film / "frames.json").open(encoding="utf8") as f:
        frames = json.load(f)["frames"]
    passed = True
    for state, target in reference.items():
        if state == "moving":
            eligible = [f for f in frames if f["values"]["tab:Apps"]["opacity"] > 0.5]
            frame = min(
                eligible,
                key=lambda f: abs(
                    f["values"]["tab:Apps"]["widthDp"] - target["width_dp"]
                ),
            )
            path = film / f"{frame['index']:04}.png"
        else:
            path = film / "after.png"
        with Image.open(path) as image:
            gray = np.asarray(image.convert("L"))
        cx = gray.shape[1] * 0.75
        top = round(6 * density)
        height = round(32 * density)
        # Sample fill well above the icon and background outside the widest pill.
        fill = float(np.median(gray[top + 4 : top + 8, round(cx) - 3 : round(cx) + 4]))
        paper = float(
            np.median(
                gray[
                    top + 4 : top + 8,
                    round(cx + 32 * density) : round(cx + 35 * density),
                ]
            )
        )
        if fill <= paper + 8:
            raise ValueError("Insufficient indicator contrast in the dark film")
        measured = profile(gray, cx, top, height, density, (fill + paper) / 2)
        # Compare outlines at equal centre width. Timing/width has its own independent gate.
        scale = target["width_dp"] / measured["width_dp"]
        errors = np.array(measured["chords_dp"]) * scale - target["chords_dp"]
        rms = math.sqrt(float(np.mean(errors**2)))
        width_diff = measured["width_dp"] - target["width_dp"]
        print(
            f"{state} {path.name}: Pixel width {target['width_dp']:.3f} dp, kit {measured['width_dp']:.3f} dp, "
            f"raw width difference {width_diff:+.3f} dp, width-normalized chord RMS {rms:.3f} dp, "
            f"max {max(abs(errors)):.3f} dp ({len(errors)} scan lines)"
        )
        passed &= rms <= 1 and (
            abs(width_diff) <= 3 if state == "moving" else abs(width_diff) <= 1
        )
    return passed


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("film", type=Path)
    parser.add_argument("reference", type=Path)
    args = parser.parse_args()
    ref = json.loads(args.reference.read_text(encoding="utf8"))
    if set(ref) != {"moving", "rest"}:
        parser.error("Expected moving and rest references")
    raise SystemExit(0 if compare(args.film, ref) else 1)
