"""Verify selected content keeps its tab bar and changing the selected tab changes its pixels."""

import json
from pathlib import Path
import subprocess
import sys


def check(skill, gallery):
    tool = skill / "scripts/compare_screen.py"
    for variant in ("light", "dark", "light-200", "dark-200"):
        for compared, expected in (("history-entries", 0), ("settings", 1)):
            proc = subprocess.run(
                [
                    sys.executable,
                    str(tool),
                    str(gallery / f"history-total-{variant}.png"),
                    str(gallery / f"{compared}-{variant}.png"),
                    "--region-from",
                    "bottom-bar",
                    "--json",
                ],
                capture_output=True,
                text=True,
            )
            if proc.returncode != expected:
                raise ValueError(f"{variant} {compared}: {proc.stderr or proc.stdout}")
            row = json.loads(proc.stdout)["regions"][0]
            if row["reference_bounds_xywh"] != row["candidate_bounds_xywh"]:
                raise ValueError(f"{variant}: bottom bar moved on {compared}")
            print(
                f"{variant} {compared}: {row['changed_pixels']}/{row['pixels']} changed pixels"
                f" in bottom bar {row['candidate_bounds_xywh']}"
            )


if __name__ == "__main__":
    check(Path(sys.argv[1]), Path(sys.argv[2]))
