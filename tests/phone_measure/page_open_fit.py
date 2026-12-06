"""Fit two independently shifted reference images to each VFR packet on a fixed ROI."""

import numpy as np
from frames import frames, nearest

DP = 1.5  # half-resolution Pixel capture, 3 px/dp


def dictionary(image, shifts, y, x):
    border = np.median(image[y, -5:], axis=1)
    cols = x[None, :] - shifts[:, None]
    valid = (cols >= 0) & (cols < image.shape[1])
    raw = image[y[:, None, None], np.clip(cols, 0, image.shape[1] - 1)[None, :, :]]
    a = (
        np.where(valid[None, :, :], raw, border[:, None, None])
        .transpose(1, 0, 2)
        .reshape(len(shifts), -1)
    )
    a = np.ascontiguousarray(a, dtype=np.float32)
    a -= a.mean(axis=1, keepdims=True)
    return a


def fit(old, new, images):
    h, w = old.shape
    y = np.arange(95, h - 75, 9)
    x = np.arange(24, w - 24, 5)
    ds = np.arange(-165, 166, 2)
    A = dictionary(old, ds, y, x)
    B = dictionary(new, ds, y, x)
    aa = (A * A).mean(1)[:, None]
    bb = (B * B).mean(1)[None, :]
    ab = A @ B.T / A.shape[1]
    det = np.maximum(aa * bb - ab**2, 0.001)
    out = []
    for img in images:
        z = img[np.ix_(y, x)].ravel().astype(np.float32)
        z -= z.mean()
        az = (A @ z / A.shape[1])[:, None]
        bz = (B @ z / B.shape[1])[None, :]
        a = (bb * az - ab * bz) / det
        b = (aa * bz - ab * az) / det
        ms = (z * z).mean() - a * az - b * bz
        ms[(a < -0.03) | (b < -0.03) | (a + b > 1.2)] = np.inf
        i, j = np.unravel_index(ms.argmin(), ms.shape)
        single = min(
            (z * z).mean() - np.max(az**2 / aa), (z * z).mean() - np.max(bz**2 / bb)
        )
        out.append(
            (
                ds[i] / DP,
                ds[j] / DP,
                float(a[i, j]),
                float(b[i, j]),
                max(0, float(ms[i, j])) ** 0.5,
                max(0, float(single)) ** 0.5,
            )
        )
    return out


if __name__ == "__main__":
    import sys

    if sys.argv[1] == "control":
        rng = np.random.default_rng(5)
        a, b = (
            rng.uniform(10, 230, (650, 672)).astype("float32"),
            rng.uniform(10, 230, (650, 672)).astype("float32"),
        )
        mix = 0.32 * np.roll(a, -33, axis=1) + 0.61 * np.roll(b, 45, axis=1) + 5
        row = fit(a, b, [mix])[0]
        print(row)
        assert (
            abs(row[0] + 22) < 1
            and abs(row[1] - 30) < 1
            and abs(row[2] - 0.32) < 0.025
            and abs(row[3] - 0.61) < 0.025
        )
    else:
        clip = sys.argv[1]
        old, new, lo, hi = map(float, sys.argv[2:6])
        ts, ims = frames(clip, lo, hi, scale=0.5)
        rows = fit(nearest(clip, old, 0.5)[1], nearest(clip, new, 0.5)[1], ims)
        print("pts_s old_x_dp new_x_dp old_contribution new_alpha rms_gray single_rms")
        for t, row in zip(ts, rows):
            print(f"{t:.5f}", *(f"{v:.3f}" for v in row))
