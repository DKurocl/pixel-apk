"""VFR measurements for Geometry, opacity and contact indicators in the Pixel phone fixtures."""

import sys
import cv2
import numpy as np
from pixel_features import crop


def trace(name, p):
    if name == "switch":
        t, f = crop(p, 1.05, 4.55, 1030, 1620, 243, 205)
    elif name == "ripple":
        t, f = crop(p, 4.25, 7.28, 237, 2670, 330, 225)
    elif name == "expand":
        t, f = crop(p, 1.71, 2.47, 530, 760, 284, 680)
    elif name == "splash":
        t, f = crop(p, 2.13, 2.67, 410, 1230, 530, 550)
    else:
        raise ValueError(name)
    if name == "splash":
        for ts, g in zip(t, f):
            bg = float(np.median(g[:15, :15]))
            lum = np.maximum(g.astype(float) - bg, 0)
            den = lum.sum()
            yc = float(lum.sum(1) @ np.arange(g.shape[0]) / den) if den else 0
            print(f"{ts:.6f}", round(float(np.percentile(lum, 97)), 2), round(yc, 2))
    elif name == "switch":
        for ts, g in zip(t, f):
            # Upper and lower bands of the thumb boundary have a common centre, including when polarity changes.
            gr = cv2.Sobel(cv2.GaussianBlur(g, (3, 3), 0), cv2.CV_32F, 1, 0)
            best = None
            phi = np.linspace(0, 2 * np.pi, 64, endpoint=False)
            xc = np.arange(70, 177, 0.5)
            for rad in [25, 26.5, 28, 29.5, 31, 32.5, 34, 35.5, 37, 38.5, 40]:
                for cy in [93, 94, 95, 96, 97]:
                    ys = np.rint(cy + rad * np.sin(phi)).astype(int)
                    xs = np.rint(xc[:, None] + rad * np.cos(phi)).astype(int)
                    val = abs((gr[ys, xs] * np.sign(np.cos(phi))).mean(1))
                    j = val.argmax()
                    if best is None or val[j] > best[0]:
                        best = (val[j], xc[j], rad, cy)
            print(f"{ts:.6f}", *(f"{v:.2f}" for v in best))
    elif name == "expand":
        for ts, g in zip(t, f):
            # The rounded handle has a short horizontal bright bar, with darkness immediately above and below.
            a = g.astype(float)
            cen = np.median(a[:, 85:197], 1)
            off = (np.median(a[:, 0:30], 1) + np.median(a[:, 254:284], 1)) / 2
            v = cen - off
            stripe = cen - (np.roll(cen, 12) + np.roll(cen, -12)) / 2
            fit = np.minimum(v, stripe)
            fit[:12] = 0
            fit[-12:] = 0
            j = int(np.argmax(fit))
            print(f"{ts:.6f}", j + 760, round(float(fit[j]), 1))
    elif name == "ripple":
        ref = f[0].astype(float)
        for ts, g in zip(t, f):
            diff = g.astype(float) - ref
            # Positive excess over the resting tab. Exclude fixed glyph and the very bright touch dot.
            ink = (ref > 68) | (g > 138)
            for_measure = diff.copy()
            for_measure[ink] = 0
            roi = for_measure[50:181, 22:-22]
            mask = (roi >= 4).astype("uint8")
            n, _, stats, cent = cv2.connectedComponentsWithStats(mask)
            j = 1 + np.argmax(stats[1:, 4]) if n > 1 else 0
            if j:
                x, y, w, h, area = stats[j]
            else:
                w = h = area = 0
            print(
                f"{ts:.6f}",
                w,
                h,
                area,
                round(float(np.maximum(0, roi).sum() / roi.size), 3),
                int((g > 200).sum()),
            )


if __name__ == "__main__":
    trace(sys.argv[1], sys.argv[2])
