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


def best_geometry(frames, t, key, actual):
    """Minimise the larger absolute width/centre error at one time within +/-16 ms."""
    lo, hi = t - 16, t + 16
    knots = sorted({lo, t, hi, *(f["t_ms"] for f in frames if lo < f["t_ms"] < hi)})
    candidates = []
    previous = None
    for time in knots:
        value = sample(frames, time, key)
        if value is None:
            previous = None
            continue
        width = (value[0] - actual[0]) * 448
        centre = value[1] - actual[1]
        if not all(map(math.isfinite, (width, centre))):
            raise ValueError("Non-finite geometry in phone reference or film")
        candidates.append((time, width, centre))
        if previous is not None:
            start, w, x = previous
            # The maximum of |width| and |centre| on a line segment can have
            # an interior minimum at a zero or where their magnitudes agree.
            for a, b in ((w, width), (x, centre), (w - x, width - centre), (w + x, width + centre)):
                if a * b < 0:
                    f = a / (a - b)
                    candidates.append((start + f * (time - start), w + f * (width - w), x + f * (centre - x)))
        previous = (time, width, centre)
    return min(candidates, key=lambda v: (max(abs(v[1]), abs(v[2])), abs(v[0] - t)), default=None)


def compare(root, phone):
    all_matched = True
    for name, expected in (("b1", {"close": 19, "enter": 39}), ("b2", {"close": 25, "enter": 40})):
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
        launch = max(f["values"]["foreground"]["launchSpeed"] for f in frames)
        print(f"### Pixel {name.upper()}\n")
        print(f"Rendered launch speed {launch:.2f}.\n")
        print(
            "Age from inferred release. Phone and film values are scale/X dp/gain. Closing opacity is film-only. Width error = 448 dp times scale error. Fixed +16 ms column evaluates the same phone time one render frame later. The last columns give the offset within +/-16 ms that minimises the larger of the two absolute errors, the signed residuals there, and the strict verdict.\n"
        )
        print(
            "| PTS s | Age ms | Layer | Phone | Film at event age | Width/X error dp | Film at +16 ms | Width/X error dp (+16) | Offset ms | Width/X error dp at offset | 1 dp |"
        )
        print("| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |")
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
                best = best_geometry(frames, release + age, key, actual)
                error = None if best is None else max(abs(best[1]), abs(best[2]))
                joint.setdefault(label, []).append(error)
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
                if best is None:
                    cols += ["-", "-", "MISSING"]
                else:
                    at, dw, dx = best
                    cols += [f"{at - release - age:+.2f}", f"{dw:+.3f}/{dx:+.3f}", "PASS" if error <= 1 else "FAIL"]
                print(
                    "| "
                    + " | ".join(
                        [row["pts_s"], f"{age:.1f}", label, phone_value, *cols]
                    )
                    + " |"
                )
        observed = {layer: len(results) for layer, results in joint.items()}
        if observed != expected:
            raise ValueError(f"{name}: expected {expected} reliable phone rows, found {observed}")
        for layer, results in joint.items():
            available = [v for v in results if v is not None]
            passed = sum(v <= 1 for v in available)
            all_matched = all_matched and passed == len(results)
            peak = f"{max(available):.3f} dp" if available else "unavailable"
            print(
                f"\n{name} {layer}: {passed}/{len(results)} within one frame and 1 dp in both width and centre at the same time. "
                f"Worst joint residual {peak}. Missing samples: {len(results) - len(available)}."
            )
        for (layer, shift), d in counts.items():
            passed = sum(max(abs(w), abs(x)) <= 1 for w, x in d)
            rms = lambda i: math.sqrt(sum(r[i] ** 2 for r in d) / len(d))
            print(
                f"\n{name} {layer}, fixed shift +{shift} ms: {passed}/{len(d)} inside 1 dp for both width and centre; width RMS {rms(0):.2f} dp, centre RMS {rms(1):.2f} dp."
            )
        print()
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
