"""Fit the closing page of a predictive Back gesture, frame by frame.

Usage: pback.py <clip> <t_ref> <t0> <t1> [t_end]
  t_ref: a frame time where the closing page rests (before the gesture)
  t0..t1: frames to fit
  t_end: a frame time where the entering page rests (after the gesture); optional
For each frame, ECC fits an affine warp of the reference page into the frame
(mask: the frame inside the current page estimate, without the status bar,
the gesture-handle strip and the right edge band where the back arrow is drawn).
Prints time from t0, sx, sy, the page's left/right/top/bottom edges in dp, and the
correlation; 1 dp = 3 px on the Pixel 10 Pro XL recording.
"""

import sys
import numpy as np, cv2
from frames import frames, nearest

SC = 0.5  # work at half resolution
DP = 3 * SC  # px per dp at this scale


def prep(a):
    return cv2.GaussianBlur(a.astype(np.float32) / 255.0, (0, 0), 1.0)


def fit(ref, img, warp, mask):
    crit = (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 200, 1e-6)
    try:
        cc, warp = cv2.findTransformECC(
            img, ref, warp.copy(), cv2.MOTION_AFFINE, crit, mask, 5
        )
    except cv2.error:
        return None, warp
    return cc, warp


def page_box(warp_img_to_ref, w, h):
    """Warp maps frame coords x' to reference coords: x = A x' + b. The page (reference
    rect [0,w]x[0,h]) lands in the frame at x' = A^-1 (x - b)."""
    A = warp_img_to_ref[:, :2]
    b = warp_img_to_ref[:, 2]
    Ai = np.linalg.inv(A)
    corners = np.array([[0, 0], [w, 0], [0, h], [w, h]], float)
    p = (Ai @ (corners - b).T).T
    return p[:, 0].min(), p[:, 0].max(), p[:, 1].min(), p[:, 1].max(), Ai


def main():
    clip = sys.argv[1]
    t_ref = float(sys.argv[2])
    t0 = float(sys.argv[3])
    t1 = float(sys.argv[4])
    tr0, fr0 = nearest(clip, t_ref, scale=SC)
    tr, fr = [tr0], [fr0]
    ref = prep(fr[0])
    h, w = ref.shape
    ts, fs = frames(clip, t0, t1, scale=SC)
    warp = np.eye(2, 3, dtype=np.float32)
    print(f"ref frame {tr[0]:.4f}s  size {w}x{h}")
    print(" t_ms    sx     sy    left_dp right_dp top_dp bottom_dp  cc")
    for t, f in zip(ts, fs):
        img = prep(f)
        # mask inside the current page estimate, shrunk by 24 dp, minus status bar and handle
        l, r, tp, bt, Ai = page_box(warp, w, h)
        m = np.zeros_like(img, np.uint8)
        x0 = int(max(l + 24 * DP, 0))
        x1 = int(min(r - 24 * DP, w))
        y0 = int(max(tp + 24 * DP, 60 * DP))
        y1 = int(min(bt - 24 * DP, h - 40 * DP))
        m[y0:y1, x0:x1] = 1
        m[:, int(w - 72 * DP) :] = 0  # back arrow band on the right edge
        cc, nw = fit(ref, img, warp, m)
        if cc is None:
            print(f"{(t - t0) * 1000:6.1f}  ECC failed")
            continue
        warp = nw
        l, r, tp, bt, Ai = page_box(warp, w, h)
        print(
            f"{(t - t0) * 1000:6.1f} {Ai[0, 0]:.4f} {Ai[1, 1]:.4f} {l / DP:7.1f} {(w - r) / DP:7.1f} "
            f"{tp / DP:6.1f} {(h - bt) / DP:7.1f}  {cc:.4f}"
        )


if __name__ == "__main__":
    main()
