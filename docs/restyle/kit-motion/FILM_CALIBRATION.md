# Film clock calibration

ClockProbeTest measures a linear bar over 1000 ms (choice of test signal). It counts magenta pixels halfway down each image, converts the width back to elapsed animation time and records the Compose clock immediately before and after each capture. Every combination runs three consecutive times. The table contains the measured Windows sample results in ms. The Scaffold gallery step prints the full per-repeat CSV and uploads it with the films.

| Method | Requested | Actual clock step | Capture shift | Rendered step |
| --- | ---: | ---: | ---: | ---: |
| compose | 0 | 0 | 0 | 0 |
| compose | 8 | 16 | 0 | 16 |
| compose | 16 | 16 | 0 | 16 |
| compose | 33 | 48 | 0 | 48 |
| decor | 0 | 0 | 0 | 0 |
| decor | 8 | 16 | 0 | 16 |
| decor | 16 | 16 | 0 | 16 |
| decor | 33 | 48 | 0 | 48 |

Use `onRoot().captureToImage()` with automatic advancement disabled and one explicit 16 ms step per frame. Both capture paths added zero clock time in this probe. The Compose root also excludes the Android window decorations. Record the clock value for each capture. This sample measures virtual time only. The phone scanner uses packet timestamps.

## Exact sub-frame advances and the injected clock

Measured in the app generated from the pinned Compose toolchain. Across three exact 1 ms steps both capture paths gained 1 ms of virtual time per call and zero rendered progress. Across three exact 8 ms steps, Compose showed 0, 16, 0 ms of bar movement. Decor showed 16, 0, 16 ms. The phase differs because the trials run consecutively. Neither path showed newly drawn 8 ms intervals. No capture added time. [Original calibration on CI](https://github.com/DKurocl/pixel-apk/actions/runs/47666664065).

The Android test rule in ui-test-android 1.12.1 constructs its own frame clock, whose source sets `private const val DefaultFrameDelay = 16_000_000L`. The effect context probe supplies an 8.333333 ms test clock and counts requests. An unrequested clock cannot alter frame cadence. The output lists both explicit clock time and observed width change. [Published versioned source archive](https://dl.google.com/dl/android/maven2/androidx/compose/ui/ui-test-android/1.12.1/ui-test-android-1.12.1-sources.jar). Android's guide says the normal advance rounds to a frame multiple. [Test animations](https://developer.android.com/develop/ui/compose/animation/testing).

Films use the rule's 16 ms frame grid (nominal 60 Hz class). The target phone is 120 Hz. Frame waits before a delayed animation can put the first visible pixel later in the virtual film. Separate that start difference from the subsequent shape comparison. Phone display timing requires an actual device.
