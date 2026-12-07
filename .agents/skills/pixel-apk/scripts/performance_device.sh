#!/usr/bin/env bash
set -euo pipefail
[[ "$APP" =~ ^[a-z][a-z0-9-]*$ ]]
mkdir -p evidence
args=("-PmeasureApp=$APP" "-PtargetPackage=$PACKAGE" --max-workers=1)
adb -e root
adb -e wait-for-device
adb -e shell input keyevent KEYCODE_WAKEUP
adb -e shell wm dismiss-keyguard
bash gradlew "${args[@]}" ":apps:$APP:generateBaselineProfile" -Pandroid.testInstrumentationRunnerArguments.class=owner.performance.benchmark.Profile
profile=$(find "apps/$APP/src" -path '*/generated/baselineProfiles/baseline-prof.txt' -print -quit)
test -s "$profile"
cp "$profile" evidence/baseline-prof.txt
bash gradlew "${args[@]}" :benchmark:connectedBenchmarkReleaseAndroidTest -Pandroid.testInstrumentationRunnerArguments.class=owner.performance.benchmark.Timing
bash gradlew "${args[@]}" ":apps:$APP:installBenchmarkRelease"
python3 .agents/skills/pixel-apk/scripts/idle_cost.py "$PACKAGE" "apps/$APP/SPEC.md" evidence/idle
