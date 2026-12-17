"""Exercise the shared kit on clean apps and deliberate visual and runtime changes."""
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

SCRIPTS = Path(__file__).resolve().parents[1] / ".agents/skills/pixel-apk/scripts"


class Contract(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name) / "demo"

    def script(self, name, *args, error=None):
        result = subprocess.run([sys.executable, SCRIPTS / name, *args], capture_output=True, text=True)
        if error:
            self.assertNotEqual(result.returncode, 0)
            self.assertIn(error, result.stderr)
        else:
            self.assertEqual(result.returncode, 0, result.stderr)

    def add(self, name, *flags, error=None):
        self.script("new_app.py", "--root", self.root, "--package", "org.example." + name, "--title",
                    name.title(), "--name", name, *flags, error=error)
        return self.root / "apps" / name / "src/main"

    def check(self, error=None, release=True):
        self.script("check_design.py", self.root, *(["--release"] if release else []), error=error)

    def test_distinct_symbols_and_no_unapproved_overrides(self):
        res = self.add("notes") / "res"
        self.add("second", "--mark", "notes", error="already assigned")
        self.add("second", "--mark", "lab")
        self.check()
        override = res / "drawable-night/ic_launcher_foreground.xml"
        override.parent.mkdir()
        override.write_text("<vector/>")
        self.check("competing launcher")
        override.unlink()
        for name, value, new, message in (
                ("drawable/ic_launcher_foreground.xml", "#215EFA", "#FFFFFF", "regenerate"),
                ("drawable/ic_launcher_monochrome.xml", "evenOdd", "nonZero", "regenerate"),
                ("values/strings.xml", "#FFFFFFFF", "#FFEEDDFF", "single white")):
            file = res / name
            saved = file.read_text()
            file.write_text(saved.replace(value, new))
            self.check(message)
            file.write_text(saved)

    def test_generic_scaffold_cannot_ship(self):
        self.add("example")
        self.check(release=False)
        self.check("register a catalogue mark")

    def test_optional_client_and_shared_ui(self):
        main = self.add("counter", "--nano")
        self.check(release=False)
        self.check("connect FamilyBrief")
        file = main / "java/Probe.kt"
        file.write_text("// FamilyBrief()\n/* NanoSettingsPage() */")
        self.check("connect NanoSettingsPage")
        file.write_text("FamilyBrief(onAsk = callback)")
        self.check("use FamilyAskPage", release=False)
        file.write_text("fun SummaryLines() {}")
        self.check("shared brief", release=False)
        file.write_text("import com.google.mlkit.genai.prompt.Generation")
        self.check("only FamilyNanoClient", release=False)
        file.write_text("fun MyButton() = Icon(image)")
        self.check("Symbol and Glyph", release=False)
        file.unlink()
        adapter = main / "java/FamilyNanoClient.kt"
        saved = adapter.read_text()
        adapter.write_text(saved.replace("8_000L", "100L"))
        self.check("exact shared", release=False)
        adapter.write_text(saved)
        manifest = main / "AndroidManifest.xml"
        manifest.write_text(manifest.read_text().replace('tools:node="remove"', 'tools:node="merge"'))
        self.check("disable ML Kit", release=False)


if __name__ == "__main__":
    unittest.main()
