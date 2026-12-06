"""Reconstruct approximate callback inputs from closing geometry before release."""

import argparse
import csv
from pathlib import Path

import numpy as np

from curves import back_gesture

# The recorded viewport is 448 dp wide at 3 px/dp. The release fractions come
# from the original B1/B2 registration. No post-release positions set velocity.
WIDTH_PX = 1344
RELEASE_MS = 112
RELEASE_PROGRESS = {"b1": 0.067, "b2": 0.367}


def reconstruct(path, q_release):
    with path.open(encoding="utf8") as stream:
        rows = [
            (float(r["age_ms"]), float(r["c_scale"]))
            for r in csv.DictReader(stream)
            if float(r["age_ms"]) < 0 and r["c_scale"] and float(r["c_cc"]) > 0.95
        ]
    still = max(
        i for i, (_, scale) in enumerate(rows) if abs(1 - scale) * WIDTH_PX <= 0.5
    )
    raw = np.linspace(0, 1, 65537)
    geometry = back_gesture(raw)

    def callback(progress):
        return np.interp(progress, geometry, raw)

    samples = [(round(RELEASE_MS + rows[still][0]), 0.0)]
    for age, scale in rows[still + 1 :]:
        time = round(RELEASE_MS + age)
        if time < RELEASE_MS:
            samples.append((time, callback((1 - scale) / 0.15)))
    samples.append((RELEASE_MS, callback(q_release)))
    if any(a[0] >= b[0] for a, b in zip(samples, samples[1:])):
        raise ValueError(f"Ambiguous event times in {path.name}")
    return samples


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("phone", type=Path)
    parser.add_argument("--check-patch", type=Path)
    args = parser.parse_args()
    for name, release in RELEASE_PROGRESS.items():
        samples = reconstruct(args.phone / f"{name}.csv", release)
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
        if args.check_patch and call not in args.check_patch.read_text(encoding="utf8"):
            parser.error(f"{name} in the preview patch differs from reconstruction")
