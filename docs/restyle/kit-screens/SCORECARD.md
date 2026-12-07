# Lossless screenshot phase

S0 released at v1.0.0. This table records what the original images establish and the evidence still carried from the [polish scorecard](../kit-polish/SCORECARD.md). No new subjective score was collected.

| Row | Current evidence | Source |
| --- | --- | --- |
| 1. Spacing | Measured 35 flat regions across Settings, Calculator and all four supplied Clock tabs. Display first row 72 dp, root row 74 dp, search fill 70 dp tall. Complete screen matching is open. | PNG replaces covered video stills. |
| 2. Shapes | Calculator menu inferred radius 28.83 dp; kit 24 to 28 dp. Timer and Settings group retain their 28 and 20 dp tokens. Sheet edge fit is unresolved. | PNG connected contours; some legacy contours remain video. |
| 3. Type | Eleven fits using the bundled font. Body baseline pitch calculated as 20 dp. No unique Android weight or tracking value established. | PNG ink bounds and pitch; historical video reads remain identified. |
| 4. Colour | Twenty original light roles sampled. Six role checks on render. Dark instrument colours also have physical samples. Black scrim models 0.60 and 0.32. | PNG replaces synthetic light target and covered dark stills. |
| 5. Bar timing | Prior motion-start width result 12/12; first-visible origin 6/12. Pill delay 32 ms versus recorded 26 ms. | Video and CI films. |
| 6. Animated icons | Four original Bedtime Z traces. Computed maximum endpoint error 16.22 ms on the generated 16 ms film. The tighter 1-phone-frame threshold is open. | Video. |
| 7. Pages and Back | Prior fixed-time Back 64/123, within fitted frames 123/123. Prior page-open matched six opacity and six offset samples. | Video and CI films. |
| 8. Controls | Seven comparison sheets render shared components in both themes. Partial geometry and colour coverage; press pairs do not establish one universal opacity. | PNG for stationary switch, dialog, menu, snackbar, editor, picker and swipe background. Dynamics remain video. |
| 9. Clean frames | Timestamped motion review retained. Emulator run 47753468090 preserved the open sheet, draft, list index 4 and offset 1 px. No plain frame in 61 dark-transition and 64 light-transition encoded frames. | Generated films. |
| 10. Blind pairing | Last two historical rounds 7/10. No new trial requested or run. | Prior owner trial. |

The skill release is gated on both workflows for the final branch commit. See the live-theme-films and scaffold-gallery artifacts for the emulator frame counts and comparison sheets.

## Known gaps

The archive excludes light Clock and Calculator, and dark Settings root. Preserve the applicable video evidence.

S2: all eleven roles have PNG fits. Known gaps: weight and tracking are raster fits to a finite grid, not unique font settings. Single-line labels do not reveal line height. Body line height is observable on shot 06. Historical 60 percent summary and current 22 percent summary remain separately identified.

S3: 20 physical light roles sourced from PNG. The role fixture verifies six rendered surfaces. Independent component-level RGB verification of all 20 roles is still incomplete.

S4: observed press pairs fit different candidate alpha values. One pair cannot uniquely identify layer colour and alpha. Clock card and Calculator key models are numerical references only; overflow has a 9-level residual with its assumed ink. No engine-wide common alpha was inferred.

S5: fourteen actual component renders (seven parts in two themes) and seven comparison sheets. The picker uses the Material dial, the edit sheet exposes Delete/Save, and the swipe sheet captures the actual delete background. The fixtures use synthetic labels and sample palette roles. A per-contour gate covering every size, radius and channel is missing. The editor example covers three rows rather than the complete physical alarm editor; the static swipe specimen does not measure a finger trajectory.

S6: Design Lab assembled locally. The foreground emulator acceptance passed both theme changes on the release candidate in run 47753468090. The film detector observes encoded frames; refreshes omitted by Android screenrecord cannot be certified.

## Later

Translate floating three-item bar; no implementation or palette extraction in this phase.

## December 7 motion amendment

Rows 6, 8 and 9: Clock Bedtime now renders a bed and an isolated rising Z. The numeric camera mask yielded four independent traces. The generated 16 ms film shows optical onset/end at 192/736 ms; maximum absolute endpoint error is 16.22 ms across the four visits. No 1-phone-frame claim. Seven destination changes were measurable; the supplied index counted eight. Rows 7 and 8 add per-PTS observations of light Back, dark dialog, editor, Calculator menu and held press, swipe, snackbar and Undo. See dec7-motion/ and tab-traces/; compare scripts write resolved comparisons into the film artifacts.

Known gaps: the new archive contained six Dec 7 recordings. Drive 065634 was indexed but absent. Drive 153833 was measured instead. Phone-to-kit fixed-time comparisons for key ripple release, the complete delete/Undo/empty sequence, sheet dismissal by gesture, and separate light Back layers are incomplete. The low-resolution position scan uses an 8 px grid and omits the final occluded sheet edge. The seven new comparison sheets do not certify every 1 dp contour or every 2-level colour. The cross-app evidence does not establish an Expressive majority for the whole-page tab transition.

Later: Drive FAB menu and Translate floating navigation. Acquisition requests are collected once in references/google-median.md.
