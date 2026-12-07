"""Extract numeric shape and luminance traces from named private Pixel crops only."""

from pathlib import Path
import subprocess, sys
import numpy as np, cv2
from frames import times


def crop(clip, lo, hi, x, y, w, h):
    t = times(str(clip))
    ix = np.flatnonzero((t >= lo) & (t <= hi))
    if not len(ix):
        raise ValueError("empty time window")
    vf = f"select='between(n,{ix[0]},{ix[-1]})',format=gray,crop={w}:{h}:{x}:{y}"
    raw = subprocess.run(
        [
            "ffmpeg",
            "-v",
            "error",
            "-i",
            str(clip),
            "-vf",
            vf,
            "-frames:v",
            str(len(ix)),
            "-fps_mode",
            "passthrough",
            "-f",
            "rawvideo",
            "-",
        ],
        capture_output=True,
        check=True,
    ).stdout
    assert len(raw) == w * h * len(ix)
    return t[ix], np.frombuffer(raw, np.uint8).reshape(-1, h, w)


def bar(clip):
    ts, imgs = crop(clip, 5.65, 6.18, 0, 2700, 560, 235)
    # Locate the pill centre/height from a uniform band to the left of the resting alarm glyph.
    y = np.flatnonzero(imgs[0, :145, 134] > 40)
    yc = (y.min() + y.max()) / 2
    hh = (y.max() - y.min() + 1) / 2
    print("calibration center_y_px height_px", 2700 + yc, 2 * hh)
    ink = imgs[:, int(yc + hh + 2) : int(yc + hh + 52), 292:513].astype(float)
    a, b = ink[0], np.median(ink[-4:], axis=0)
    progress = ((ink - a) * (b - a)).sum((1, 2)) / np.square(b - a).sum()
    for cx, off, on, name in [(134.4, -1, 0, "old"), (403.2, 0, -1, "new")]:
        yy, xx = np.mgrid[
            int(yc - hh) - 2 : int(yc + hh) + 3 : 2, int(cx - 95) : int(cx + 96) : 2
        ]
        xx = xx - cx
        dy = yy - yc
        bg = float(np.median(imgs[0, int(yc), 248:259]))
        fill = float(np.median(imgs[on, int(yc - 36), int(cx) - 18 : int(cx) + 19]))
        valid = (abs(xx) > 35) | (abs(dy) > 34)
        x = xx[valid]
        v = dy[valid]
        px = (xx + cx).round().astype(int)[valid]
        py = yy[valid]
        widths = np.arange(6, 60.25, 0.25)
        templates = []
        for mode in ("capsule", "affine"):
            masks = []
            for w in widths:
                hw = 1.5 * w
                rad = min(hw, hh)
                if mode == "affine":
                    u = abs(x) * 84 / hw
                    hw = 84
                    rad = hh
                else:
                    u = abs(x)
                dx = u - (hw - rad)
                dy2 = abs(v) - (hh - rad)
                dist = (
                    np.hypot(np.maximum(dx, 0), np.maximum(dy2, 0))
                    + np.minimum(np.maximum(dx, dy2), 0)
                    - rad
                )
                masks.append(np.clip(0.5 - dist, 0, 1))
            templates.append(np.stack(masks).astype("float32"))
        for i, (t, f) in enumerate(zip(ts, imgs)):
            obs = f[py, px].astype("float32") - bg
            # Exclude anomalously bright icon/ripple pixels so their support cannot define a pill.
            obs = np.clip(obs, 0, fill - bg)
            res = []
            for m in templates:
                norm = (m * m).sum(1).clip(1)
                amp = (m @ obs / norm).clip(0, fill - bg)
                err = np.maximum(
                    (obs @ obs - 2 * amp * (m @ obs) + amp**2 * norm) / len(obs), 0
                )
                j = err.argmin()
                res += [widths[j], amp[j] / (fill - bg), np.sqrt(err[j])]
            print(name, f"{t:.5f}", f"{progress[i]:.3f}", *(f"{z:.3f}" for z in res))


def switch(clip):
    ts, ims = crop(clip, 56.95, 59.94, 1050, 1400, 235, 160)
    # Radial gradient of a circular thumb, aggregated round the outline; track caps have a different radius.
    phi = np.linspace(0, 2 * np.pi, 96, endpoint=False)
    for t, img in zip(ts, ims):
        g = cv2.GaussianBlur(img, (3, 3), 0).astype(float)
        circles = cv2.HoughCircles(
            g.astype("uint8"),
            cv2.HOUGH_GRADIENT,
            1,
            12,
            param1=60,
            param2=14,
            minRadius=17,
            maxRadius=41,
        )
        best = None
        if circles is not None:
            for x, y, rad in circles[0]:
                if not 47 < x < 172 or not 55 < y < 110:
                    continue

                def ring(dr):
                    return g[
                        np.rint(y + (rad + dr) * np.sin(phi)).astype(int),
                        np.rint(x + (rad + dr) * np.cos(phi)).astype(int),
                    ]

                score = np.median(abs(ring(-3) - ring(3)))
                if best is None or score > best[0]:
                    best = (score, x, y, rad)
        if best:
            print("switch", f"{t:.5f}", *(f"{v:.2f}" for v in best))


def splash(clip):
    ts, ims = crop(clip, 1.28, 1.81, 410, 1220, 530, 550)
    for t, img in zip(ts, ims):
        bg = float(np.median(img[:16, :30]))
        a = np.maximum(img.astype(float) - bg, 0)
        row = a.sum(1)
        yy = np.arange(len(row))
        count = (a > 25).sum()
        print(
            "splash",
            f"{t:.5f}",
            round(np.percentile(a, 97), 2),
            round(float(row @ yy / row.sum()), 2) if row.sum() else "-",
            count,
        )


def menu(clip):
    ts, ims = crop(clip, 12.92, 13.38, 615, 330, 700, 1070)
    for t, img in zip(ts, ims):
        # Find the large uniform menu surface on the right. Exclude the top-bar button.
        base = float(np.median(img[-30:, :50]))
        mask = (img > base + 9).astype("uint8")
        n, lab, stats, _ = cv2.connectedComponentsWithStats(mask)
        valid = [
            (w * h, x, y, w, h)
            for x, y, w, h, a in stats[1:]
            if w > 70 and h > 50 and x + w > 550
        ]
        if valid:
            _, x, y, w, h = max(valid)
            print("menu", f"{t:.5f}", x, y, w, h)


def snack(clip):
    ts, ims = crop(clip, 4.27, 4.9, 0, 2190, 1344, 280)
    for t, img in zip(ts, ims):
        # Scalar contrast and bounds on a text-free line passing through the final snackbar.
        y = int(np.argmax(np.sum(ims[-1] > 26, axis=1)))
        line = img[y].astype(float)
        bg = np.median(line[:18])
        end = np.median(ims[-1, y, 490:780])
        ids = np.flatnonzero(line > bg + max(2, (end - bg) * 0.4))
        print(
            "snack",
            f"{t:.5f}",
            y,
            float(np.median(line[490:780])),
            int(ids[-1] - ids[0] + 1) if len(ids) else 0,
        )


if __name__ == "__main__":
    fn = {"bar": bar, "switch": switch, "splash": splash, "menu": menu, "snack": snack}[
        sys.argv[1]
    ]
    fn(Path(sys.argv[2]))
