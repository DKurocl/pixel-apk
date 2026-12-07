# Reproducing the phone measurements

Use a local checkout and local copies of the original 1344 x 2992 recordings. Run these commands from this directory with Python, FFmpeg, ffprobe, NumPy, SciPy and OpenCV available. The scripts use 3 px/dp for the owner's recordings. The media stays outside the repository. Use a private scratch directory for numeric output.

The decoder checks that each requested frame has exactly one presentation timestamp. `index_clips.py` uses the same 84 x 187 reduction, 0.30 mean absolute grey change and 0.6 s rest threshold as the private thumbnail review. Index timestamps come from ffprobe's display-ordered frame records. All intervals are in seconds.

```sh
python index_clips.py "$DEC5" "$MOVIES2" "$MOVIES3"
python page_open_fit.py control
python page_open_fit.py "$SETTINGS_DEC5" 6.09 6.72 6.13 6.56
python pback.py "$SETTINGS_DEC5" 3.519 3.520 3.696 > "$OUT/b1-close.txt"
python pcommit.py "$SETTINGS_DEC5" 4.048 3.520 4.046 > "$OUT/b1-enter.txt"
python shellfit.py "$OUT/b1-close.txt" "$OUT/b1-enter.txt" free_e
python pback.py "$SETTINGS_DEC5" 7.184 7.185 7.463 > "$OUT/b2-close.txt"
python pcommit.py "$SETTINGS_DEC5" 7.80 7.185 7.756 > "$OUT/b2-enter.txt"
python shellfit.py "$OUT/b2-close.txt" "$OUT/b2-enter.txt" free_e
python holds.py "$SETTINGS_203119"
python pixel_features.py bar "$CLOCK_122250"
python pixel_features.py menu "$CALCULATOR_122025"
python quantify.py switch "$SETTINGS_203244"
python quantify.py ripple "$CLOCK_203212"
python quantify.py splash "$CLOCK_203212"
python launch_content.py "$CLOCK_203212"
python quantify.py expand "$CLOCK_122250"
python editor_shape.py "$CLOCK_122250"
python snack_fit.py "$CLOCK_122250"
```

The affine registration tools and Shell curve helpers are adapted from the supplied Claude handover. For B2 the original reference time 7.948 can be substituted for 7.80 to reproduce the contaminated-reference sensitivity test. The source-time test renders independently in Scaffold gallery. From the repository root, run `python tests/compare_phone_back.py "$PREVIEW_FILM" docs/restyle/kit-motion/phone` on the downloaded scaffold-gallery family film directory to reproduce the comparison. Each candidate geometry comes from the measured layer properties in the rendered frames. The phone reference excludes failed and low-correlation fits per layer.

From the repository root, the following reproduce the held-window contour, reconstructed inputs and Clock profile. The capture tools print numerical output. Keep the original captures local.

```sh
python tests/phone_measure/window_corner.py "$SETTINGS_203119" docs/restyle/kit-motion/phone/settings-holds.csv
python tests/phone_measure/replay_input.py docs/restyle/kit-motion/phone --check-source .agents/skills/pixel-apk/assets/family-kit/src/test/kotlin/ua/olex/family/TransitionFilmTest.kt
python tests/phone_measure/pill_outline.py "$CLOCK_122250"
python tests/compare_pill_outline.py "$KIT_FILM/tab-bar" docs/restyle/kit-motion/phone/clock-outline.json
python tests/compare_phone_back.py "$PREVIEW_FILM" docs/restyle/kit-motion/phone --require-match
```

Scaffold gallery requires all 123 registered layer samples. The strict comparison fails on a missing sample or any width/centre pair outside 1 dp at every common time within one 16 ms film frame. Each row reports the best time offset, both signed errors and the verdict. The artifact upload also runs on failure.

Reproduce the numeric globe coverage on the two Clock recordings, then check the generated Clock film set from the same checkout. The local 40%, 50% and 60% contrast masks use the 35th and 95th percentiles of the same 24 dp crop. Polar opening counts use the outer silhouette as their origin. The film comparison gates both optical endpoints for the hourglass and stopwatch within one 120 Hz frame. Its separate regression limits are 0.03 optical phase RMS for the globe and stopwatch, 3% for settled and peak globe ink area and a minimum 80% of the smallest measured polar opening. These are regression thresholds chosen for the synthetic renderer.

```sh
refs=docs/restyle/kit-polish/icon-traces
python tests/phone_measure/globe_ink.py "$refs/summary.json" globe-ink.csv "$CLOCK_122250" "$CLOCK_203212"
python tests/compare_clock_icons.py "$CLOCK_FILMS" "$refs" clock-tables
```
