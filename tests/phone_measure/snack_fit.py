"""Track a scaled final snackbar label with normalized correlation; estimate the glyph gain."""

from pixel_features import crop
import sys, numpy as np, cv2

t, imgs = crop(sys.argv[1], 4.34, 4.90, 0, 2160, 1344, 370)
ref = imgs[-1, 136:181, 65:343].astype("float32")
for ts, g in zip(t, imgs):
    row = g[152]
    ids = np.flatnonzero(row > np.median(row[:18]) + 7)
    if len(ids) < 2:
        continue
    w = ids[-1] - ids[0] + 1
    if w < 850:
        continue
    f = g[35:325, :625].astype("float32")
    best = None
    for scale in np.clip(w / 1296 + np.arange(-0.045, 0.046, 0.015), 0.76, 1.04):
        temp = cv2.resize(ref, None, fx=scale, fy=scale, interpolation=cv2.INTER_AREA)
        result = cv2.matchTemplate(f, temp, cv2.TM_CCOEFF_NORMED)
        _, cc, _, (x, y) = cv2.minMaxLoc(result)
        if best is None or cc > best[0]:
            img = f[y : y + temp.shape[0], x : x + temp.shape[1]]
            a = temp - temp.mean()
            b = img - img.mean()
            gain = float(np.sum(a * b) / np.sum(a * a))
            rms = float(np.sqrt(np.mean((b - gain * a) ** 2)))
            best = (cc, scale, gain, rms)
    print(f"{ts:.5f}", w, *(f"{v:.4f}" for v in best))
