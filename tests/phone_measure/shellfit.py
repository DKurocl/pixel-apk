"""Compare a measured Back commit with the Shell cross-activity model (AOSP android-17.0.0_r2).

Usage: shellfit.py <close.txt> <enter.txt> [edge=right|left]
  close.txt: pback.py output (closing page, times from the same t0)
  enter.txt: pcommit.py output (entering page, times from the same t0)

Model (DefaultCrossActivityBackAnimation + CrossActivityBackAnimation):
  pre-commit  closing = lerp(full, full.scaleCentered(0.85) [+ shift for a left swipe], p)
              entering = lerp(E0, E0.scaleCentered(0.85), p), E0 = full.scaleCentered(0.95) offset -96 dp
              scrim (black) alpha 0.8 in the dark theme, between entering and closing
  post-commit u = I(elapsed / 450 ms), I = AccelerateDecelerate (ValueAnimator default; the code
              passes animatedFraction, which is interpolated) or linear (for comparison)
              P = EMPHASIZED(u); closing = lerp(C0, full offset by C0.left + 96 dp, P)
              entering = lerp(E(p_c), full, P); both scaled about their centre by
              min(fling / 100, 1), fling = spring(stiffness 200, damping 0.75) from 100 with
              start velocity -v, snapped to 100 when |d| < 0.75 and |v| < 46.875 (dynamicanimation)
              closing alpha = max(1 - 5u, 0); scrim alpha = 0.8 (1 - u); entering gain = 1 - scrim
Fits commit time tau and fling velocity v for each timing model; prints residuals.
"""

import sys
import numpy as np
from scipy.optimize import minimize
from curves import emphasized

W, H = 448.0, 2992 / 3.0
OFF = 96.0


def load(path, kind):
    rows = []
    for line in open(path):
        p = line.split()
        if not p or not p[0].replace(".", "").replace("-", "").isdigit():
            continue
        if "failed" in line:
            continue
        v = [float(x) for x in p]
        if kind == "close":  # t sx sy left right top bottom cc
            t, sx, sy, l, r, tp, bt, cc = v
            rows.append((t, sx, (l - r) / 2, l, r, cc))
        else:  # t sx sy cx cy gain bias cc
            t, sx, sy, cx, cy, g, b, cc = v
            rows.append((t, sx, cx, g, cc))
    return np.array(rows)


def fling(tt, v):
    """Fling factor min(x/100, 1) for elapsed time tt (s) with start velocity -v (units/s)."""
    k, z = 200.0, 0.75
    w = np.sqrt(k)
    wd = w * np.sqrt(1 - z * z)
    d = -(v / wd) * np.exp(-z * w * tt) * np.sin(wd * tt)
    dv = (
        -(v / wd)
        * np.exp(-z * w * tt)
        * (wd * np.cos(wd * tt) - z * w * np.sin(wd * tt))
    )
    out = np.ones_like(tt)
    ended = False
    # walk frames in time order: once at equilibrium the spring stops (value snaps to 100)
    order = np.argsort(tt)
    for i in order:
        if tt[i] < 0:
            continue
        if not ended and abs(d[i]) < 0.75 and abs(dv[i]) < 46.875:
            ended = True
        out[i] = 1.0 if ended else min((100 + d[i]) / 100, 1.0)
    return out


def ad(x):
    x = np.clip(x, 0, 1)
    return 0.5 - 0.5 * np.cos(np.pi * x)


def model(t, tau, v, s_c, timing, edge="right", e_start=0.95):
    """Predicted values at times t (ms). s_c: closing scale at commit (before fling)."""
    x = (t - tau) / 450.0
    u = ad(x) if timing == "ad" else np.clip(x, 0, 1)
    P = emphasized(u)
    f = fling(np.maximum(t - tau, -1) / 1000.0, v)
    p_c = (1 - s_c) / 0.15
    # closing: start rect centred (right swipe) or right-aligned with 8 dp margin (left swipe)
    cw0 = W * s_c
    c_left0 = (
        (W - cw0) / 2 if edge == "right" else (W - cw0) / 2 + p_c * (W * 0.075 - 8)
    )
    c_left1 = c_left0 + OFF  # target: full width, left = C0.left + 96
    c_w = cw0 + (W - cw0) * P
    c_left = c_left0 + (c_left1 - c_left0) * P
    c_cx = c_left + c_w / 2 - W / 2  # centre offset from screen centre (fling keeps it)
    c_s = c_w / W * f
    # entering
    e_s0 = e_start * (1 - 0.15 * p_c)
    e_cx0 = -OFF
    e_s = (e_s0 + (1 - e_s0) * P) * f
    e_cx = e_cx0 * (1 - P)
    alpha_c = np.maximum(1 - 5 * u, 0)
    gain = 1 - 0.8 * (1 - u)
    return c_s, c_cx, e_s, e_cx, gain, alpha_c


