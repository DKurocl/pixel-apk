"""Compare source-timed prototype geometry with registered Pixel frames at their actual PTS."""

import argparse
import csv
import json
import math
import sys
from bisect import bisect_left
from pathlib import Path


def sample(frames, t, key):
    times = [f["t_ms"] for f in frames]
    i = bisect_left(times, t)

    def values(f):
        v = f["values"]
        if key == "foreground":
            if "page:Child" not in v:
                return None
            a = v[key]
            return a["scale"], a["offsetXdp"], a["opacity"]
        a = v.get("under:root")
        if a is None:
            if "page:root" in v and "page:Child" not in v:
                return 1.0, 0.0, 1.0
            return None
        return a["scale"], a["offsetXdp"], 1 - a["shadeOpacity"]

    if i < len(times) and times[i] == t:
        return values(frames[i])
    if i == 0 or i == len(times):
        return None
    left, right = frames[i - 1 : i + 1]
    if right["t_ms"] - left["t_ms"] > 16.01:
        raise ValueError("Uncalibrated film gap")
    a, b = values(left), values(right)
    if a is None or b is None:
        return None
    frac = (t - left["t_ms"]) / (right["t_ms"] - left["t_ms"])
    return tuple(v + (w - v) * frac for v, w in zip(a, b))


def within_frame(frames, t, key, actual):
    """Intersect the width and centre tolerance on each linear segment in +/-16 ms."""
    limits = (t - 16, t + 16)
    points = sorted(
        {*limits, *(f["t_ms"] for f in frames if limits[0] < f["t_ms"] < limits[1])}
    )
    available = False
    for point in points:
        value = sample(frames, point, key)
        if value is not None:
            available = True
            if abs(value[0] - actual[0]) * 448 <= 1 and abs(value[1] - actual[1]) <= 1:
                return True
    for start, end in zip(points, points[1:]):
        a, b = sample(frames, start, key), sample(frames, end, key)
        if a is None or b is None:
            continue
        available = True
        low, high = 0.0, 1.0
        for j, factor in enumerate((448.0, 1.0)):
            error = (a[j] - actual[j]) * factor
            delta = (b[j] - a[j]) * factor
            if abs(delta) < 1e-9:
                if abs(error) > 1:
                    high = -1
                continue
            bounds = sorted(((-1 - error) / delta, (1 - error) / delta))
            low, high = max(low, bounds[0]), min(high, bounds[1])
        if low <= high:
            return True
    return False if available else None


def compare(root, phone):
    all_matched = True
    for name in ("b1", "b2"):
        frames = json.loads((root / ("pixel-" + name) / "frames.json").read_text())[
            "frames"
        ]
        release = max(
            f["t_ms"] for f in frames if not f["values"]["gesture"]["released"]
        )
        underlay = [
            f["values"]["under:root"] for f in frames if "under:root" in f["values"]
        ]
        last = underlay[-1]
        if (
            abs(last["offsetXdp"]) > 1
            or last["shadeOpacity"] > 0.01
            or abs(last["scale"] - 1) * 448 > 1
        ):
            raise ValueError(
                f"{name}: underlay moved back to the gesture start during handoff"
            )
        if (
            "page:root" not in frames[-1]["values"]
            or "page:Child" in frames[-1]["values"]
        ):
            raise ValueError(f"{name}: the committed route did not reach its parent")
        rows = list(csv.DictReader((phone / (name + ".csv")).open(encoding="utf8")))
        print(f"### Pixel {name.upper()}\n")
        print(
            "Age from inferred release. Phone and film values are scale/X dp/gain. Closing opacity is film-only. Width error = 448 dp times scale error. Fixed +16 ms column evaluates the same phone time one render frame later.\n"
        )
        print(
            "| PTS s | Age ms | Layer | Phone | Film at event age | Width/X error dp | Film at +16 ms | Width/X error dp (+16) |"
        )
        print("| --- | --- | --- | --- | --- | --- | --- | --- |")
        counts = {}
        joint = {}
        for row in rows:
            age = float(row["age_ms"])
            for key, label, prefix in [
                ("foreground", "close", "c"),
                ("under:root", "enter", "e"),
            ]:
                if not row[prefix + "_scale"] or float(row[prefix + "_cc"]) <= (
                    0.95 if prefix == "c" else 0.96
                ):
                    continue
                actual = (float(row[prefix + "_scale"]), float(row[prefix + "_x_dp"]))
                gain = row.get("e_gain", "") if prefix == "e" else ""
                phone_value = f"{actual[0]:.4f}/{actual[1]:.1f}/" + (gain or "-")
                cols = []
                match = within_frame(frames, release + age, key, actual)
                joint.setdefault(label, []).append(match)
                for shift in (0, 16):
                    v = sample(frames, release + age + shift, key)
                    if v is None:
                        cols += ["unavailable", "-"]
                        continue
                    dw, dx = (v[0] - actual[0]) * 448, v[1] - actual[1]
                    data = counts.setdefault((label, shift), [])
                    data.append((dw, dx))
                    cols += [
                        f"{v[0]:.4f}/{v[1]:.1f}/{v[2]:.3f}",
                        f"{dw:+.1f}/{dx:+.1f}",
                    ]
                print(
                    "| "
                    + " | ".join(
                        [row["pts_s"], f"{age:.1f}", label, phone_value, *cols]
                    )
                    + " |"
                )
        for layer, results in joint.items():
            all_matched = all_matched and all(results)
            print(
                f"\n{name} {layer}: {results.count(True)}/{len(results)} within one frame and 1 dp in both width and centre at the same time."
            )
            print(
                f"\n{name} {layer}: {results.count(None)} phone points without a rendered sample in the window."
            )
        for (layer, shift), d in counts.items():
            passed = sum(max(abs(w), abs(x)) <= 1 for w, x in d)
            rms = lambda i: math.sqrt(sum(r[i] ** 2 for r in d) / len(d))
            print(
                f"\n{name} {layer}, fixed shift +{shift} ms: {passed}/{len(d)} inside 1 dp for both width and centre; width RMS {rms(0):.2f} dp, centre RMS {rms(1):.2f} dp."
            )
        print()
        if joint.keys() != {"close", "enter"}:
            raise ValueError(f"{name}: missing reliable phone reference layer")
    return all_matched


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("preview", type=Path)
    parser.add_argument("phone", type=Path)
    parser.add_argument(
        "--require-match",
        action="store_true",
        help="Exit 1 if any reliable phone point misses the joint tolerance",
    )
    args = parser.parse_args()
    matched = compare(args.preview, args.phone)
    if args.require_match and not matched:
        sys.exit(1)
