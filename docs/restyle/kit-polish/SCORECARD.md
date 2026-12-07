# Pixel parity scorecard

Baseline: kit-motion f000b23. Results: kit-polish. These are evidence credits. An unobserved item earns zero. The owner's initial 6.5/10 describes perceived similarity and uses a different scale. Reference frames are video-derived; they contain compression artifacts. A whole row requires every applicable threshold, including source quality. The table credits 0.5 for a majority of the named subchecks when evidence exists. The final rule also requires an independent phone trial.

| Row | Baseline | Current | Evidence and remaining difference |
| --- | ---: | ---: | --- |
| 1. Spacing | 0.5 | 0.5 | Measured gutter 16 dp, row height 72 dp, row gap 2 dp. Switch specimen height differs by 0.33 dp, new fixed action is 80 dp square. The 48 dp Contacts search entry differs from the 70 dp Settings search surface. Display title ink to first group measures 70.000 dp on Pixel and 70.333 dp in the kit. Other full-screen compositions remain open. See the 13 CI reference plates. |
| 2. Shapes | 0 | 0.5 | Settings groups at baseline were 8 dp too round. The three measured outer corners, timer card, separate icon FAB, pill and time-picker outline now agree within 1 dp. Measured independent alarm card radius is about 24 dp; the general card follows the 28 dp timer. The editor's art and every contour are not certified. |
| 3. Type | 0 | 0.5 | Checked five public labels. The row title and summary baselines now match their fitted reference; the bar differs by 0.33 dp. Row-title ink matches in width and height. Display title and section baselines register 75.000 and 16.333 dp above the first group in the kit and in the fitted phone text. Page-title ink is 5.333 dp narrower. Ink-mask overlap for the section is only 0.55. Font weight and tracking fitted from video are estimates. |
| 4. Colour | 0 | 0.5 | On the owner’s current dark palette, 17/17 independently sampled Settings, Clock and Calculator roles are within two RGB levels per channel. Sixteen are exact. The inactive alarm card differs by one. The temporary snackbar, editor and remaining interaction states have incomplete original-RGB coverage. Light palette tests sample six surface roles on a synthetic palette. Original light phone colours are unavailable. See pixel-surfaces.md. |
| 5. Clock bar width | 0.5 | 1 | Family film: 11/12 to 12/12 at the motion-start origin; actual +32 ms vs fitted phone +30 ms. First-visible origin: 6/12. The measured family onset is +32 ms from ink versus Clock +26 ms, a computed error of +6 ms (one phone frame is 8.33 ms). See [both origin tables](BAR_DELAY.md). Historical Tea Shelf pixels: 4/12 relative to changed label even allowing one global phase adjustment. These three origins measure different intervals. |
| 6. Bar icons | 0 | 0.5 | Both hourglass visits and the stopwatch sweep now match both optical endpoints within one physical frame. Stopwatch whole-curve RMS fell from 0.0750 to 0.0182. Globe starts +0.61 and +1.28 ms from the two recorded onsets. Settled ink is 2030 px versus 2035 px on the phone. One finish is 17.89 ms late. The globe and stopwatch pass the 0.03 RMS regression limit. Bedtime has no reliable three-threshold trace. Each measured family and generated counter film changes ink and fill together. The capsule first appears 32 ms later. The 16 ms renderer cannot resolve physical sub-frame timing. Cumulative glyph motion cannot determine signed overshoot. See icon-comparison.json and per-PTS CSV. |
| 7. Pages and Back | 0.5 | 0.5 | Two rapid gesture commits have 123/123 samples within 1 dp using a jointly fitted per-sample time within +/-16 ms. At fixed timestamps, 64/123 pass at zero shift and 72/123 at +16 ms. Left/right holds: 211 physical frames, every measured X centre and scaled width within 1 dp. Three cancellation times within 5 ms. Ordinary page-open at half-alpha alignment: opacity 6/6, X 6/6 on both layers, maximum computed X error 0.954 dp. Regular reverse uses Android XML. Separate matched physical reverse trajectory is missing. |
| 8. Other controls | 0 | 0 | Switch travel 20 dp, 212/212 centres across six fitted traversals within 1 dp, maximum computed error 0.592 dp. All colour roles use the same fraction. Clock launch title offset 39/39, contrast 36/39. Menu, editor, snackbar and ripple have misses. The separate Compose dialog window renders, but system compositor alpha and physical finger-up are unavailable. |
| 9. Clean and coupled | 0 | 0 | Strict reports record repeated frames and visible glyph overlap. The corrected gate compares the new pill to the Clock +26 ms reference. On all five family films and both counter themes, its measured delay is +32 ms from ink, within one phone frame. The historical Tea Shelf delay was also 32 ms. Every remaining duplicate and text intersection has a timestamp and reason in reviewed-frames.json. Native animation constructor/timing checks pass. The raw detector reports violations; reviewed legacy observations remain explicit. |
| 10. Blind pairing | 0 | 0 | Round 1: 7/10 correct. Corrected repeat: 7/10. Both exceed the pass threshold of six. The owner primarily identified colours in round two and noted the popup spring and different globe. Colour and menu corrections followed the second round. No new blind test was run, per owner instruction. |
| **Documented total** | **1.5/10** | **4.0/10** | Computed from one full pass and six half credits. Previous checkpoint 3.5/10. The 9.5 target has not been demonstrated. |

The strict detector exits with status 1 when it finds quality issues. Scaffold gallery publishes them as warnings and fails on malformed measurements; B1/B2, all fixed-width Clock samples, the previously reviewed detector ranges, full holds, cancellation times, and the selected static contours have independent blocking gates. A green workflow does not award an unverified row.

## Final phase

F1 checkpoint saved. F2 authored state and action gestures, F3 Clock-relative selection timing, F4 globe onset, F5 switch positions, F6 page offsets, F7 timestamp review, F8 interruption and light rendering, and F9 header measurements are committed with their CI gates. F4 and F8 limits are listed below. F10 release uses the checked branch and a tag on the merge commit.

## Evidence

- [Still measurements](../../../.agents/skills/pixel-apk/references/google-spacing.md) and [inferred text parameters](../../../.agents/skills/pixel-apk/references/pixel-text.json).
- [Input recordings and measurement methods](../kit-motion/PHONE_CHECKS.md) and [historical Back samples](../kit-motion/PHONE_BACK_FRAMES.md).
- [Clock icon measurements](icon-traces/summary.json) and [independent Tea Shelf trial](TRIAL.md).
- CI publishes pixel-reference-sheets, the 60 Hz family / icon / window films, strict polish.json, and phone-tables. Numeric exports report each retained phone PTS, the alignment, observable, threshold and residual, including failures.

## Known gaps

- F4. Bedtime at PTS 9.03693 s in recording 122250 has a visible selection, but the residual shape energy after removing the fill step and settled noise gives no reproducible start/end across luma thresholds 115, 135 and 155. Keep the measured selection fill. The two globe endpoints also differ from one another by 24.49 ms; a single finish cannot meet both 8.33 ms windows.

- F8. Interruption and settled poses are tested in both render themes. Only the kit pill exposes analytical spring velocity. The other Material components are checked through sampled frames; instantaneous internal velocity and physical light-theme RGB are unverified.

- F9. Font weight and tracking remain estimated from video. Original PNGs were requested once and are unavailable.
- Other open evidence: fixed-time Back commits, remaining editor/snackbar/ripple states and the two earlier 7/10 blind results. No new phone run or blind trial in this release.

## Later

Independent light-theme phone captures and an independent app using the released kit can extend the evidence.
