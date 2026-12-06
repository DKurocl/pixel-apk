"""Track the lower editor's rounded upper-left boundary independently of the drag handle."""

import sys
import numpy as np
from pixel_features import crop

t, ims = crop(sys.argv[1], 1.86, 2.41, 0, 780, 540, 680)
for ts, f in zip(t, ims):
    # Fit the horizontal top edge using a text-free strip beyond the corner;
    # independently locate the arc in each column at half of the local colour step.
    a = np.median(f[:, 250:475], axis=1).astype(float)
    signed = a - np.roll(a, 8)
    picks = np.flatnonzero(
        (np.arange(len(a)) > 40) & (np.arange(len(a)) < 590) & (signed > 2)
    )
    if not len(picks):
        continue
    fits = []
    for top in picks:
        outer = np.median(f[top - 22 : top - 8, 260:470])
        inner = np.median(f[top + 12 : top + 24, 260:470])
        if inner - outer < 3:
            continue
        threshold = (outer + inner) / 2
        x = np.arange(0, 210, 2)
        local = f[top - 8 : top + 145, ::2][:, :105] > threshold
        hit = np.argmax(local, axis=0) + top - 8
        ok = local.any(0)
        rad = np.arange(15, 125, 2)
        # Both the screen inset and radius are inferred; compare on the same observed arc.
        for left in range(0, 66, 3):
            xv = x - left
            mask = ok & (xv >= 0)
            if mask.sum() < 45:
                continue
            X = xv[mask][None, :]
            arc = rad[:, None] - np.sqrt(
                np.maximum(0, rad[:, None] ** 2 - np.maximum(0, rad[:, None] - X) ** 2)
            )
            y = hit[mask] - top
            residual = np.abs(arc - y).mean(1)
            j = residual.argmin()
            if (abs(y) > 7).sum() >= 8:
                fits.append((residual[j], left, rad[j], top, float(inner - outer)))
    if fits:
        err, left, rad, top, contrast = min(fits)
        print(f"{ts:.5f}", left, rad, top + 780, round(contrast, 1), round(err, 2))
