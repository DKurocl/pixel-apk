"""Compute kit knots from circle centres, grouped by travel direction."""
from pathlib import Path
import argparse
import numpy as np


def knots(path):
    data = np.loadtxt(path, skiprows=1)
    runs = {True: [], False: []}
    off = True
    for pts, score, x, _, _ in data:
        if score < 85 or not (x < 124 if off else x > 155):
            continue
        a = data[(data[:, 0] > pts-.215) & (data[:, 0] < pts+.220) & (data[:, 1] >= 85)]
        t = a[:, 0] * 1000
        y = (169.5-a[:, 2])/3 if off else (a[:, 2]-109.5)/3
        i = next(i for i in range(1, len(t)) if y[i-1] <= 10 < y[i])
        mid = np.interp(10, y[i-1:i+1], t[i-1:i+1])
        runs[off].append(np.interp(np.arange(-144,145,16), t-mid, y, left=0, right=20))
        off = not off
    for key, values in runs.items():
        if len(values) != 3:
            raise ValueError("Expected three traversals per direction")
        print("off" if key else "on", np.median(values, axis=0).round(2).tolist())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("record", type=Path)
    knots(parser.parse_args().record)
