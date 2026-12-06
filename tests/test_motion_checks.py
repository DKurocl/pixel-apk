from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/".agents/skills/pixel-apk/scripts"))
import check_motion as check


class MotionRules(unittest.TestCase):
    def test_controls(self):
        cases={
            "MOT-1":("spring<Float>(0.5f)","FamilyMotion.pillSpring"),
            "MOT-2":("AnimatedContent(page) {}","PageHost(page) {}"),
            "MOT-3":("modifier.animateContentSize()","modifier.heightIn(min = height)"),
            "MOT-4":("items.collectAsState(initial = emptyList())","items.collectAsState(initial = Load.Loading)"),
            "MOT-5":("androidx.compose.material3.Switch(on, action)","SwitchRow(place, title, null, on, onChange = action)"),
        }
        for rule,(bad,good) in cases.items():
            with self.subTest(rule=rule):
                found=[r for _,r,_ in check.scan_text(bad)]
                self.assertEqual([rule],found)
                self.assertEqual([],list(check.scan_text(good)))
                self.assertEqual([],list(check.scan_text(bad+" // family-allow: "+rule+" reference comparison")))
                self.assertEqual([],list(check.scan_text("// family-allow: "+rule+" reference comparison\n"+bad)))
                self.assertEqual(found,[r for _,r,_ in check.scan_text("// family-allow: "+rule+"\n"+bad)])
                print(rule,"bad",found,"good []")
    def test_arriving_data_uses_the_shipped_host(self):
        for bad in ("Crossfade(state)", "val items = source.collectAsState(emptyList())"):
            messages = [message for _, _, message in check.scan_text(bad)]
            self.assertEqual(1, len(messages))
            self.assertIn("LoadHost", messages[0])
            self.assertNotIn("planned", messages[0])
        self.assertEqual([], list(check.scan_text("LoadHost(state, messages, slot, skeleton, empty, content)")))

    def test_nested_multiline_state(self):
        for text in ("f.stateIn(scope, SharingStarted.WhileSubscribed(5_000),\n null)",
                     "mutableStateOf<List<String>>(emptyList())","f.collectAsState(emptyList())",
                     "f.stateIn(initialValue=emptyList<Row>(), scope=scope, started=started)"):
            self.assertEqual(["MOT-4"],[r for _,r,_ in check.scan_text(text)])
        self.assertEqual([],list(check.scan_text("f.stateIn(scope, started, Load.Ready(emptyList()))")))
    def test_literals_and_nested_comments(self):
        self.assertEqual([(5,"MOT-5")],[(n,r) for n,r,_ in check.scan_text(
            '/* outer /* nested */ Button() */\nval s="""Switch()\nButton()"""\n// spring()\nButton({})')])
    def test_scopes_and_status(self):
        with tempfile.TemporaryDirectory() as path:
            root=Path(path)
            for d in ("family","build","app/src/test","app/src/androidTest",".agents","app/src/main"):
                p=root/d/"Sample.kt"
                p.parent.mkdir(parents=True)
                p.write_text("Button()")
            self.assertEqual(1,len(list(check.scan(root))))
            self.assertEqual(0,check.main([path]))
            self.assertEqual(1,check.main([path,"--strict"]))


if __name__=="__main__":
    unittest.main(verbosity=2)
