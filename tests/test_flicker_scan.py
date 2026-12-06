"""Positive and negative controls go through the production detector."""
from pathlib import Path
import sys
import unittest
import json
import shutil
import subprocess
import tempfile

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/".agents/skills/pixel-apk/scripts"))
import flicker_scan as scan


class Controls(unittest.TestCase):
    def setUp(self):
        self.np, _ = scan.libraries()
        self.before = self.np.empty((24, 80, 3), dtype="float32")
        self.after = self.before.copy()
        self.before[:] = (0.8, 0.2, 0.2)
        self.after[:] = (0.2, 0.8, 0.2)
        self.before[:, :8] = 0
        self.after[:, :8] = 0
        self.spec = dict(name="control", kind="move", page=[0,0,0], settle_ms=180, stable=["anchor"])

    def mix(self, positions):
        return [self.before*(1-t)+self.after*t for t in positions]

    def verify(self, frames, expected=(), shift=None):
        observations = [(i*16,frame,{"anchor":[3 if shift==i else 0,0,10,10]}) for i,frame in enumerate(frames)]
        found = scan.compare(observations,self.before,self.after,self.spec,0.002)["violations"]
        rules=sorted({issue["rule"] for issue in found})
        print(self._testMethodName, "observed", rules, "expected", sorted(expected))
        self.assertEqual(sorted(expected),rules)

    def test_linear(self):
        self.verify(self.mix([i/10 for i in range(11)]))

    def test_no_visible_change(self):
        self.after=self.before.copy()
        self.verify(self.mix([0,.5,1]),["R0"])
        self.spec["static"]=True
        self.verify(self.mix([0,.5,1]))

    def test_low_contrast_card_crossfade(self):
        self.before[:]=0
        self.after[:]=0
        self.before[:,:32]=.038
        self.after[:,48:]=.038
        self.verify(self.mix([0,.5,1]))
        self.verify([self.before,self.np.zeros_like(self.before),self.after],["R4"])

    def test_stall_and_declared_hold(self):
        seq=self.mix([0,.2,.4,.4,.4,.8,1])
        self.verify(seq,["R9"])
        self.spec["holds"]=[[48,64]]
        self.verify(seq)

    def test_packet_gap_is_report_only(self):
        self.spec.update(video=True, stable=[])
        times = [0, 16, 32, 96, 112, 128]
        frames = zip(times, self.mix([0, .2, .4, .6, .8, 1]), [{}] * len(times))
        report = scan.compare(frames, self.before, self.after, self.spec, .006)
        self.assertEqual([], report["violations"])
        self.assertEqual([(3, 64)], [(row["frame"], row["gap_ms"]) for row in report["warnings"]])
        print("R9 packet warning only:", report["warnings"])

    def test_slow_tail(self):
        self.verify(self.mix([0,.6,.9,.99,.994,.995,.997,1]))

    def test_pill_growth(self):
        self.before[:]=0
        self.after[:]=0
        self.before[7:17,35:45]=1
        self.after[7:17,15:65]=1
        frames=[]
        for w in range(0,21,2):
            frame=self.before.copy()
            frame[7:17,35-w:45+w]=1
            frames.append(frame)
        self.verify(frames)

    def test_clean_cut(self):
        self.spec["kind"]="cut"
        self.verify(self.mix([0,0,1,1]))

    def test_spring(self):
        self.spec["overshoot"]=True
        self.verify(self.mix([0,.38,.73,.96,1.08,1.04,1.01,1]))

    def test_mid_fade_blink(self):
        self.verify(self.mix([0,.16,.32,.46,0,.48,.68,.84,1]),["R3","R6"])

    def test_blank(self):
        frames=self.mix([0,.2,.45,.49,.51,.55,.8,1])
        frames[4]=self.np.zeros_like(self.before)
        self.verify(frames,["R3","R4"])

    def test_ghost(self):
        self.spec["settle_ms"]=64
        self.verify(self.mix([0,.25,.6,.87,.9,1,1]),["R5"])

    def test_wrong_end(self):
        frames=self.mix([0,.2,.4,.6,.72,1])
        frames[-1]=self.np.roll(self.after,8,axis=1)
        self.verify(frames,["R2"])

    def test_wrong_start(self):
        self.verify(self.mix([.1,.2,.4,.6,.8,1]),["R1"])

    def test_cut_intermediate(self):
        self.spec["kind"]="cut"
        self.verify(self.mix([0,0,.5,1,1]),["R7"])

    def test_reversal(self):
        self.verify(self.mix([0,.3,.55,.5,.42,.35,.45,.64,.84,1]),["R6"])

    def test_tag_shift(self):
        self.verify(self.mix([0,.25,.5,.75,1]),["R8"],shift=2)


class PhoneRecording(unittest.TestCase):
    @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "ffmpeg and ffprobe required")
    def test_known_blink_packet(self):
        with tempfile.TemporaryDirectory() as temp:
            clip=Path(temp)/"blink.mkv"
            report=Path(temp)/"scan.json"
            # Nonuniform packet spacing after frame four exercises timestamp-based decoding.
            subprocess.run(["ffmpeg","-nostdin","-v","error","-f","lavfi","-i",
                            "color=black:s=96x64:r=25:d=0.4",
                            "-vf","drawbox=x=10:y=10:w=62:h=36:color=white:t=fill:enable='eq(n,6)',setpts='PTS+if(gte(N,4),2,0)'",
                            "-fps_mode","passthrough","-c:v","ffv1",str(clip)],check=True)
            rc=scan.main(["video",str(clip),"--from","0","--to","0.6","--json",str(report)])
            self.assertEqual(1,rc)
            result=json.loads(report.read_text())[0]
            self.assertEqual([(6,320)],[(i["frame"],round(i["t_ms"])) for i in result["violations"] if i["rule"]=="R3"])


if __name__=="__main__":
    unittest.main(verbosity=2)
