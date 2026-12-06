"""Android interpolators used by the Shell back animation (AOSP android-17.0.0_r2)."""

import numpy as np


def _cubic(p0, p1, p2, p3, n=4000):
    t = np.linspace(0, 1, n)[:, None]
    return (
        ((1 - t) ** 3) * p0
        + 3 * ((1 - t) ** 2) * t * p1
        + 3 * (1 - t) * t * t * p2
        + t**3 * p3
    )


def _path(segments):
    pts = np.vstack([_cubic(*map(np.array, s)) for s in segments])
    return pts[:, 0], pts[:, 1]


# Interpolators.EMPHASIZED: moveTo(0,0) cubicTo(0.05,0, 0.133333,0.06, 0.166666,0.4)
#                           cubicTo(0.208333,0.82, 0.25,1, 1,1)
_EX, _EY = _path(
    [
        ((0, 0), (0.05, 0), (0.133333, 0.06), (0.166666, 0.4)),
        ((0.166666, 0.4), (0.208333, 0.82), (0.25, 1), (1, 1)),
    ]
)


def emphasized(x):
    return np.interp(np.clip(x, 0, 1), _EX, _EY)


def bezier(x1, y1, x2, y2):
    X, Y = _path([((0, 0), (x1, y1), (x2, y2), (1, 1))])
    return lambda x: np.interp(np.clip(x, 0, 1), X, Y)


back_gesture = bezier(
    0.1, 0.1, 0, 1
)  # Interpolators.BACK_GESTURE / BackGestureInterpolator


def spring(zeta, k, x0=1.0, v0=0.0, t=None):
    """Displacement of a unit-mass spring (value relative to rest), t in seconds."""
    w = np.sqrt(k)
    t = np.asarray(t, float)
    if zeta < 1:
        wd = w * np.sqrt(1 - zeta * zeta)
        return np.exp(-zeta * w * t) * (
            x0 * np.cos(wd * t) + (v0 + zeta * w * x0) / wd * np.sin(wd * t)
        )
    if zeta == 1:
        return np.exp(-w * t) * (x0 + (v0 + w * x0) * t)
    r1 = -w * (zeta - np.sqrt(zeta * zeta - 1))
    r2 = -w * (zeta + np.sqrt(zeta * zeta - 1))
    c2 = (v0 - r1 * x0) / (r2 - r1)
    c1 = x0 - c2
    return c1 * np.exp(r1 * t) + c2 * np.exp(r2 * t)


if __name__ == "__main__":
    for ms in (
        17,
        33,
        45,
        50,
        60,
        75,
        80,
        90,
        100,
        120,
        150,
        170,
        200,
        250,
        330,
        400,
        450,
    ):
        print(ms, round(float(emphasized(ms / 450)), 4))
