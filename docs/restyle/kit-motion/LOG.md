2026-12-06
Next: Capture every kit transition, inspect measured violations, and add the video control.

# Kit motion

| Item | State | Evidence |
| --- | --- | --- |
| 1.1 | implemented | ClockProbeTest and FILM_CALIBRATION.md. Local Windows SDK sample passed. CI comparison pending. |
| 1.2 | implemented | film/Film.kt and TransitionFilmTest.tabPage passed in the local sample. Raw frames, reference images and JSON are exported under build/reports/film. |
| 1.3 | implemented | Eight bad controls produced exactly their expected rule sets. Four good controls and the first real film passed locally. CI runs the identical detector. |
| 1.4 | open | |
| 1.5 | open | |
| 1.6 | open | |
| 2.1 | open | |
| 2.2 | open | |
| 2.3 | open | |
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

No findings recorded at baseline.

## Seen in apps

Read-only scan scheduled for item 2.4.

## Прогалини інструмента

The starting kit has no calibrated transition capture, loading state machine or cross-reference from each motion constant to evidence.

## Questions for me

None at baseline.
