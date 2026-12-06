# Building a screen against a Pixel reference

Start with the screen the user actually needs. Choose a reference app, one interaction and an observable end state. For a settings page this might be the Settings switch thumb at rest and the content visible after Back. A Clock tab and a Settings subpage have different transitions.

## Choose the implementation

| Screen or action | Reuse | Compiled example to open |
| --- | --- | --- |
| Settings overview and subpage | `PageScaffold`, `FamilyGroup`, `FamilyRow`, `SwitchRow`, `ChoicePage`. Use the group-provided row position. | The Settings tab and unit selector in [CounterApp](../assets/template-monorepo/module/src/main/java/MainActivity.kt) |
| Tabs, primary action and feedback | `FamilyNavBar`, `FamilyFab` and `MessageBar`. Keep the selected tab when the user returns from a detail page. | The Count tab and history in [CounterApp](../assets/template-monorepo/module/src/main/java/MainActivity.kt) |
| Status page with a detail route | `HeroCard`, `StatTile`, `PageHost`. Write the status in words as well as giving it a semantic colour. | `StatusPageDemo` and `StatGridDemo` in [Design Lab](../examples/design-lab/src/main/kotlin/ua/olex/lab/TopicsRound2.kt) |
| Instrument or adjustable value | `DestinationTile`, `FamilyReading`, `FamilySlider`, `FamilyIconSwitch`. Expose units and the enabled state. | `InstrumentControlsDemo` in [Design Lab](../examples/design-lab/src/main/kotlin/ua/olex/lab/TopicsRound2.kt) |
| First load, refresh, unavailable data or retry | `LoadHost`, `LateText`, `FamilyButton`. Preserve cached content during refresh. | `LoadingExample` in [Design Lab](../examples/design-lab/src/main/kotlin/ua/olex/lab/TopicsLoading.kt) |
| Light, dark and 200% text | Render the activity's composable with the same saved state and theme roles. Test wrapping, click targets and the empty state. | [GalleryTest](../assets/template-monorepo/module/src/test/java/GalleryTest.kt) |

Run `python scripts/screen_recipe.py` for the available screen types. For example, `python scripts/screen_recipe.py instrument` prints the relevant guide section and the current Kotlin example with its source line. Both work offline in a newly generated app.

Use the [family guide](family-style.md) for dimensions and component choices. The [motion map](motion-map.md) connects each interaction to its implementation and evidence.

## Compare the rendered screen

Capture an opaque, lossless PNG of each settled surface. Use the same density, font, font scale, language, system bars, state and dynamic palette when comparing complete screens. For different content or screen sizes, compare a named region with the same dimensions at both origins. Include surrounding space to detect a component that moved. Comparing a translated crop tests its appearance only. Phone video compression and wallpaper differences can change RGB values even when geometry agrees.

Run from the skill directory. Pillow is the image dependency used by the gallery. The first command tests an entire screen. The second illustrates a 168 x 96 px region with an independent origin in each image. Substitute actual coordinates obtained from the captures.

```sh
python scripts/compare_screen.py reference.png app.png --json
python scripts/compare_screen.py reference.png app.png --region tab 40 220 64 300 168 96 --json
```

The generated gallery writes semantic bounds alongside its screenshots of Settings and History. Use the following from the generated app root with `<module>` replaced by its slug. This checks that switching content within the History tab preserves the location, extent and pixels of the bottom bar.

```sh
python .agents/skills/pixel-apk/scripts/compare_screen.py apps/<module>/build/reports/ui-previews/history-total-light.png apps/<module>/build/reports/ui-previews/history-entries-light.png --region-from bottom-bar --json
```

The sidecar is `<image-stem>.regions.json`. It contains `size_px` as width and height, `density` as pixels per dp, and a `regions` object with named [x, y, width, height] rectangles relative to the screenshot. Both sizes and densities must agree for a layout comparison. A changed rectangle fails the named check even when its pixels match at the new origin. Export additional stable nodes from the screen's gallery the same way.

By default every RGB channel must match. The JSON gives the number of changed pixels, their bounding rectangle in the candidate, the maximum channel difference and the mean absolute error per channel. Coordinates are pixels from the top left, with exclusive right and bottom bounds. Multiple `--region` arguments are checked separately. Exit 0 means every selected region meets the stated limits, 1 means a measured difference, and 2 means incompatible input. The tool emits numbers and keeps both images local.

For compressed or anti-aliased references, first measure repeat captures of the same state. Pass explicit `--channel-tolerance` and `--max-changed-percent` only when that control supports them. Record the limits, both sources, the region and the worst difference. Keep a changed-state or shifted control to verify that the comparison still detects the defect of interest. A blank region cannot establish that a switch, glyph or text was rendered.

## Compare the gesture

Clock ink, pill width, content motion and Shadow or scrim opacity are separate signals. For films use the [frame checks](flicker-check.md) and the [Pixel measurements](pixel-measurements.md). Read original timestamps, match the display configuration, and compare the two layers of a Back gesture separately. Keep the candidate's fitted values distinct from measurements of a target device. A passed screenshot comparison describes the chosen state and region. State coverage for dark mode, large text, committed gestures and cancelled gestures separately.
