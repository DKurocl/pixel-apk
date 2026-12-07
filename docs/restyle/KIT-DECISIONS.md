# Kit decisions for Phase B

[код] Compared tracked blobs with `git ls-tree -r HEAD:family` against the [canonical kit](../../.agents/skills/pixel-apk/assets/family-kit) at `c6f3023`. Revisions below pin the inputs before Phase A.

| App | Revision | Inventory |
|---|---|---|
| Alerts | 2799f13 | Every kit blob matches the baseline |
| Battery | 9c858b0 | 11 modified, 3 extra |
| Files | 5923013 | 14 modified, 1 missing |
| Tools | b9de506 | 14 modified, 1 missing |
| Music, VPN, Earbuds, TV, Books | f6c8fff, 8510dc9, ee52f35, 52b97bf, 3243bfa | No tracked family module |

## App-specific decisions

| Battery file | Decision and reason |
|---|---|
| `Cards.kt` | Promote `HeroCard` and `StatTile`. Battery uses both in BatteryPages. Alerts' Now screen also presents a hero with supporting readings. Keep the metric, thresholds, text and layout decisions in each app. |
| `PageHost.kt` | Promote the generic route host. BatteryRoot and AlertsApp both implement hierarchical Back with saved state. Use the recorded Settings transition and the newer timing already in AlertsApp. Each app supplies the route key, parent, depth and Back action. |
| `Tones.kt` | Promote the semantic colour pairs. BatteryPages and Alerts' PowerParts use stable status colours independently of wallpaper. Keep battery charge thresholds, alert classifications and widget resources in their apps. Exact Google RGB values need measurement. |

All three have one interactive example in Design Lab under **Status cards and their detail page**. [Family style](../../.agents/skills/pixel-apk/assets/family-kit/docs/FAMILY-STYLE.md)

## Every remaining family difference

Each named path is relative to `family/`. Kotlin source basenames refer to `src/main/kotlin/ua/olex/family/`. The same disposition applies to every listed app. No app needs a fork for these differences.

| Files | Apps | Decision for migration |
|---|---|---|
| `README.md`, `docs/FAMILY-STYLE.md` | Battery, Files, Tools | Use canonical guidance. Local copies still describe the previous title, symbol cut or bottom bar. |
| `Components.kt` | Battery, Files, Tools | Use canonical rows, page entry, subtitle and 22 sp title. These are shared screen components. |
| `Nav.kt` | Battery, Files, Tools | Use the Clock bar from the canonical kit. Its geometry, label and indicator timings have recorded sources. |
| `Glyphs.kt`, `src/main/res/font/material_symbols.ttf`, `tools/symbols.py` | Battery, Files, Tools | Use the Outlined subset and its matching generated accessors and builder as one set. No additional app glyph declaration in these copies. |
| `MorphGlyphData.kt`, `MorphIcon.kt`, `src/test/kotlin/ua/olex/family/MorphFilmTest.kt`, `tools/morph_data.py` | Battery, Files, Tools | Keep the existing canonical data, implementation, generator and film together. Icon gesture design remains an owner decision. |
| `Messages.kt` | Files, Tools | Add the missing shared Snackbar host when syncing. App-specific message strings stay in the app. |
| `Theme.kt`, `Splash.kt` | Files, Tools | Use the canonical type, surface roles and Android splash handoff. The older copies implement the same responsibilities. |
| `tools/glyphs.txt` | Files, Tools | Use the manifest that generated the canonical symbol subset. |

Run the drift guard from the toolkit checkout before and after migration. Preserve app-specific callers and behaviour, then compile and render the app in its own phase.
