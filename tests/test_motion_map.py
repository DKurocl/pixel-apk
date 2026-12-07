from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/".agents/skills/pixel-apk/scripts"))
from check_motion_map import HEAD, validate


class MotionMapControls(unittest.TestCase):
    def setUp(self):
        temp=tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root=Path(temp.name)
        def put(path,content):
            p=self.root/path
            p.parent.mkdir(parents=True,exist_ok=True)
            p.write_text(content,encoding="utf8")
            return p
        self.main=put("assets/family-kit/src/main/FamilyMotion.kt",
                      "object FamilyMotion {\n // motion: MM-01 eye notes.md#1\n val clock = 1\n}")
        put("assets/family-kit/src/test/Probe.kt","class Probe { fun frames() {} }\nclass Other { fun unrelated() {} }")
        put("references/notes.md","## 1. Source\n")
        self.map=put("references/motion-map.md","")
        self.rows=["| "+" | ".join(HEAD)+" |","| "+" | ".join(["---"]*7)+" |"]
        self.rows += [f"| MM-{i:02} | Test | | notes.md#1 | eye | `FamilyMotion` | `Probe.frames` |" for i in range(1,22)]
    def check(self,expected):
        self.map.write_text("\n".join(self.rows),encoding="utf8")
        errors,gaps=validate(self.root)
        codes=[e.partition(":")[0] for e in errors]
        print(self._testMethodName, "observed",codes,"expected",expected)
        self.assertEqual(expected,codes)
        return gaps
    def test_good(self): self.check([])
    def test_platform_source_entry(self):
        (self.root/"references/motion-sources.md").write_text("## 1. Standard spring\n")
        text = self.main.read_text().replace("eye notes.md#1","platform motion-sources.md#1")
        self.main.write_text(text)
        self.check([])
        self.main.write_text(text.replace("motion-sources.md#1","motion-sources.md#99"))
        self.check(["annotation-source"])

    def test_header(self):
        self.rows[0]=self.rows[0].replace("situation","item")
        self.check(["table"])
    def test_columns(self):
        self.rows[-1]+=" extra |"
        self.check(["table"])
    def test_duplicate(self):
        self.rows.append(self.rows[-1])
        self.check(["duplicate"])
    def test_missing(self):
        self.rows.pop()
        self.check(["missing"])
    def test_label(self):
        self.rows[-1]=self.rows[-1].replace(" eye "," infer ")
        self.check(["label"])
    def test_kit(self):
        self.rows[-1]=self.rows[-1].replace("FamilyMotion","Ghost")
        self.check(["kit"])
    def test_class(self):
        self.rows[-1]=self.rows[-1].replace("Probe.frames","Missing")
        self.check(["test"])
    def test_method_wrong_class(self):
        self.rows[-1]=self.rows[-1].replace("Probe.frames","Other.frames")
        self.check(["test"])
    def test_file(self):
        self.rows[-1]=self.rows[-1].replace("notes.md","absent.md")
        self.check(["source"])
    def test_section(self):
        self.rows[-1]=self.rows[-1].replace("notes.md#1","notes.md#9")
        self.check(["source"])
    def test_constant(self):
        self.main.write_text("object FamilyMotion {\n val clock=2\n}")
        self.check(["constant"])
    def test_row(self):
        self.main.write_text(self.main.read_text().replace("MM-01","MM-99"))
        self.check(["row"])
    def test_gap(self):
        self.rows[-1]=self.rows[-1].replace("eye","needs-measurement").replace("`Probe.frames`","none")
        self.assertEqual(1,len(self.check([])))


if __name__=="__main__":
    unittest.main(verbosity=2)
