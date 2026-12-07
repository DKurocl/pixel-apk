"""Reconstruct callback progress exclusively from the pre-fling phone geometry."""

import argparse
import csv
from pathlib import Path

import numpy as np

from curves import back_gesture

RELEASE_MS = 112
DISPLAY_PERIOD_MS = 1000 / 120


def reconstruct(path):
    with path.open(encoding="utf8") as stream:
        rows = [
            (float(r["age_ms"]), float(r["c_scale"]))
            for r in csv.DictReader(stream)
            if float(r["age_ms"]) < 0 and r["c_scale"] and float(r["c_cc"]) > 0.95
        ]
    # Shell primes the fling on the vsync preceding the travel animator. The
    # surface near age zero has already shrunk and cannot supply a touch event.
    end = min(range(len(rows)), key=lambda i: abs(rows[i][0] + DISPLAY_PERIOD_MS))
    start = next(i for i in range(end + 1) if rows[i][1] < 1)
    # Seed the quadratic tracker with two stationary observations before movement.
    drag = rows[max(0, start - 2) : end + 1]
    if any(scale > 1 for _, scale in drag) or len(drag) < 3:
        raise ValueError(f"Insufficient pre-fling geometry in {path.name}")
    raw = np.linspace(0, 1, 65537)
    geometry = back_gesture(raw)
    last_time = RELEASE_MS - round(DISPLAY_PERIOD_MS)
    samples = [
        (last_time + round(age - drag[-1][0]), np.interp((1 - scale) / .15, geometry, raw))
        for age, scale in drag
    ]
    if any(a[0] >= b[0] for a, b in zip(samples, samples[1:])):
        raise ValueError(f"Ambiguous event times in {path.name}")
    return samples


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("phone", type=Path)
    parser.add_argument("--check-source", "--check-patch", dest="check_source", type=Path)
    args = parser.parse_args()
    for name in ("b1", "b2"):
        samples = reconstruct(args.phone / f"{name}.csv")
        inputs = ", ".join(f"{t}L to {p:.6f}f" for t, p in samples)
        t, raw = np.array(samples).T
        coefficients = np.polynomial.polynomial.polyfit(
            (t - t[-1]) / 1000, back_gesture(raw), 2
        )
        print(
            f"{name}: default X-axis LSQ2 on the reconstructed trace gives launch speed {coefficients[1] * 30:.2f} before clipping"
        )
        call = f'navigate("pixel-{name}", listOf({inputs}))'
        print(call)
        if args.check_source and call not in args.check_source.read_text(encoding="utf8"):
            parser.error(f"{name} in the Kotlin replay differs from reconstruction")
