"""Regression tests for pooled frame samples and the 15 percent performance gate."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / ".agents/skills/pixel-apk/scripts/paired_cost.py"


def write_suite(path, scroll):
    benchmarks = [{"name": "coldStart", "metrics": {"timeToInitialDisplayMs": {"runs": [100, 105]}}}]
    for name in ("scroll", "tab", "sheet", "page"):
        frames = scroll if name == "scroll" else [[10, 10]]
        benchmarks.append({"name": name, "sampledMetrics": {"frameDurationCpuMs": {"runs": frames}}})
    path.write_text(json.dumps({"benchmarks": benchmarks}))


class PairedGateTest(unittest.TestCase):
    def test_unchanged_budget_and_missing_pass(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            command = [sys.executable, str(SCRIPT), folder, "--paired"]
            for label in ("main-1", "main-2"):
                write_suite(root / (label + "-benchmarkData.json"), [[10, 10]])
            for value, expected in [(11.5, 0), (11.6, 1)]:
                for label in ("candidate-1", "candidate-2"):
                    write_suite(root / (label + "-benchmarkData.json"), [[value, value]])
                result = subprocess.run(command, capture_output=True, text=True)
                self.assertEqual(result.returncode, expected, result.stdout + result.stderr)
            (root / "main-2-benchmarkData.json").unlink()
            self.assertNotEqual(subprocess.run(command, capture_output=True).returncode, 0)


if __name__ == "__main__":
    unittest.main()
