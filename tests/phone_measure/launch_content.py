"""Track final Clock title and navigation label across the launcher-to-Clock transition."""

import sys, numpy as np, cv2
from frames import frames, nearest

p = sys.argv[1]
t, ims = frames(p, 2.14, 2.65, scale=0.25)
_, reference = nearest(p, 3.1, 0.25)
for z, (y0, y1, x0, x1) in [("title", (61, 88, 8, 86)), ("nav", (709, 734, 2, 61))]:
    temp = reference[y0:y1, x0:x1].astype("float32")
    a = temp - temp.mean()
    for ti, im in zip(t, ims):
        lo = max(0, y0 - 30)
        hi = min(im.shape[0], y1 + 35)
        left = max(0, x0 - 5)
        right = min(im.shape[1], x1 + 15)
        roi = im[lo:hi, left:right].astype("float32")
        match = cv2.matchTemplate(roi, temp, cv2.TM_CCOEFF_NORMED)
        _, cc, _, (x, y) = cv2.minMaxLoc(match)
        v = roi[y : y + temp.shape[0], x : x + temp.shape[1]]
        b = v - v.mean()
        gain = float((a * b).sum() / max((a * a).sum(), 1))
        err = float(np.sqrt(np.mean((b - a * gain) ** 2)))
        print(
            z,
            f"{ti:.5f}",
            f"{cc:.3f}",
            f"{gain:.3f}",
            f"{(y + lo - y0) / 0.75:.2f}",
            f"{err:.2f}",
        )
