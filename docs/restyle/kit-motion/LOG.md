2026-12-06
Next: Use the shared Clock indicator, portable screen recipes and screenshot checks in new samples. The Back candidate now has a strict two-gesture phone gate. Its callback inputs are reconstructed from pre-fling geometry.

# Kit motion

| Item | State | Evidence |
| --- | --- | --- |
| 1.1 | done | ClockProbeTest and FILM_CALIBRATION.md. Local Windows SDK sample passed. `ccb37af`. [Check skill 47664583336](https://github.com/DKurocl/pixel-apk/actions/runs/47664583336) [Scaffold gallery 47664583423](https://github.com/DKurocl/pixel-apk/actions/runs/47664583423) |
| 1.2 | done | film/Film.kt and TransitionFilmTest.tabPage passed in the local sample. Raw frames, reference images and JSON are exported under build/reports/film. `b46c59c`. [Check skill 47664754464](https://github.com/DKurocl/pixel-apk/actions/runs/47664754464) [Scaffold gallery 47664754380](https://github.com/DKurocl/pixel-apk/actions/runs/47664754380) |
| 1.3 | done | Eight bad controls produced exactly their expected rule sets. Four good controls and the first real film passed locally. CI runs the identical detector. `b07c5d6`. [Check skill 47664906035](https://github.com/DKurocl/pixel-apk/actions/runs/47664906035) [Scaffold gallery 47664906110](https://github.com/DKurocl/pixel-apk/actions/runs/47664906110) |
| 1.4 | done | TransitionFilmTest exported 14 real transitions. PageHost handoff corrected; four residual findings are listed below. `533dade`. [Check skill 47665334199](https://github.com/DKurocl/pixel-apk/actions/runs/47665334199) [Scaffold gallery 47665334260](https://github.com/DKurocl/pixel-apk/actions/runs/47665334260) |
| 1.5 | done | Synthetic variable-frame-time lavfi recording: detector reports R3 on packet 6 at 320 ms. Recording commands and limitations are in flicker-check.md. `38337f4`. [Check skill 47665433995](https://github.com/DKurocl/pixel-apk/actions/runs/47665433995) [Scaffold gallery 47665434002](https://github.com/DKurocl/pixel-apk/actions/runs/47665434002) |
| 1.6 | not run | Optional PixelCopy instrumentation deferred to preserve the test budget. Calibrated JVM films and timestamped phone input are implemented. |
| 2.1 | done | references/motion-map.md has 21 rows anchored to existing sources. New phone measurements remain reserved for the owner. `af6db0b`. [Check skill 47665623949](https://github.com/DKurocl/pixel-apk/actions/runs/47665623949) [Scaffold gallery 47665623933](https://github.com/DKurocl/pixel-apk/actions/runs/47665623933) |
| 2.2 | done | tests/test_motion_map.py isolates malformed tables, IDs, declaration and method lookup, sources, labels and gaps. `df88b17`. [Check skill 47665735022](https://github.com/DKurocl/pixel-apk/actions/runs/47665735022) [Scaffold gallery 47665735032](https://github.com/DKurocl/pixel-apk/actions/runs/47665735032) |
| 2.3 | done | All FamilyMotion declarations have source labels. Canonical checker clean. Only comment lines changed in Kotlin. Material cubic controls matched AndroidX MotionTokens. `6d41a11`. [Check skill 47665872071](https://github.com/DKurocl/pixel-apk/actions/runs/47665872071) [Scaffold gallery 47665872072](https://github.com/DKurocl/pixel-apk/actions/runs/47665872072) |
| 2.4 | done | Strict complete sample clean. Controls for all five rules pass locally. Four app branches and three examples per rule are recorded below. `2d84024`. [Check skill 47666139162](https://github.com/DKurocl/pixel-apk/actions/runs/47666139162) [Scaffold gallery 47666139160](https://github.com/DKurocl/pixel-apk/actions/runs/47666139160) |
| 2.5 | done | Style sections 10 and 13 and the skill Checks list now route to both validators. `606bb89`. [Check skill 47666151449](https://github.com/DKurocl/pixel-apk/actions/runs/47666151449) [Scaffold gallery 47666151448](https://github.com/DKurocl/pixel-apk/actions/runs/47666151448) |
| 3.1 | done | Loading design below defines types, final bounds, timing ownership, cache, retry, transient errors and late fields. `7c8355e`. [Check skill 47666285848](https://github.com/DKurocl/pixel-apk/actions/runs/47666285848) |
| 3.2 | done | Load.kt, FamilyMotion.kt and Buttons.kt implement the state contract. Existing FamilyButton callers compile in Design Lab. `04e125c`. [Check skill 47666404733](https://github.com/DKurocl/pixel-apk/actions/runs/47666404733) [Scaffold gallery 47666404713](https://github.com/DKurocl/pixel-apk/actions/runs/47666404713) |
| 3.3 | done | All nine failing controls verified in the CI 47666664065 artifact at e89768f. Temporary test variant removed; nine healthy regressions retained. `25dd42c`. [Check skill 47675403960](https://github.com/DKurocl/pixel-apk/actions/runs/47675403960) [Scaffold gallery 47675403935](https://github.com/DKurocl/pixel-apk/actions/runs/47675403935) |
| 1.1b | done | ClockProbeTest measures 1/8 ms exact advances and rejects a custom frame clock assumption; 16 ms drawing confirmed. NavFilmTest and google-motion.md section 8 corrected. `806ec4b`. [Check skill 47675613990](https://github.com/DKurocl/pixel-apk/actions/runs/47675613990) [Scaffold gallery 47675614021](https://github.com/DKurocl/pixel-apk/actions/runs/47675614021) |
| 1.3b | done | Fourteen dark xxhdpi films, raw results and controls below. R0 catches the faint bar chart. `f2da45d`. [Check skill 47676215954](https://github.com/DKurocl/pixel-apk/actions/runs/47676215954) [Scaffold gallery 47676215953](https://github.com/DKurocl/pixel-apk/actions/runs/47676215953) |
| 1.2b | done | Actual bar, page, Back and FAB values exported and validated by check_film_values.py; pixel-derived label opacity is documented. `0ad4ea2`. [Check skill 47676619535](https://github.com/DKurocl/pixel-apk/actions/runs/47676619535) [Scaffold gallery 47676619560](https://github.com/DKurocl/pixel-apk/actions/runs/47676619560) |
| 1.4b | done | Real ramp, hold, release and tables below. Four of twelve Clock widths inside joint tolerance. `bb10dd1`. [Check skill 47676839585](https://github.com/DKurocl/pixel-apk/actions/runs/47676839585) [Scaffold gallery 47676839496](https://github.com/DKurocl/pixel-apk/actions/runs/47676839496) |
| 2.1b | done | 41 checked source entries, 21 mapped situations, new missing-entry control. `c14740a`. [Check skill 47677082412](https://github.com/DKurocl/pixel-apk/actions/runs/47677082412) [Scaffold gallery 47677082446](https://github.com/DKurocl/pixel-apk/actions/runs/47677082446) |
| 3.4 | done | Six live cases, 39 stage images plus 11 existing screens reviewed; defect list and fixes below. `139b02c`. [Check skill 47677399953](https://github.com/DKurocl/pixel-apk/actions/runs/47677399953) [Scaffold gallery 47677399909](https://github.com/DKurocl/pixel-apk/actions/runs/47677399909) |
| 3.5 | done | Guide section 8 and SKILL document LoadHostTest; MOT-2 and MOT-4 fixtures require the shipped host. `bcfc90a`. [Check skill 47677456554](https://github.com/DKurocl/pixel-apk/actions/runs/47677456554) [Scaffold gallery 47677456450](https://github.com/DKurocl/pixel-apk/actions/runs/47677456450) |
| 3.6 | done | Seventeen films scanned. New cases and raw busy-button observation below. `664466a`. [Check skill 47677625685](https://github.com/DKurocl/pixel-apk/actions/runs/47677625685) [Scaffold gallery 47677625647](https://github.com/DKurocl/pixel-apk/actions/runs/47677625647) |
| 4.1 | done | CI 47677625685 and 47677625647 on 664466a. Scaffold 484 s; family 38.926s; added suites 35.465 s. Final head is checked again after the phone list. `057cda5`. [Check skill 47678548933](https://github.com/DKurocl/pixel-apk/actions/runs/47678548933) |
| 4.2 | done | Read style, kit README and SKILL from the top. Corrected page evidence, ink, R0/R9, timing and check references. `e7ab0f5`. [Check skill 47678187230](https://github.com/DKurocl/pixel-apk/actions/runs/47678187230) [Scaffold gallery 47678186980](https://github.com/DKurocl/pixel-apk/actions/runs/47678186980) |
| 4.3 | done | 21 rows resolve; strict sample exits 0; the 12 evidence gaps are given below and in the report. `1024db0`. [Check skill 47678219160](https://github.com/DKurocl/pixel-apk/actions/runs/47678219160) |
| 4.4 | done | KIT_MOTION.md covers all 25 original complaint lines, controls, readings, app counts, gaps and research provenance. `343cf4b`. [Check skill 47678566893](https://github.com/DKurocl/pixel-apk/actions/runs/47678566893) |
| 4.5 | done | Prioritized recording scenarios, 120 Hz dark originals, precise gestures and durations in KIT_MOTION.md. `6cb71fd`. [Check skill 47678582097](https://github.com/DKurocl/pixel-apk/actions/runs/47678582097) [Scaffold gallery 47678582102](https://github.com/DKurocl/pixel-apk/actions/runs/47678582102) |
| 4.4b | done | All used R1 and R2 leads grouped by numbered first-party entries; unverified leads explicitly listed. `343cf4b`. [Check skill 47678566893](https://github.com/DKurocl/pixel-apk/actions/runs/47678566893) |
| 4.5b | done | 12 independently calculated comparisons plus the three film questions and later physical trace. `6cb71fd`. [Check skill 47678582097](https://github.com/DKurocl/pixel-apk/actions/runs/47678582097) [Scaffold gallery 47678582102](https://github.com/DKurocl/pixel-apk/actions/runs/47678582102) |
| 5.1 | done | `51b1017`. Both 12-row tables verified in the CI log: first visible 4/12, motion start 11/12. [Check skill 47681653820](https://github.com/DKurocl/pixel-apk/actions/runs/47681653820) · [Scaffold gallery 47681653915](https://github.com/DKurocl/pixel-apk/actions/runs/47681653915) |
| 5.2 | done | [Android 17 and pinned AndroidX with line quotes, prototype and scan](PREDICTIVE_BACK.md). `e3f325c`. [Check skill 47682959388](https://github.com/DKurocl/pixel-apk/actions/runs/47682959388) · [Scaffold gallery 47682959419](https://github.com/DKurocl/pixel-apk/actions/runs/47682959419). Both preview tests ran. [57 measured frames per gesture and reference models](BACK_PREVIEW_FRAMES.md). |
| 6.1 | done | [Corrected Shell model, B1/B2 phone fits](PREDICTIVE_BACK.md), [time-matched render](PHONE_BACK_FRAMES.md). Supersedes the linear Shell time in steps 1.4b and 5.2. `3aa4516`, [Check skill](https://github.com/DKurocl/pixel-apk/actions/runs/47686633058), [Scaffold gallery](https://github.com/DKurocl/pixel-apk/actions/runs/47686633093). |
| 6.2 | done | All 26 clips, 55,856 packets paired with frames, [numeric index](PHONE_INDEX.md) and [12 measured checks](PHONE_CHECKS.md). |
| 6.3 | done | Movies3 includes both-edge holds, cancels, Clock launch and sustained tab press, and repeated Settings switches. [Recording decision](PHONE_CHECKS.md#чи-потрібно-ще-щось-записувати). |
| 7.1 | done | [Portable screen recipes and screenshot comparison](../../../.agents/skills/pixel-apk/references/screen-reference.md), generated counter tested in four theme/font variants and checked against selected-tab controls. |
| 7.2 | done | [Independent hold radius and calibrated Back replay](PREDICTIVE_BACK.md). Six tests of the proposed PageHost pass locally. B1 loses matched points. B2 width RMS falls on both layers. |
| 7.3 | done | [Clock indicator outline](CLOCK_OUTLINE.md). Geometric change in the shared kit, with a numeric phone profile and a negative control against the old rendering. |
| 8.1 | done | Both Settings gestures pass the 1 dp gate at all 123 registered points. See the [per-frame results](PHONE_BACK_FRAMES.md) and [B1 regression analysis](PREDICTIVE_BACK.md). |

## Baseline

The branch starts at e0116f1. [Check skill](https://github.com/DKurocl/pixel-apk/actions/runs/47657438078) and [Scaffold gallery](https://github.com/DKurocl/pixel-apk/actions/runs/47657438171) passed on that commit. The Windows detector selected authenticated CI mode b and found Java 17 or newer. SDK discovery through its environment check returned false. Local sample execution will check the separately installed SDK.

The Clock pill and four icon trajectories have frame evidence in google-motion.md section 8. Navigation, menus, dialogs and messages have estimates in section 6. Switch thumb timing still needs a recording. The existing MorphFilmTest, NavFilmTest and NavUnderlayTest cover icons and the bottom bar. A gallery alone cannot verify intermediate frames or frame cadence.

## Controls

| Detector | Bad control | Good control | CI result |
| --- | --- | --- | --- |
| R1, R2 | Wrong first image, shifted last image | Linear fade | Exact rule sets, passed |
| R3, R4 | Return to start in the middle, blank page | Monotonic pill growth | R3/R6 and R3/R4 respectively, passed |
| R5, R6 | Late ghost, backwards step | Overshooting spring | Exact rule sets, passed |
| R7, R8 | Cut with an intermediate, displaced stable tag | Clean cut, stable bounds | Exact rule sets, passed |
| Packet timestamps | Known blink in variable-rate synthetic clip | Other packets in the same clip | Correct packet and timestamp |

Part 1 finished at 38337f4. [Check skill](https://github.com/DKurocl/pixel-apk/actions/runs/47665433995) and [Scaffold gallery](https://github.com/DKurocl/pixel-apk/actions/runs/47665434002) passed. The latter includes the calibration CSV, control output, films and raw violations.

## Loading design

A source exposes `Load<T>` as Loading, Ready(value, refreshing), Empty or Failed(message, retry). Use a StateFlow in the ViewModel. Initialize it from storage with Ready(cached, refreshing = true) when a value is already known, otherwise Loading. A successful query publishes Ready or explicit Empty. A refresh failure publishes Failed. Pass its current value to LoadHost. Scope a changed item identity with Compose key.

LoadHost owns one bounded content rectangle. Supply the final page or component space and use the same layout for its skeleton and content. The first composition displays cached content or the skeleton. Only a skeleton that actually appeared incurs minimum dwell. A refresh retains the last successful content, reserves space for an overlay indicator, and delays the indicator. A refresh error goes through Messages. An initial error offers a single Retry action using EmptyState.

LateText takes a Pending, Known or Unavailable field. It reserves one text line even while blank. It reads the page's first-result status from LoadHost. A busy FamilyButton keeps one icon slot throughout the action. Both refresh and busy indicators share their delay and minimum dwell. Default 150 ms delay and 200 ms minimum are choices, pending phone measurements.

## Findings in kit parts

On the original PageHost, predictive-back-commit showed the parent, then the old child for one frame, then the parent again. The scanner caught R6 (measured frame 17 at 272 ms). The fix keeps gesture geometry until the new route is composed. The same film now passes. PageHost.kt is the one production file changed by item 1.4.

Historical light/mdpi baseline, superseded by the dark xxhdpi review below. Four films retained findings. Open scan.json and the numbered PNGs in the Scaffold gallery artifact. On the sparse page-forward and page-back scenes the overlap of two fades reduces the visible ink (R4). On tab-bar, the old pill fades before the new pill finishes growing (R4). On number-tick the spatial spring brings two small glyphs through different positions, which briefly moves the pixel-distance estimate backwards (R6). The frames were inspected. These are open comparison questions for a phone recording. The raw CLI exits 1 on them. The CI comparison in tests/check_reviewed_films.py rejects new films/rules, findings outside the reviewed time intervals, and worse severity. The bounded observations are in film-findings.json. Neither detector thresholds nor motion values changed.

## Seen in apps

Counts and locations appear in the read-only app scan below.

## Прогалини інструмента

At the start, the kit had no calibrated transition capture, loading state machine or cross-reference from each motion constant to evidence.

## Questions for me

Should the internal page follow the tested MDC drag and the visible portion of the Shell exit? At callback 0.211 the current scale/X are 0.979/0.0 dp and the candidate gives 0.937/6.3 dp. The proposed 90 ms fade replaces a 130 ms commit. The candidate has one measured frame of startup latency and an R9 on commit. [Source lines, films and tradeoffs](PREDICTIVE_BACK.md)

Do the page fades, rolling digits and transfer of pill ink match the phone? Record the scenarios in the final report before changing these timings.

## Read-only app scan

Each cell counts rule occurrences. The examples give up to three locations per rule and app. Counts describe the checked-out revisions.

| App | Branch and commit | MOT-1 | MOT-2 | MOT-3 | MOT-4 | MOT-5 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| alerts | `main@2799f13` | 19 | 7 | 0 | 7 | 9 |
| battery | `main@9c858b0` | 5 | 1 | 0 | 0 | 2 |
| files | `main@5923013` | 0 | 1 | 0 | 0 | 28 |
| tools | `restyle/tools@8853cf1` | 0 | 0 | 0 | 0 | 0 |

| App | Rule | Examples |
| --- | --- | --- |
| alerts | MOT-1 | `apps/alerts/src/main/java/AlertsApp.kt:170`, `apps/alerts/src/main/java/AlertsApp.kt:176`, `apps/alerts/src/main/java/AlertsApp.kt:177` |
| alerts | MOT-2 | `apps/alerts/src/main/java/AlertsApp.kt:127`, `apps/alerts/src/main/java/AlertsApp.kt:215`, `apps/alerts/src/main/java/MapScreen.kt:497` |
| alerts | MOT-4 | `apps/alerts/src/main/java/MainActivity.kt:54`, `apps/alerts/src/main/java/MainActivity.kt:68`, `apps/alerts/src/main/java/MainActivity.kt:70` |
| alerts | MOT-5 | `apps/alerts/src/main/java/MapScreen.kt:492`, `apps/alerts/src/main/java/PowerParts.kt:179`, `apps/alerts/src/main/java/ScheduleApp.kt:209` |
| battery | MOT-1 | `app/src/main/java/ua/olex/battery/ui/BatteryPages.kt:378`, `app/src/main/java/ua/olex/battery/ui/BatteryPages.kt:429`, `app/src/main/java/ua/olex/battery/ui/BatteryRoot.kt:165` |
| battery | MOT-2 | `app/src/main/java/ua/olex/battery/ui/BatteryRoot.kt:160` |
| battery | MOT-5 | `app/src/main/java/ua/olex/battery/ui/BatteryPages.kt:339`, `app/src/main/java/ua/olex/battery/ui/BatteryPages.kt:341` |
| files | MOT-2 | `app/src/main/java/ua/olex/files/FilesApp.kt:210` |
| files | MOT-5 | `app/src/main/java/ua/olex/files/ArchiveScreen.kt:96`, `app/src/main/java/ua/olex/files/ArchiveScreen.kt:112`, `app/src/main/java/ua/olex/files/ArchiveScreen.kt:113` |

Design Lab contains deliberately contrasting Material controls and motion specifications. Its ordinary action buttons now use FamilyButton. Local exceptions name the purpose of each comparison so the complete generated counter and lab can be checked in strict mode.

Part 2 finalized at 606bb89. [Check skill](https://github.com/DKurocl/pixel-apk/actions/runs/47666151449) and [Scaffold gallery](https://github.com/DKurocl/pixel-apk/actions/runs/47666151448) passed. The owner authorized running LabGalleryTest and uploading its PNGs in the existing scaffold workflow.

## Dark high-density film review (1.3b)

Measured on the local sample at density 3, with explicit dark content colour and fixed component regions. Whole pages contain three settings rows. The 14 film folders contain 11706376 bytes of PNGs. Raw findings stay visible in CI. Reviewed windows bind both time and magnitude. The previous light-theme R4 entries are retired.

| Film | Frames | Largest normalized step | Raw rules |
| --- | ---: | ---: | --- |
| choice-change | 30 | 0.520792 | clean |
| fab-collapse | 33 | 0.050251 | clean |
| fab-expand | 33 | 0.024723 | R6, R9 |
| number-tick | 30 | 0.161871 | R4, R9 |
| page-back | 35 | 0.048986 | clean |
| page-forward | 35 | 0.02121 | clean |
| predictive-back-cancel | 35 | 0.024491 | clean |
| predictive-back-commit | 35 | 0.037719 | clean |
| snackbar-in | 30 | 0.138197 | clean |
| snackbar-out | 30 | 0.188864 | clean |
| switch-toggle | 28 | 0.251888 | clean |
| symbol-gesture | 47 | 0.001589 | R0 |
| tab-bar | 33 | 0.012976 | R9 |
| tab-page | 7 | 0.730137 | clean |

R0 correctly rejects the original bar_chart gesture even in its own box. The bars change height by too little per sampled frame. Its film cannot certify the gesture. R4 on rolling digits is real loss of ink as the two places roll together. R9 on its late tail marks a renewed pixel step. FAB expansion pauses before the clipped label appears, then its pixel distance briefly reverses. The bar has an ink cut followed by a wait before the pills. Page transitions show old and new text together; opacity-based R4 finds no blank in either direction. No movement value or threshold changed.

| Control | Bad | Good |
| --- | --- | --- |
| R0 visibility | flat, R0 | declared static, clean |
| R4 opacity | through page, R4 | 0.038 card crossfade, clean |
| R9 stall | two frozen frames and restart, R9 | declared hold and slow tail, clean |
| R9 packet cadence | internal 64 ms gap reported as warning | no violation in the continuous movement |

## Frame property export (1.2b)

Each frames.json contains separate settled before and after snapshots plus aligned frame values, following AOSP Motion Test's time-indexed feature pattern (no dependency). Tab widths use the drawing formula; invisible pills retain a latent width and zero opacity. Page values come from Compose's active enter/exit alpha and IntOffset, with the foreground graphics layer recorded independently in dp. The under-page shade is separate. FAB width is measured layout width. The Material label's private alpha is inaccessible: labelOpacity is effective visible opacity projected from actual glyph pixels against the component's text and container colours; a completely clipped label is zero. No extra layer is drawn. The switch thumb centre is its actual layout coordinate. MorphSymbol phase, selected choice, rolling digit transform and message presence are exported where the kit owns them. A null composition local installs no observers in apps.

## Frame differences (1.4b)

Measured at 16 ms per film frame. Kit arms are recorded; Shell and MDC columns are source-derived reference models. The guide defines a fade threshold, not its exact trajectory. The constant-height swipe has zero Y translation. Shell commit excludes an additional velocity-dependent fling; cancel assumes release from rest. These are comparisons of contracts, not Settings measurements.

Clock and kit. Ink is time zero. First old fade: kit +48 ms, Clock +17 to +26. First new visible: kit +48 ms, Clock +26.
| From ink ms | Old opacity | New width dp | New opacity |
| --- | --- | --- | --- |
| -32 | 1 | 11.09 | 0 |
| -16 | 1 | 11.09 | 0 |
| 0 | 1 | 12.32 | 0 |
| 16 | 1 | 12.32 | 0 |
| 32 | 1 | 12.32 | 0 |
| 48 | 0.6 | 19.35 | 0.4 |
| 64 | 0.2 | 29.66 | 0.8 |
| 80 | 0 | 37.94 | 1 |
| 96 | 0 | 43.82 | 1 |
| 112 | 0 | 47.83 | 1 |
| 128 | 0 | 50.53 | 1 |
| 144 | 0 | 52.34 | 1 |
| 160 | 0 | 53.55 | 1 |
| 176 | 0 | 54.36 | 1 |
| 192 | 0 | 54.91 | 1 |
| 208 | 0 | 55.27 | 1 |
| 224 | 0 | 55.51 | 1 |
| 240 | 0 | 56 | 1 |
| 256 | 0 | 56 | 1 |
| 272 | 0 | 56 | 1 |
| 288 | 0 | 56 | 1 |
| 304 | 0 | 56 | 1 |
| 320 | 0 | 56 | 1 |
| 336 | 0 | 56 | 1 |
| 352 | 0 | 56 | 1 |
| 368 | 0 | 56 | 1 |
| 384 | 0 | 56 | 1 |
| 400 | 0 | 56 | 1 |
| 416 | 0 | 56 | 1 |
| 432 | 0 | 56 | 1 |
| 448 | 0 | 56 | 1 |
| 464 | 0 | 56 | 1 |
| 480 | 0 | 56 | 1 |
| Clock from ink | Clock age | Kit age | Kit dp | Clock dp | Delta dp | Within 16 ms and 1 dp |
| --- | --- | --- | --- | --- | --- | --- |
| 66 | 40 | 32 | 37.94 | 32 | 5.94 | False |
| 75 | 49 | 48 | 43.82 | 36 | 7.82 | False |
| 84 | 58 | 48 | 43.82 | 41 | 2.82 | False |
| 93 | 67 | 64 | 47.83 | 44 | 3.83 | False |
| 101 | 75 | 64 | 47.83 | 46 | 1.83 | False |
| 109 | 83 | 80 | 50.53 | 47 | 3.53 | False |
| 118 | 92 | 80 | 50.53 | 49 | 1.53 | False |
| 127 | 101 | 96 | 52.34 | 50 | 2.34 | False |
| 143 | 117 | 112 | 53.55 | 53 | 0.55 | True |
| 159 | 133 | 128 | 54.36 | 54 | 0.36 | True |
| 185 | 159 | 160 | 55.27 | 55.7 | -0.43 | True |
| 193 | 167 | 176 | 55.51 | 56 | -0.49 | True |
Aligned width samples inside the joint tolerance: 4/12.
predictive-back-commit: measured kit foreground compared with public models. X measured from the centred unscaled position (dp), Y=0 for horizontal input.
Guide fade: requires zero at/after 35% on exit; before that point the guide does not specify a per-frame alpha. MDC keeps the view opaque. Shell response below conditions on delivered progress or ideal zero-velocity release.
Phase, raw input, then (scale/X/alpha). Guide and MDC target: .90 and 10 dp; Shell target: .85 and 19 dp on this 360 dp scene. Radius is kit dp; the guide supplies no fixed radius.
| ms | Phase | Input | Kit | Corner | MDC | Guide exit alpha | Shell | Kit minus Shell |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | drag | 0 | 1.000/0.0/1.00 | 0 | 1.000/0.0/1.00 | unspecified | 1.000/0.0/1.00 | 0.000/-0.0/0.00 |
| 16 | drag | 0 | 1.000/0.0/1.00 | 0 | 1.000/0.0/1.00 | unspecified | 1.000/0.0/1.00 | 0.000/-0.0/0.00 |
| 32 | drag | 0.053 | 0.995/0.0/1.00 | 1.5 | 0.983/1.7/1.00 | unspecified | 0.974/3.3/1.00 | 0.021/-3.3/0.00 |
| 48 | drag | 0.105 | 0.989/0.0/1.00 | 2.9 | 0.961/3.9/1.00 | unspecified | 0.942/7.4/1.00 | 0.048/-7.4/0.00 |
| 64 | drag | 0.158 | 0.984/0.0/1.00 | 4.4 | 0.947/5.3/1.00 | unspecified | 0.921/10.0/1.00 | 0.063/-10.0/0.00 |
| 80 | drag | 0.211 | 0.979/0.0/1.00 | 5.9 | 0.937/6.3/1.00 | unspecified | 0.906/11.9/1.00 | 0.073/-11.9/0.00 |
| 96 | drag | 0.263 | 0.974/0.0/1.00 | 7.4 | 0.930/7.0/1.00 | unspecified | 0.895/13.3/1.00 | 0.079/-13.3/0.00 |
| 112 | drag | 0.316 | 0.968/0.0/1.00 | 8.8 | 0.924/7.6/1.00 | unspecified | 0.886/14.4/1.00 | 0.082/-14.4/0.00 |
| 128 | drag | 0.368 | 0.963/0.0/1.00 | 10.3 | 0.919/8.1/1.00 | 0 | 0.879/15.4/1.00 | 0.084/-15.4/0.00 |
| 144 | drag | 0.421 | 0.958/0.0/1.00 | 11.8 | 0.915/8.5/1.00 | 0 | 0.873/16.1/1.00 | 0.085/-16.1/0.00 |
| 160 | drag | 0.474 | 0.953/0.2/1.00 | 13.3 | 0.912/8.8/1.00 | 0 | 0.868/16.7/1.00 | 0.085/-16.5/0.00 |
| 176 | drag | 0.526 | 0.947/0.8/1.00 | 14.7 | 0.909/9.1/1.00 | 0 | 0.864/17.2/1.00 | 0.084/-16.5/0.00 |
| 192 | drag | 0.579 | 0.942/1.4/1.00 | 16.2 | 0.907/9.3/1.00 | 0 | 0.860/17.7/1.00 | 0.082/-16.3/0.00 |
| 208 | drag | 0.632 | 0.937/2.1/1.00 | 17.7 | 0.905/9.5/1.00 | 0 | 0.858/18.0/1.00 | 0.079/-15.9/0.00 |
| 224 | drag | 0.684 | 0.932/3.0/1.00 | 19.2 | 0.904/9.6/1.00 | 0 | 0.855/18.3/1.00 | 0.076/-15.4/0.00 |
| 240 | drag | 0.737 | 0.926/3.9/1.00 | 20.6 | 0.902/9.8/1.00 | 0 | 0.854/18.5/1.00 | 0.073/-14.7/0.00 |
| 256 | drag | 0.789 | 0.921/4.9/1.00 | 22.1 | 0.902/9.8/1.00 | 0 | 0.852/18.7/1.00 | 0.069/-13.8/0.00 |
| 272 | drag | 0.842 | 0.916/6.0/1.00 | 23.6 | 0.901/9.9/1.00 | 0 | 0.851/18.8/1.00 | 0.065/-12.8/0.00 |
| 288 | drag | 0.895 | 0.911/7.3/1.00 | 25.1 | 0.900/10.0/1.00 | 0 | 0.851/18.9/1.00 | 0.060/-11.7/0.00 |
| 304 | drag | 0.947 | 0.905/8.6/1.00 | 26.5 | 0.900/10.0/1.00 | 0 | 0.850/19.0/1.00 | 0.055/-10.4/0.00 |
| 320 | hold | 1 | 0.900/10.0/1.00 | 28 | 0.900/10.0/1.00 | 0 | 0.850/19.0/1.00 | 0.050/-9.0/0.00 |
| 336 | hold | 1 | 0.900/10.0/1.00 | 28 | 0.900/10.0/1.00 | 0 | 0.850/19.0/1.00 | 0.050/-9.0/0.00 |
| 352 | hold | 1 | 0.900/10.0/1.00 | 28 | 0.900/10.0/1.00 | 0 | 0.850/19.0/1.00 | 0.050/-9.0/0.00 |
| 368 | hold | 1 | 0.900/10.0/1.00 | 28 | 0.900/10.0/1.00 | 0 | 0.850/19.0/1.00 | 0.050/-9.0/0.00 |
| 384 | hold | 1 | 0.900/10.0/1.00 | 28 | 0.900/10.0/1.00 | 0 | 0.850/19.0/1.00 | 0.050/-9.0/0.00 |
| 400 | commit | 1 | 0.900/10.0/1.00 | 28 | release | release | 0.852/20.3/0.82 | 0.048/-10.3/0.18 |
| 416 | commit | 1 | 0.899/10.1/0.99 | 28 | release | release | 0.857/24.3/0.64 | 0.043/-14.2/0.35 |
| 432 | commit | 1 | 0.898/10.4/0.97 | 28 | release | release | 0.866/32.4/0.47 | 0.031/-22.0/0.50 |
| 448 | commit | 1 | 0.894/11.0/0.92 | 28 | release | release | 0.885/47.5/0.29 | 0.010/-36.5/0.63 |
| 464 | commit | 1 | 0.890/11.9/0.85 | 28 | release | release | 0.925/80.8/0.11 | -0.036/-68.9/0.74 |
| 480 | commit | 1 | 0.883/13.1/0.75 | 28 | release | release | 0.953/103.3/0.00 | -0.070/-90.2/0.75 |
| 496 | commit | 1 | 0.873/14.9/0.61 | 28 | release | release | 0.966/113.8/0.00 | -0.093/-98.9/0.61 |
| 512 | commit | 1 | 0.858/17.5/0.40 | 28 | release | release | 0.973/120.2/0.00 | -0.115/-102.7/0.40 |
| 528 | commit | 1 | 0.834/21.8/0.06 | 28 | release | release | 0.979/124.7/0.00 | -0.145/-102.9/0.06 |
| 544 | commit | 1 | 0.830/22.6/0.00 | 28 | release | release | 0.983/128.1/0.00 | -0.153/-105.5/0.00 |
| 560 | commit | 1 | removed | - | release | release | 0.986/130.7/0.00 | removed |
| 576 | commit | 1 | removed | - | release | release | 0.989/132.8/0.00 | removed |
| 592 | commit | 1 | removed | - | release | release | 0.991/134.4/0.00 | removed |
| 608 | commit | 1 | removed | - | release | release | 0.992/135.8/0.00 | removed |
| 624 | commit | 1 | removed | - | release | release | 0.994/137.0/0.00 | removed |
| 640 | commit | 1 | removed | - | release | release | 0.995/138.0/0.00 | removed |
| 656 | commit | 1 | removed | - | release | release | 0.996/138.8/0.00 | removed |
| 672 | commit | 1 | removed | - | release | release | 0.997/139.5/0.00 | removed |
| 688 | commit | 1 | removed | - | release | release | 0.998/140.0/0.00 | removed |
| 704 | commit | 1 | removed | - | release | release | 0.998/140.5/0.00 | removed |
| 720 | commit | 1 | removed | - | release | release | 0.999/140.9/0.00 | removed |
| 736 | commit | 1 | removed | - | release | release | 0.999/141.2/0.00 | removed |
| 752 | commit | 1 | removed | - | release | release | 0.999/141.5/0.00 | removed |
| 768 | commit | 1 | removed | - | release | release | 1.000/141.7/0.00 | removed |
| 784 | commit | 1 | removed | - | release | release | 1.000/141.8/0.00 | removed |
| 800 | commit | 1 | removed | - | release | release | 1.000/141.9/0.00 | removed |
| 816 | commit | 1 | removed | - | release | release | 1.000/142.0/0.00 | removed |
| 832 | commit | 1 | removed | - | release | release | 1.000/142.0/0.00 | removed |
| 848 | commit | 1 | removed | - | release | release | 1.000/142.0/0.00 | removed |
| 864 | commit | 1 | removed | - | release | release | 1.000/142.0/0.00 | removed |
| 880 | commit | 1 | removed | - | release | release | 1.000/142.0/0.00 | removed |
| 896 | commit | 1 | removed | - | release | release | 1.000/142.0/0.00 | removed |
predictive-back-cancel: measured kit foreground compared with public models. X measured from the centred unscaled position (dp), Y=0 for horizontal input.
Guide fade: requires zero at/after 35% on exit; before that point the guide does not specify a per-frame alpha. MDC keeps the view opaque. Shell response below conditions on delivered progress or ideal zero-velocity release.
Phase, raw input, then (scale/X/alpha). Guide and MDC target: .90 and 10 dp; Shell target: .85 and 19 dp on this 360 dp scene. Radius is kit dp; the guide supplies no fixed radius.
| ms | Phase | Input | Kit | Corner | MDC | Guide exit alpha | Shell | Kit minus Shell |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | drag | 0 | 1.000/0.0/1.00 | 0 | 1.000/0.0/1.00 | unspecified | 1.000/0.0/1.00 | 0.000/-0.0/0.00 |
| 16 | drag | 0 | 1.000/0.0/1.00 | 0 | 1.000/0.0/1.00 | unspecified | 1.000/0.0/1.00 | 0.000/-0.0/0.00 |
| 32 | drag | 0.053 | 0.995/0.0/1.00 | 1.5 | 0.983/1.7/1.00 | unspecified | 0.974/3.3/1.00 | 0.021/-3.3/0.00 |
| 48 | drag | 0.105 | 0.989/0.0/1.00 | 2.9 | 0.961/3.9/1.00 | unspecified | 0.942/7.4/1.00 | 0.048/-7.4/0.00 |
| 64 | drag | 0.158 | 0.984/0.0/1.00 | 4.4 | 0.947/5.3/1.00 | unspecified | 0.921/10.0/1.00 | 0.063/-10.0/0.00 |
| 80 | drag | 0.211 | 0.979/0.0/1.00 | 5.9 | 0.937/6.3/1.00 | unspecified | 0.906/11.9/1.00 | 0.073/-11.9/0.00 |
| 96 | drag | 0.263 | 0.974/0.0/1.00 | 7.4 | 0.930/7.0/1.00 | unspecified | 0.895/13.3/1.00 | 0.079/-13.3/0.00 |
| 112 | drag | 0.316 | 0.968/0.0/1.00 | 8.8 | 0.924/7.6/1.00 | unspecified | 0.886/14.4/1.00 | 0.082/-14.4/0.00 |
| 128 | drag | 0.368 | 0.963/0.0/1.00 | 10.3 | 0.919/8.1/1.00 | 0 | 0.879/15.4/1.00 | 0.084/-15.4/0.00 |
| 144 | drag | 0.421 | 0.958/0.0/1.00 | 11.8 | 0.915/8.5/1.00 | 0 | 0.873/16.1/1.00 | 0.085/-16.1/0.00 |
| 160 | drag | 0.474 | 0.953/0.2/1.00 | 13.3 | 0.912/8.8/1.00 | 0 | 0.868/16.7/1.00 | 0.085/-16.5/0.00 |
| 176 | drag | 0.526 | 0.947/0.8/1.00 | 14.7 | 0.909/9.1/1.00 | 0 | 0.864/17.2/1.00 | 0.084/-16.5/0.00 |
| 192 | drag | 0.579 | 0.942/1.4/1.00 | 16.2 | 0.907/9.3/1.00 | 0 | 0.860/17.7/1.00 | 0.082/-16.3/0.00 |
| 208 | drag | 0.632 | 0.937/2.1/1.00 | 17.7 | 0.905/9.5/1.00 | 0 | 0.858/18.0/1.00 | 0.079/-15.9/0.00 |
| 224 | drag | 0.684 | 0.932/3.0/1.00 | 19.2 | 0.904/9.6/1.00 | 0 | 0.855/18.3/1.00 | 0.076/-15.4/0.00 |
| 240 | drag | 0.737 | 0.926/3.9/1.00 | 20.6 | 0.902/9.8/1.00 | 0 | 0.854/18.5/1.00 | 0.073/-14.7/0.00 |
| 256 | drag | 0.789 | 0.921/4.9/1.00 | 22.1 | 0.902/9.8/1.00 | 0 | 0.852/18.7/1.00 | 0.069/-13.8/0.00 |
| 272 | drag | 0.842 | 0.916/6.0/1.00 | 23.6 | 0.901/9.9/1.00 | 0 | 0.851/18.8/1.00 | 0.065/-12.8/0.00 |
| 288 | drag | 0.895 | 0.911/7.3/1.00 | 25.1 | 0.900/10.0/1.00 | 0 | 0.851/18.9/1.00 | 0.060/-11.7/0.00 |
| 304 | drag | 0.947 | 0.905/8.6/1.00 | 26.5 | 0.900/10.0/1.00 | 0 | 0.850/19.0/1.00 | 0.055/-10.4/0.00 |
| 320 | hold | 1 | 0.900/10.0/1.00 | 28 | 0.900/10.0/1.00 | 0 | 0.850/19.0/1.00 | 0.050/-9.0/0.00 |
| 336 | hold | 1 | 0.900/10.0/1.00 | 28 | 0.900/10.0/1.00 | 0 | 0.850/19.0/1.00 | 0.050/-9.0/0.00 |
| 352 | hold | 1 | 0.900/10.0/1.00 | 28 | 0.900/10.0/1.00 | 0 | 0.850/19.0/1.00 | 0.050/-9.0/0.00 |
| 368 | hold | 1 | 0.900/10.0/1.00 | 28 | 0.900/10.0/1.00 | 0 | 0.850/19.0/1.00 | 0.050/-9.0/0.00 |
| 384 | hold | 1 | 0.900/10.0/1.00 | 28 | 0.900/10.0/1.00 | 0 | 0.850/19.0/1.00 | 0.050/-9.0/0.00 |
| 400 | cancel | 1 | 0.900/10.0/1.00 | 28 | release | release | 0.851/18.9/1.00 | 0.049/-8.9/0.00 |
| 416 | cancel | 1 | 0.905/8.6/1.00 | 26.5 | release | release | 0.857/18.1/1.00 | 0.048/-9.6/0.00 |
| 432 | cancel | 1 | 0.917/5.7/1.00 | 23.1 | release | release | 0.870/16.4/1.00 | 0.047/-10.7/0.00 |
| 448 | cancel | 1 | 0.932/2.9/1.00 | 19.0 | release | release | 0.890/14.0/1.00 | 0.042/-11.1/0.00 |
| 464 | cancel | 1 | 0.947/0.8/1.00 | 14.8 | release | release | 0.913/11.1/1.00 | 0.034/-10.2/0.00 |
| 480 | cancel | 1 | 0.961/0.0/1.00 | 11.0 | release | release | 0.937/7.9/1.00 | 0.023/-7.9/0.00 |
| 496 | cancel | 1 | 0.972/0.0/1.00 | 7.8 | release | release | 0.962/4.8/1.00 | 0.010/-4.8/0.00 |
| 512 | cancel | 1 | 0.981/0.0/1.00 | 5.3 | release | release | 0.982/2.3/1.00 | -0.001/-2.3/0.00 |
| 528 | cancel | 1 | 0.988/0.0/1.00 | 3.3 | release | release | 0.992/1.0/1.00 | -0.004/-1.0/0.00 |
| 544 | cancel | 1 | 0.993/0.0/1.00 | 1.9 | release | release | 0.997/0.4/1.00 | -0.003/-0.4/0.00 |
| 560 | cancel | 1 | 0.997/0.0/1.00 | 0.9 | release | release | 0.998/0.2/1.00 | -0.002/-0.2/0.00 |
| 576 | cancel | 1 | 0.999/0.0/1.00 | 0.3 | release | release | 0.999/0.1/1.00 | -0.000/-0.1/0.00 |
| 592 | cancel | 1 | 1.000/0.0/1.00 | 0 | release | release | 1.000/0.1/1.00 | 0.000/-0.1/0.00 |
| 608 | cancel | 1 | 1.000/0.0/1.00 | 0 | release | release | 1.000/0.0/1.00 | 0.000/-0.0/0.00 |
| 624 | cancel | 1 | 1.000/0.0/1.00 | 0 | release | release | 1.000/0.0/1.00 | 0.000/-0.0/0.00 |
| 640 | cancel | 1 | 1.000/0.0/1.00 | 0 | release | release | 1.000/0.0/1.00 | 0.000/-0.0/0.00 |
| 656 | cancel | 1 | 1.000/0.0/1.00 | 0 | release | release | 1.000/0.0/1.00 | 0.000/-0.0/0.00 |
| 672 | cancel | 1 | 1.000/0.0/1.00 | 0 | release | release | 1.000/0.0/1.00 | 0.000/-0.0/0.00 |
| 688 | cancel | 1 | 1.000/0.0/1.00 | 0 | release | release | 1.000/0.0/1.00 | 0.000/-0.0/0.00 |
| 704 | cancel | 1 | 1.000/0.0/1.00 | 0 | release | release | 1.000/0.0/1.00 | 0.000/-0.0/0.00 |
| 720 | cancel | 1 | 1.000/0.0/1.00 | 0 | release | release | 1.000/0.0/1.00 | 0.000/-0.0/0.00 |
| 736 | cancel | 1 | 1.000/0.0/1.00 | 0 | release | release | 1.000/0.0/1.00 | 0.000/-0.0/0.00 |
| 752 | cancel | 1 | 1.000/0.0/1.00 | 0 | release | release | 1.000/0.0/1.00 | 0.000/-0.0/0.00 |
| 768 | cancel | 1 | 1.000/0.0/1.00 | 0 | release | release | 1.000/0.0/1.00 | 0.000/-0.0/0.00 |
| 784 | cancel | 1 | 1.000/0.0/1.00 | 0 | release | release | 1.000/0.0/1.00 | 0.000/-0.0/0.00 |
| 800 | cancel | 1 | 1.000/0.0/1.00 | 0 | release | release | 1.000/0.0/1.00 | 0.000/-0.0/0.00 |
| 816 | cancel | 1 | 1.000/0.0/1.00 | 0 | release | release | 1.000/0.0/1.00 | 0.000/-0.0/0.00 |
| 832 | cancel | 1 | 1.000/0.0/1.00 | 0 | release | release | 1.000/0.0/1.00 | 0.000/-0.0/0.00 |
| 848 | cancel | 1 | 1.000/0.0/1.00 | 0 | release | release | 1.000/0.0/1.00 | 0.000/-0.0/0.00 |
| 864 | cancel | 1 | 1.000/0.0/1.00 | 0 | release | release | 1.000/0.0/1.00 | 0.000/-0.0/0.00 |
| 880 | cancel | 1 | 1.000/0.0/1.00 | 0 | release | release | 1.000/0.0/1.00 | 0.000/-0.0/0.00 |
| 896 | cancel | 1 | 1.000/0.0/1.00 | 0 | release | release | 1.000/0.0/1.00 | 0.000/-0.0/0.00 |

## Public sources and controls (2.1b)

The 21 map cells distinguish public contracts from Google-app observations. motion-sources.md records each retrieved version and lines. The only revised spring attribution is cardDown, which exactly matches Standard FastSpatial. cardUp, pillSpring, backCancel and symbolRelease retain their earlier evidence labels and numbers. The good local source and non-existent entry are isolated checker controls. Rejected leads: proprietary Clock icon vectors, an app-wide skeleton dwell, a matching Settings navigation implementation, and a pixel-specific saver frame-rate promise could not be re-verified. The mistaken Shell dimens.xml and widget/SpringForce.java paths returned 404; the tagged dimen.xml and internal dynamicanimation SpringForce.java resolved. A source that shows a window default cannot upgrade a Google-app observation to measured.

## Design Lab PNG review

Inspected all 50 local Lab PNGs. First pass: in loading-*-failed-result the named result still showed a skeleton; loading-*-refresh-running still showed the previous example; loading-*-late-unavailable showed Known. Large clock jumps left layout one composition behind (L1, L4, L6). Every stage now advances exact frames and waits for layout; screenshots assert the visible state. In the standard-size empty result the text clipped, and Retry needed more height (L5). The slot now accounts for the empty-state illustration, action and font scale. The skeleton uses the same typography geometry as final rows (L2). Reviewed all 39 replacement loading PNGs alongside the 11 existing Lab screens. Open visual defects in these loading examples: none. The owner approved extending scaffold.yml to run LabGalleryTest and publish the PNGs.

## Loading films

All 17 films ran in the generated sample. Skeleton to content has a single filled-in-place cut and stable bounds. Refresh retains Cached until Updated arrives, and the spinner can still finish its minimum dwell. Both scans returned no violations. Busy button R9 at 432 ms flags 13 low-change frames preceding a large enabled-colour change. Each cropped PNG shows the arc moving in the icon slot through that interval. The button and label hold their bounds. The raw result stays visible, with only this interval reviewed. No new threshold and no animation retuning. CI verifies the full inventory of 17 so a missing film cannot silently pass.

## Documentation review and CI evidence

The guide now distinguishes the Clock recording, eye estimates of Settings and the 16 ms test harness. The brief summary routes page changes to PageHost. The kit README, skill Checks and scanner reference cover R0, opacity ink, R9, loading, reference comparisons and the exact film inventory. Calibration passed in runs 47675613990 and 47675614021; regional controls in 47676215954 and 47676215953; value export in 47676619535 and 47676619560; reference comparisons in 47676839585 and 47676839496; public-source checker controls in 47677082412 and 47677082446.

## Final map and sample

The current sample was synchronized from this skill. check_family reported Already up to date. check_motion.py --strict on counter and the Design Lab exited 0. check_motion_map.py validated 21 rows.

| id | situation | label | check |
| --- | --- | --- | --- |
| MM-01 | Tab page | needs-measurement | `TransitionFilmTest.tabPage` |
| MM-06 | Predictive Back | needs-measurement | phone |
| MM-12 | Extended FAB | needs-measurement | `TransitionFilmTest.fabCollapse`, `TransitionFilmTest.fabExpand` |
| MM-13 | Switch thumb | needs-measurement | phone |
| MM-14 | Slider and seek bar | needs-measurement | phone |
| MM-15 | Loading, empty and late data | needs-measurement | `LoadHostTest`, `LabGalleryTest.loadingLarge` |
| MM-16 | Start and splash | needs-measurement | phone |
| MM-17 | Scroll edge and bars | needs-measurement | phone |
| MM-18 | Pull to refresh | needs-measurement | phone |
| MM-19 | Frame cadence and jank | needs-measurement | phone |
| MM-20 | Haptics per action | needs-measurement | phone |
| MM-21 | Reduced motion and Battery Saver | needs-measurement | phone |

## Artifact inspection

CI 47677625685 and 47677625647 on 664466a. Scaffold 484 s; family 38.926s; added suites 35.465 s. Final head is checked again after the phone list. Downloaded archive 19336144 bytes. Opened every Lab and counter screen and every film sequence, including resting frames. Compared the reviewed local and CI PNGs by content and visual inspection. Raw scan: 586 frames, 8 findings. The named bounded findings match the review above.

## Final handoff

The report includes the 12 R1 comparisons, the page double exposure, switch colour and faint icon question. Durations for the clips are recording choices. The spring and easing predictions were recomputed from the re-verified source values. A device timing run is listed as later work requiring an authorized phone build. The closing push also changes the portable recording guide so both workflows run on this exact revision. The final run IDs are included in the delivered report and chat after completion.

## Small-gesture follow-up from the downloaded CI frames

Measured on the original symbol-gesture PNGs of run 47677625647, density 3. Using the midpoint between background and full glyph contrast, split the first frame into three occupied column bands (24..47, 60..83, 96..119 px). The top row at rest is 54, 24, 78 px respectively. Its smallest y is 50, 19, 76 px. The tops move up 4, 5 and 2 px. R0 still flags the whole-icon mean. This proves that the sampled silhouette moves and illustrates why the full-region scan cannot certify the gesture's shape.

## Bar alignment follow-up (5.1)

Measured kit widths from the 16 ms film. Clock widths are the existing section 8 readings. Both tables use linear interpolation at equal age and compare full precision against 1 dp. Kit motion origin is the selected-width plateau before spring growth. Clock +30 ms is the fitted spring origin in Nav.kt; its first faint ink at +26 ms is a separate observation.

First visible alignment: kit +48 ms, Clock +26 ms from ink.

| Clock from ink ms | Age ms | Kit from ink ms | Interpolated kit dp | Clock dp | Kit minus Clock dp | Within 1 dp |
| --- | --- | --- | --- | --- | --- | --- |
| 66 | 40 | 88 | 40.878 | 32 | +8.878 | False |
| 75 | 49 | 97 | 44.066 | 36 | +8.066 | False |
| 84 | 58 | 106 | 46.323 | 41 | +5.323 | False |
| 93 | 67 | 115 | 48.334 | 44 | +4.334 | False |
| 101 | 75 | 123 | 49.685 | 46 | +3.685 | False |
| 109 | 83 | 131 | 50.869 | 47 | +3.869 | False |
| 118 | 92 | 140 | 51.889 | 49 | +2.889 | False |
| 127 | 101 | 149 | 52.720 | 50 | +2.720 | False |
| 143 | 117 | 165 | 53.807 | 53 | +0.807 | True |
| 159 | 133 | 181 | 54.534 | 54 | +0.534 | True |
| 185 | 159 | 207 | 55.247 | 55.7 | -0.453 | True |
| 193 | 167 | 215 | 55.375 | 56 | -0.625 | True |
First visible alignment: 4/12 within 1 dp at matched age.

Motion start alignment: kit +32 ms, Clock +30 ms from ink.

| Clock from ink ms | Age ms | Kit from ink ms | Interpolated kit dp | Clock dp | Kit minus Clock dp | Within 1 dp |
| --- | --- | --- | --- | --- | --- | --- |
| 66 | 36 | 68 | 31.732 | 32 | -0.268 | True |
| 75 | 45 | 77 | 36.388 | 36 | +0.388 | True |
| 84 | 54 | 86 | 40.143 | 41 | -0.857 | True |
| 93 | 63 | 95 | 43.448 | 44 | -0.552 | True |
| 101 | 71 | 103 | 45.570 | 46 | -0.430 | True |
| 109 | 79 | 111 | 47.576 | 47 | +0.576 | True |
| 118 | 88 | 120 | 49.178 | 49 | +0.178 | True |
| 127 | 97 | 129 | 50.643 | 50 | +0.643 | True |
| 143 | 113 | 145 | 52.417 | 53 | -0.583 | True |
| 159 | 129 | 161 | 53.605 | 54 | -0.395 | True |
| 185 | 155 | 187 | 54.738 | 55.7 | -0.962 | True |
| 193 | 163 | 195 | 54.975 | 56 | -1.025 | False |
Motion start alignment: 11/12 within 1 dp at matched age.

## Predictive Back follow-up (5.2)

Application delivery on the Android 17 tag passes through BackProgressAnimator. The Shell cubic is a second operation on window geometry. Activity 1.13.0 with NavigationEvent 1.0.0 forwards delivered progress to Compose. The preview changes only a generated copy of PageHost. Scale/X/alpha are measured in kit and preview, computed in MDC and Shell.

| Film moment | Kit | Preview | MDC | Shell |
| --- | --- | --- | --- | --- |
| Callback 0.211 | 0.979/0.0/1.00 | 0.937/6.3/1.00 | 0.937/6.3/1.00 | 0.906/11.9/1.00 |
| Held | 0.900/10.0/1.00 | 0.900/10.0/1.00 | 0.900/10.0/1.00 | 0.850/19.0/1.00 |
| Commit +80 ms | 0.890/11.9/0.85 | 0.923/36.5/0.29 | Host duration | 0.925/80.8/0.11 |
| Commit +112 ms | 0.873/14.9/0.61 | 0.963/82.2/0.00 | Host duration | 0.966/113.8/0.00 |

The pilot branch also reapplies the prototype only in the disposable CI sample after uploading the shipping-kit gallery. The separate artifact preserves candidate frames and the CI comparison. The two Robolectric films ran on Windows and in [CI](https://github.com/DKurocl/pixel-apk/actions/runs/47682959419). Downloaded CI values reproduced the complete published tables. PNG scan: commit R9 at 416 ms, cancel clean. The declared hold begins at 320 ms; the first sub-threshold change in that quiet run is at 288 ms. Source/transport timing and the rendered first-frame delay are documented separately. [Full tables](BACK_PREVIEW_FRAMES.md) · [Proposal and reproduction](PREDICTIVE_BACK.md)

## Phone measurements and recording decision (6.2 and 6.3)

Measured on private VFR Pixel captures, using frame PTS and confidence-based registration. No media, thumbnails or pixel arrays are included. All five requested scenarios were found; the two source-based spring constants cannot be distinguished by finger-up time alone on these clips. The narrow-mask fit for the Clock pill differs from the earlier manual reading in the tail. The screen recording preserves the movement of the editor as a separate layer.

The experimental PageHost passes its four local render tests. Matched-time comparisons with 1 dp for both the width and centre within one calibrated frame: B1 closing 15/19, entering 34/39; B2 closing 13/25, entering 23/40. Width residuals remain, especially in the B2 fling. [Frame-by-frame reference and residuals](PHONE_BACK_FRAMES.md). Measuring the final underlay handoff uncovered a one-frame reset; retaining the final commit values until route arrival removed it. The shipping kit has no PageHost changes in this phase.

The pilot's complete current logs and artifacts are available on [Scaffold gallery for this branch](https://github.com/DKurocl/pixel-apk/actions/workflows/scaffold.yml?query=branch%3Arestyle%2Fkit-motion) and [Check skill for this branch](https://github.com/DKurocl/pixel-apk/actions/workflows/check.yml?query=branch%3Arestyle%2Fkit-motion).

## Stationary-state gallery control (7.1)

The first Linux gallery comparison caught the native touch ripple in History after an injected tap. In light mode 1,064 pixels differed within the pill. The gallery now invokes the tab's accessibility click action for settled-state comparisons and keeps the zero-pixel threshold. Geometry, the visible ripple in the app and the dedicated motion films use their original rendering paths. [First CI capture and failed control](https://github.com/DKurocl/pixel-apk/actions/runs/47692854865)

## Predictive Back release and strict phone film check (8.1)

B1 regressed after the denser input replay raised the launch speed from 120 to 127.17 while keeping a release scale already in flight. Correcting the independently measured radius also exposed the timing error in the entering page. The candidate now records the preceding frame during the gesture, primes the spring there and starts travel one device pulse later. The same pre-fling reconstruction and Compose velocity tracker drive both swipes. B1 matches 19/19 closing and 39/39 entering, B2 matches 25/25 and 40/40. CI requires the original 123 phone points within 1 dp at a common width/centre time within one calibrated 16 ms film frame. The job prints per-row residuals and retains the film on failure. [B1 regression and model](PREDICTIVE_BACK.md) · [Film table](PHONE_BACK_FRAMES.md)

## Ship the validated PageHost and a searchable directory (9.1)

The normal generator now builds the measured Pixel Settings Back in :family. All 123 B1/B2 samples are required by CI on that module. The directory starter exercises browse, search, editable dialog, Save, Undo, returning to filtered scroll, recreation and deleted selections. Contacts reference 122444 contributes three independent PTS and ten resting search features at 3 px/dp, with the maximum measured difference 0.333 dp. No phone images are committed. A fresh agent generated My Gear, compiled its own app and identified a missed gallery path. GalleryTest now uses the normal ui-previews directory. The wide Robolectric editable-dialog issue is covered on a 320 dp viewport; the geometric reference remains 448 dp. The gallery uses a simulated keyboard client and render palette. Physical IME and haptic comparisons were not run. [Phone replay](PHONE_BACK_FRAMES.md) · [Device evidence](../../../.agents/skills/pixel-apk/references/contacts-search.json)

The independent My Gear trial completed a local release build, nine tests and lint. Its app-specific addition persisted the previous name by device ID across launches. The trial identified a second testing gap: changing only Compose LocalDensity did not enlarge a separate dialog window. The generated directory now sets the Android font configuration and checks the measured dialog heading at 200 percent. The trial used zero remote CI runs; a per-agent token count was unavailable.