def main():
    cl = load(sys.argv[1], "close")
    en = load(sys.argv[2], "enter")
    edge = "right"
    for a in sys.argv[3:]:
        if a.startswith("edge="):
            edge = a.split("=")[1]
    # closing centre offset from screen centre in dp: page spans [left, W - right]
    c_t = cl[:, 0]
    c_s = cl[:, 1]
    c_cx = (cl[:, 3] + (W - cl[:, 4])) / 2 - W / 2
    c_cc = cl[:, 5]
    e_t = en[:, 0]
    e_s = en[:, 1]
    e_cx = en[:, 2]
    e_g = en[:, 3]
    e_cc = en[:, 4]
    okc = c_cc > 0.95
    oke = e_cc > 0.96
    results = {}
    free_e = any(a == "free_e" for a in sys.argv[3:])
    for timing in ("ad", "linear"):

        def cost(prm, ret=False):
            tau, v = prm[:2]
            e_start = prm[2] if len(prm) > 2 else 0.95
            # closing scale at commit: measured scale interpolated at tau
            s_c = float(np.interp(tau, c_t, c_s))
            ms = model(c_t, tau, v, s_c, timing, edge, e_start)
            me = model(e_t, tau, v, s_c, timing, edge, e_start)
            post_c = okc & (c_t >= tau)
            r = [
                ((ms[0] - c_s) / 0.001)[post_c],
                ((ms[1] - c_cx) / 0.5)[post_c],
                ((me[2] - e_s) / 0.002)[oke],
                ((me[3] - e_cx) / 0.5)[oke],
                ((me[4] - e_g) / 0.015)[oke],
            ]
            if ret:
                return s_c, ms, me, post_c
            return float(np.sum(np.concatenate(r) ** 2))

        best = None
        for tau0 in np.arange(
            c_t[c_s < 0.999][0] if np.any(c_s < 0.999) else c_t[0], c_t[okc][-1], 4.0
        ):
            for v0 in (20, 60, 100, 200, 400):
                rr = minimize(
                    cost,
                    [tau0, v0] + ([0.92] if free_e else []),
                    method="Nelder-Mead",
                    options={"xatol": 0.05, "fatol": 1e-3, "maxiter": 400},
                )
                if best is None or rr.fun < best.fun:
                    best = rr
        tau, v = best.x[:2]
        if free_e:
            print(
                f"   entering start scale (before gesture progress) fitted: {best.x[2]:.4f}"
            )
        s_c, ms, me, post_c = cost(best.x, ret=True)
        results[timing] = (tau, v, s_c, best.fun)
        print(
            f"\n== timing {timing}: commit at {tau:.1f} ms, fling velocity {v:.0f}, closing scale at commit {s_c:.4f}"
            f" (gesture progress {(1 - s_c) / 0.15:.3f}), cost {best.fun:.0f}"
        )

        def rms(a):
            return float(np.sqrt(np.mean(a**2))) if len(a) else float("nan")

        print(
            f"   residual RMS: closing scale {rms((ms[0] - c_s)[post_c]):.4f}, closing centre {rms((ms[1] - c_cx)[post_c]):.2f} dp, "
            f"entering scale {rms((me[2] - e_s)[oke]):.4f}, entering centre {rms((me[3] - e_cx)[oke]):.2f} dp, "
            f"brightness {rms((me[4] - e_g)[oke]):.3f}"
        )
        print(
            "   closing   t_ms  scale meas/model   centre dp meas/model   alpha(model)"
        )
        for i in np.where(okc)[0]:
            print(
                f"           {c_t[i]:6.1f}  {c_s[i]:.4f} {ms[0][i]:.4f}   {c_cx[i]:6.1f} {ms[1][i]:6.1f}   {ms[5][i]:.2f}"
                + ("" if c_t[i] >= tau else "   (pre-commit)")
            )
        print(
            "   entering  t_ms  scale meas/model   centre dp meas/model   brightness meas/model"
        )
        for i in np.where(oke)[0]:
            print(
                f"           {e_t[i]:6.1f}  {e_s[i]:.4f} {me[2][i]:.4f}   {e_cx[i]:6.1f} {me[3][i]:6.1f}   {e_g[i]:.3f} {me[4][i]:.3f}"
            )
    return results


if __name__ == "__main__":
    main()
