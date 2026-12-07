"""Register the centred content of slow gestures to the pre-gesture resting page."""

import sys
import cv2, numpy as np
from frames import frames, nearest

cv2.setNumThreads(2)
clip = sys.argv[1]
for group, (ref, a, b) in enumerate(
    [(1.5, 1.9, 15.6), (18.5, 19.7, 30.85), (32.4, 32.8, 38.35)]
):
    _, old = nearest(clip, ref, 0.25)
    ts, ims = frames(clip, a, b, 0.25)
    h, w = old.shape
    dp = w / 448
    warp = np.eye(2, 3, dtype="float32")
    mask = np.zeros_like(old)
    mask[int(h * 0.10) : int(h * 0.90), int(w * 0.10) : int(w * 0.88)] = 1
    for t, f in zip(ts, ims):
        try:
            cc, z = cv2.findTransformECC(
                f,
                old,
                warp.copy(),
                cv2.MOTION_AFFINE,
                (cv2.TERM_CRITERIA_COUNT | cv2.TERM_CRITERIA_EPS, 40, 1e-5),
                mask,
                5,
            )
        except cv2.error:
            continue
        if cc < 0.9:
            continue
        warp = z
        inv = cv2.invertAffineTransform(z)
        xx, yy = inv @ np.array([w / 2, h / 2, 1])
        x = (xx - w / 2) / dp
        y = (yy - h / 2) / dp
        print(
            group, f"{t:.5f}", *(f"{v:.5f}" for v in [inv[0, 0], inv[1, 1], x, y, cc])
        )
