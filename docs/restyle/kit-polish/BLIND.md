# Physical paired review

## Round one

Measured on the owner’s Pixel 10 Pro XL. The package is ua.olex.lab.blind, a dedicated debug variant of Design Lab. The app uses the device’s current wallpaper palette. The capture harness measured at 1344 x 2992 pixels and 480 dpi. Every kit take came from the installed app. Each reference is an excerpt from the owner’s existing Pixel Settings, Clock or Calculator recording.

The scene set is page open, predictive Back commit, predictive Back cancel, Clock-style tab change, switch, overflow menu, radio-choice dialog, snackbar, alarm editor expand and launch content reveal. The gesture inputs to the kit were scripted through the AndroidX dispatcher. The launch comparison covers the arrival of page content. The system splash icon is outside the measured region.

Both options in a pair show the same-sized region at native pixel scale. Registration translates the crop to the corresponding control. Playback uses one offline video player with identical orientation, standard-speed 60 Hz timing, 1248 x 704 canvas, neutral outer padding and 72 frames per option. Each clip was decoded and checked for visible changes. Both switch takes stop before the next tap. Crop excerpts do not test an entire screen or an interactive gesture. Differences in context, artwork and recording compression may contribute to a correct choice.

Round order and Google side are independently shuffled with the operating system random source. A key on the owner's computer binds each side to its SHA-256 and the session identifier. Only opaque numbered MP4 files and that identifier go into app-private playback storage. No source label is available in the player. The APK has no network permission. The owner can replay, choose after watching both sides, revise a choice, and submit the ten picks. Submission is explicit and stored locally.

After submission score the private key and sheet with the kit’s blind_session.py. Record the total here, identify which visual cues explain correctly recognized scenes with the reviewer, and correct reproducible differences in the kit. Repeat once with new takes, new randomized assignments and a new key. The pass rule is at most six of ten correctly identified scenes.

## First result and corrections

Measured: seven of ten correct. The identified scenes were switch, tabs, expand, cancel, dialog, menu and launch. The owner reported that the navigation icons' motion was the clearest difference. Changing playback controls and surplus visual context also provided cues. The first score includes those confounds. The specific causes in the other six cases below are hypotheses supported by paired pixels.

| Scene | First physical recordings | Change to the shared kit |
| --- | --- | --- |
| World clock | The kit squashed the whole globe until its diameter approached zero. The reference retained a globe outline. Optical motion in the first reference ended at 366 ms, versus 400 ms in the earlier kit film. | Keep a stationary circular rim and latitudes. Project three meridians across its visible hemisphere with a 400 ms timeline. All 25 sampled production paths retain an 800 x 800 glyph-unit silhouette. |
| Switch | In dark mode the unchecked kit track merged into its row. In the phone crop the most common RGB differed by six levels on every channel between track and row. | Choose a separate dynamic container role for the dark track. The repeat also drives an actual press through the row to include its pressed thumb and ripple. |
| Editor expand | Rested handle 180 x 12 physical pixels, kit 96 x 12. | Use a 60 x 4 dp handle and the outline ink role. |
| Cancel | The return timings already agree within 5 ms. The returning page had a 144 px Back disc at x=48, while Settings had 120 px at x=72. | Use a 40 dp visible disc inside a 48 dp hit target, a 20 dp leading inset and a 56 dp subpage bar. |
| Dialog | The first candidate title occupied about 795 px of width. The reference title ended around x=752 from x=154. | Use a dedicated 18 sp radio-choice title and symmetric 27 dp minimum screen insets, with a 560 dp large-screen cap. |
| Menu | Reference contour reached 196 dp across. The candidate was about 128 dp wide and omitted the action icons. | Set the measured minimum width, rounded surface and optional Material Symbol leading slot. Existing text-only calls continue to compile. |
| Launch | Settled Alarms ink started at (73,271) in Clock and (49,283) in the kit, with near-identical ink width. | Increase the root title inset from 16 to 24 dp and remove the extra 4 dp above the app bar. The measured reveal curve is retained. |

The repeat keeps both answer buttons visible and enabled before, during and after either clip. Playback completion no longer changes the controls or the prompt. Review crops are narrowed to the named target, checked across time, and cut before unrelated actions. All kit clips are new captures. The private key and individual choices stay on the owner's computer.

## Repeat and subsequent measurements

The owner submitted all ten choices again. Measured result: 7/10, above the threshold of six. Both answer buttons were visible and enabled before and after A and B. Their bounds were identical on the physical Pixel. All ten kit takes were produced on an isolated display of that same phone. The phone reference used alternate actions where available; menu, snackbar and editor used new crops of the original events. No third trial was run.

The owner relied mainly on colours, described the popup as springy, and still recognized the globe despite the improvement. A thresholded connected-glyph measurement at 60 Hz shows an 8 to 60 px width in the first kit take, and exactly 60 x 60 px in all 31 observable frames of the second. The Google takes held 60 x 60 in all 38 and 42 samples. This measures the rim independently of the interior artwork. Google’s closed icon was not copied.

With permission, the same separate display then rendered Settings Display, Clock and Calculator, and the current kit. Only colour sample counts and rectangles were retained from the live Google surfaces. Details in [the surface table](../../../.agents/skills/pixel-apk/references/pixel-surfaces.md). The sampled dark snackbar in the kit changed from near-white to the wallpaper’s highest container. Its Google value still comes from compressed video.

Menu contours were measured at original frame timestamps, against the still background and independently of input timing. The reference stayed within its settled dimensions. The earlier kit overshot its final width by 11 px and height by 14 px. The correction uses Material’s anchor and focusable popup, reveals unscaled rows through a bounded rounded aperture, and keeps outside tap, Back and scrolling. See [physical menu values](menu-contour.json), [per-frame geometry](menu-contour.csv) and [globe measurements](globe-widths.csv). The measurements after the repeat do not receive a retroactive blind pass.
