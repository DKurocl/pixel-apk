"""Fit the entering page after a Back commit, frame by frame, walking back from rest.

Usage: pcommit.py <clip> <t_rest> <t0> <t1>
  t_rest: a frame time where the entering page rests after the animation
  t0..t1: frames to fit (fitted from t1 back to t0)
Per frame: entering page scale, centre X and Y offset from the screen centre (dp),
gain and offset of a least squares fit frame = g * page + b inside the mask (g < 1
means the page is darker, as under a black scrim), and the ECC correlation.
"""

import sys
import numpy as np, cv2
from frames import frames, nearest
from pback import prep, fit, page_box, SC, DP


def main():
    clip = sys.argv[1]
    t_rest = float(sys.argv[2])
    t0 = float(sys.argv[3])
    t1 = float(sys.argv[4])
    tr0, fr0 = nearest(clip, t_rest, scale=SC)
    tr, fr = [tr0], [fr0]
    ref_raw = fr[0].astype(np.float32) / 255.0
    ref = prep(fr[0])
    h, w = ref.shape
    ts, fs = frames(clip, t0, t1, scale=SC)
    warp = np.eye(2, 3, dtype=np.float32)
    rows = []
    for t, f in reversed(list(zip(ts, fs))):
        img = prep(f)
        l, r, tp, bt, Ai = page_box(warp, w, h)
        m = np.zeros_like(img, np.uint8)
        x0 = int(max(l + 16 * DP, 0))
        x1 = int(min(r - 16 * DP, w))
        y0 = int(max(tp + 16 * DP, 60 * DP))
        y1 = int(min(bt - 16 * DP, h - 40 * DP))
        m[y0:y1, x0:x1] = 1
        m[:, int(w - 72 * DP) :] = 0
        cc, nw = fit(ref, img, warp, m)
        if cc is None:
            rows.append((t, None))
            continue
        warp = nw
        l, r, tp, bt, Ai = page_box(warp, w, h)
        # gain/offset: warp the raw reference into frame coordinates
        wr = cv2.warpAffine(
            ref_raw, warp, (w, h), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP
        )
        fv = f.astype(np.float32)[m > 0] / 255.0
        rv = wr[m > 0]
        A = np.vstack([rv, np.ones_like(rv)]).T
        g, b = np.linalg.lstsq(A, fv, rcond=None)[0]
        cx = ((l + r) / 2 - w / 2) / DP
        cy = ((tp + bt) / 2 - h / 2) / DP
        rows.append((t, (Ai[0, 0], Ai[1, 1], cx, cy, g, b, cc)))
    print(f"rest frame {tr[0]:.4f}s; times from t0={t0}")
    print(" t_ms    sx     sy   cx_dp  cy_dp   gain   bias    cc")
    for t, v in reversed(rows):
        if v is None:
            print(f"{(t - t0) * 1000:6.1f}  ECC failed")
            continue
        sx, sy, cx, cy, g, b, cc = v
        print(
            f"{(t - t0) * 1000:6.1f} {sx:.4f} {sy:.4f} {cx:6.1f} {cy:6.1f}  {g:.3f} {b:+.3f}  {cc:.4f}"
        )


if __name__ == "__main__":
    main()
