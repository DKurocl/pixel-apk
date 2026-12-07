"""Exercise a generated repository without touching an owner app."""
import subprocess
import sys
import tempfile
import unittest
from xml.etree import ElementTree
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1] / ".agents/skills/pixel-apk"


class FamilySyncTest(unittest.TestCase):
    def run_script(self, script, *args, expected=0):
        result = subprocess.run([sys.executable, str(SKILL / "scripts" / script), *map(str, args)],
                                text=True, capture_output=True)
        self.assertEqual(expected, result.returncode, result.stdout + result.stderr)
        return result.stdout + result.stderr

    def test_generate_check_repair_and_check_again(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory) / "counter"
            args = ["--root", root, "--name", "counter", "--title", "Counter", "--package", "ua.olex.counter"]
            self.run_script("new_app.py", *args)
            manifest = ElementTree.parse(root / "apps/counter/src/main/AndroidManifest.xml")
            self.assertEqual("true", manifest.find("application").get(
                "{http://schemas.android.com/apk/res/android}enableOnBackInvokedCallback"))
            self.run_script("check_family.py", root)
            self.run_script("new_app.py", *args, expected=2)
            module = root / "family/README.md"
            portable = root / ".agents/skills/pixel-apk/SKILL.md"
            guide = root / "docs/FAMILY-STYLE.md"
            extra = root / "family/Local.kt"
            module.write_text("Older kit")
            guide.write_text("Older guide")
            portable.unlink()
            extra.write_text("class Local")
            report = self.run_script("check_family.py", root, expected=1)
            for line in ("modified family/README.md", "extra family/Local.kt",
                         "missing .agents/skills/pixel-apk/SKILL.md", "modified docs/FAMILY-STYLE.md"):
                self.assertIn(line, report)
            self.run_script("sync_family.py", root, expected=1)
            self.assertEqual(module.read_text(), "Older kit")
            self.assertTrue(extra.is_file())
            self.assertFalse(portable.exists())
            extra.rename(root / "apps/counter/src/main/java/Local.kt")
            self.run_script("sync_family.py", root)
            self.run_script("check_family.py", root)
            self.assertIn("Already up to date", self.run_script("sync_family.py", root))
            (root / "family/build").mkdir()
            (root / "family/build/result").write_bytes(b"compiled output")
            self.run_script("check_family.py", root)
            (root / "family").rename(root / "previous-module")
            (root / ".agents/skills/pixel-apk").rename(root / "previous-skill")
            report = self.run_script("check_family.py", root, expected=1)
            self.assertIn("missing family/build.gradle.kts", report)
            self.assertIn("missing .agents/skills/pixel-apk/SKILL.md", report)
            self.run_script("sync_family.py", root)
            self.run_script("check_family.py", root)


if __name__ == "__main__":
    unittest.main()
