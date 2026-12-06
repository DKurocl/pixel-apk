"""Exercise the same screenshot comparison CLI distributed with generated apps."""

import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from PIL import Image, ImageDraw


class ScreenComparison(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.ref = self.root / "reference.png"
        self.app = self.root / "app.png"
        self.image = Image.new("RGB", (40, 32), (30, 32, 34))
        ImageDraw.Draw(self.image).rounded_rectangle(
            (4, 8, 27, 23), radius=8, fill=(160, 190, 200)
        )
        self.image.save(self.ref)
        self.image.save(self.app)

    def run_cli(self, code, *args):
        script = (
            Path(__file__).resolve().parents[1]
            / ".agents/skills/pixel-apk/scripts/compare_screen.py"
        )
        result = subprocess.run(
            [
                sys.executable,
                str(script),
                str(self.ref),
                str(self.app),
                "--json",
                *args,
            ],
            capture_output=True,
            text=True,
        )
        self.assertEqual(code, result.returncode, result.stderr + result.stdout)
        return json.loads(result.stdout) if code in (0, 1) else None

    def test_exact_and_one_pixel_regression(self):
        self.assertEqual(self.run_cli(0)["regions"][0]["changed_pixels"], 0)
        self.image.putpixel((11, 15), (160, 188, 200))
        self.image.save(self.app)
        row = self.run_cli(1)["regions"][0]
        self.assertEqual(
            (
                row["changed_pixels"],
                row["max_channel_delta"],
                row["candidate_changed_bounds_xyxy"],
            ),
            (1, 2, [11, 15, 12, 16]),
        )
        self.run_cli(0, "--channel-tolerance", "2")
        self.run_cli(0, "--max-changed-percent", str(100 / (40 * 32)))
        self.run_cli(1, "--max-changed-percent", "0.07")

    def test_translated_component_and_one_pixel_motion(self):
        shifted = Image.new("RGB", (60, 40), "white")
        shifted.paste(self.image, (4, 2))
        shifted.save(self.app)
        self.run_cli(2)
        self.run_cli(0, "--region", "pill", "0", "4", "4", "6", "32", "24")
        report = self.run_cli(
            1,
            "--region",
            "pill",
            "0",
            "4",
            "5",
            "6",
            "32",
            "24",
            "--region",
            "paper",
            "32",
            "0",
            "36",
            "2",
            "4",
            "4",
        )
        self.assertEqual([r["passed"] for r in report["regions"]], [False, True])

    def test_invalid_region_and_transparency(self):
        self.run_cli(2, "--region", "offscreen", "0", "0", "39", "0", "8", "8")
        self.run_cli(2, "--region", "empty", "0", "0", "0", "0", "0", "4")
        self.run_cli(2, "--max-changed-percent", "nan")
        Image.new("RGBA", self.image.size, (255, 10, 10, 0)).save(self.app)
        self.run_cli(2)

    def test_semantic_bounds(self):
        def sidecar(path, box, density=2):
            path.with_suffix(".regions.json").write_text(
                json.dumps(
                    {"size_px": [40, 32], "density": density, "regions": {"paper": box}}
                ),
                encoding="utf8",
            )

        self.run_cli(2, "--region-from", "paper")
        sidecar(self.ref, [0, 0, 2, 2])
        sidecar(self.app, [0, 0, 2, 2])
        self.run_cli(0, "--region-from", "paper")
        self.run_cli(2, "--region-from", "missing")
        sidecar(self.app, [1, 0, 2, 2])
        row = self.run_cli(1, "--region-from", "paper")["regions"][0]
        self.assertEqual(row["changed_pixels"], 0)
        self.assertEqual(row["delta_dp"], {"left": 0.5, "top": 0.0, "width": 0.0, "height": 0.0})
        sidecar(self.app, [0, 0, 3, 2])
        row = self.run_cli(1, "--region-from", "paper")["regions"][0]
        self.assertNotIn("changed_pixels", row)
        sidecar(self.app, [0, 0, 2, 2], density=3)
        self.run_cli(2, "--region-from", "paper")


if __name__ == "__main__":
    unittest.main()
