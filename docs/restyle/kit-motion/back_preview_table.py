"""Compare two rendered 360 dp left-edge films with MDC and Android Shell."""
import math
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tests"))
from compare_film_references import curve, emphasized, read, table


def geometry(scale, x, alpha):
    return f"{scale:.3f}/{x:.1f}/{alpha:.2f}"


def foreground(values):
    if "page:Child" not in values:
        return "removed"
    layer = values["foreground"]
    return geometry(layer["scale"], layer["offsetXdp"], layer["opacity"])


def compare(original, preview, name):
    base, candidate = read(original, name), read(preview, name)
    released_after = max(f["t_ms"] for f in base if not f["values"]["gesture"]["released"])
    rows = []
    for old, new in zip(base, candidate, strict=True):
        t = old["t_ms"]
        b, c = old["values"], new["values"]
        if t != new["t_ms"] or b["gesture"] != c["gesture"]:
            raise ValueError(f"Gesture inputs or frame times differ at {t} ms")
        gesture = b["gesture"]
        age = (t - released_after) if gesture["released"] else None
        p = gesture["input"]
        phase = "hold" if p == 1 else "drag"
        if age is not None:
            phase = "commit" if name.endswith("commit") else "cancel"
        if phase == "cancel":
            # Ideal return from rest, before the framework delivers cancellation.
            w = math.sqrt(1500) * age / 1000
            p = (1 + w) * math.exp(-w)
        q = curve(p, [0, .1, 0, 1], [0, .1, 1, 1])
        mdc = geometry(1 - .1*q, 10*q, 1)
        shell = geometry(1 - .15*q, 19*q, 1)
        if phase == "commit":
            f = (1 - math.cos(math.pi * min(1, age / 450))) / 2
            e = emphasized(f)
            shell = geometry(.85 + .15*e, 19 + 123*e, max(0, 1 - 5*f))
            mdc = "host"
        rows.append((t, phase, age if age is not None else "-",
                     f"{gesture['input']:.3f}" if age is None else "-",
                     foreground(b), foreground(c), mdc, shell))
    print(f"### {name}\n")
    table(["Film ms", "Phase", "From release ms", "Callback p", "Kit", "Preview", "MDC", "Shell"], rows)
    print()


if __name__ == "__main__":
    for scenario in ("predictive-back-commit", "predictive-back-cancel"):
        compare(Path(sys.argv[1]), Path(sys.argv[2]), scenario)
