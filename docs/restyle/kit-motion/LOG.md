2026-12-06
Next: Implement five read-only motion rules, run controls, then scan the four checked-out apps.

# Kit motion

| Item | State | Evidence |
| --- | --- | --- |
| 1.1 | implemented | ClockProbeTest and FILM_CALIBRATION.md. Local Windows SDK sample passed. CI comparison pending. |
| 1.2 | implemented | film/Film.kt and TransitionFilmTest.tabPage passed in the local sample. Raw frames, reference images and JSON are exported under build/reports/film. |
| 1.3 | implemented | Eight bad controls produced exactly their expected rule sets. Four good controls and the first real film passed locally. CI runs the identical detector. |
| 1.4 | implemented | TransitionFilmTest exported 14 real transitions. PageHost handoff corrected; four residual findings are listed below. |
| 1.5 | implemented | Synthetic variable-frame-time lavfi recording: detector reports R3 on packet 6 at 320 ms. Recording commands and limitations are in flicker-check.md. |
| 1.6 | not run | Optional PixelCopy instrumentation deferred to preserve the test budget. Calibrated JVM films and timestamped phone input are implemented. |
| 2.1 | implemented | references/motion-map.md has 21 rows anchored to existing sources. New phone measurements remain reserved for the owner. |
| 2.2 | implemented | tests/test_motion_map.py isolates malformed tables, IDs, declaration and method lookup, sources, labels and gaps. |
| 2.3 | implemented | All FamilyMotion declarations have source labels. Canonical checker clean. Only comment lines changed in Kotlin. Material cubic controls matched AndroidX MotionTokens. |
| 2.4 | open | |
| 2.5 | open | |
| 3.1 | open | |
| 3.2 | open | |
| 3.3 | open | |
| 3.4 | open | |
| 3.5 | open | |
| 3.6 | open | |
| 4.1 | open | |
| 4.2 | open | |
| 4.3 | open | |
| 4.4 | open | |
| 4.5 | open | |

## Baseline

The branch starts at e0116f1. [Check skill](https://github.com/DKurocl/pixel-apk/actions/runs/47657438078) and [Scaffold gallery](https://github.com/DKurocl/pixel-apk/actions/runs/47657438171) passed on that commit. The Windows detector selected authenticated CI mode b and found Java 17 or newer. SDK discovery through its environment check returned false. Local sample execution will check the separately installed SDK.

The Clock pill and four icon trajectories have frame evidence in google-motion.md section 8. Navigation, menus, dialogs and messages have estimates in section 6. Switch thumb timing still needs a recording. The existing MorphFilmTest, NavFilmTest and NavUnderlayTest cover icons and the bottom bar. A gallery alone cannot verify intermediate frames or frame cadence.

## Controls

Pending calibration and control runs.

## Findings in kit parts

On the original PageHost, predictive-back-commit showed the parent, then the old child for one frame, then the parent again. The scanner caught R6 (measured frame 17 at 272 ms). The fix keeps gesture geometry until the new route is composed. The same film now passes. PageHost.kt is the one production file changed by item 1.4.

Four films retain findings. Open scan.json and the numbered PNGs in the Scaffold gallery artifact. On the sparse page-forward and page-back scenes the overlap of two fades reduces the visible ink (R4). On tab-bar, the old pill fades before the new pill finishes growing (R4). On number-tick the spatial spring brings two small glyphs through different positions, which briefly moves the pixel-distance estimate backwards (R6). The frames were inspected. These are open comparison questions for a phone recording. The raw CLI exits 1 on them. The CI comparison in tests/check_reviewed_films.py rejects new films/rules, findings outside the reviewed time intervals, and worse severity. The bounded observations are in film-findings.json. Neither detector thresholds nor motion values changed.

## Seen in apps

Read-only scan scheduled for item 2.4.

## Прогалини інструмента

The starting kit has no calibrated transition capture, loading state machine or cross-reference from each motion constant to evidence.

## Questions for me

Do the page fades, rolling digits and transfer of pill ink match the phone? Record the scenarios in the final report before changing these timings.
