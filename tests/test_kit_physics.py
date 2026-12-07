import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'.agents/skills/pixel-apk/scripts'))
from check_kit_physics import findings

good = ['tween(FamilyMotion.activityTravel)', 'delay(FamilyMotion.busyPoll.toLong())', 'text("spring(42)")', '/* delay(100) */ snap()']
bad = ['androidx.compose.animation.core.spring<Float>(stiffness = 300f)', 'tween<Float>(durationMillis = 86)', 'CubicBezierEasing(a,b,c,d)', 'delay(12L)', 'val durationMs: Int = 450', 'setDuration(220)', 'PathInterpolator(path)']
for source in good: assert not list(findings(source)), source
for source in bad: assert list(findings(source)), source
print('Registered settings, comments and strings accepted; seven independent violations rejected.')
