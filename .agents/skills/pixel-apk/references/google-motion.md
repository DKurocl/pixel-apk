# Google motion, measured: bottom bar and page change (Clock and Play Store)

Source: a screen recording of Google Clock and Google Play Store on the owner's Pixel 10 Pro XL, 4 Dec 2026, 1344 x 2992, 120 Hz,
variable frame rate (use each frame's PTS, never frame index / 120). Density 3.0, derived from the nav indicator being 32 dp = 96 px.
Frames: [references/google-motion/](google-motion/). The video itself is not kept in the repo.

Everything below says how it was known: **measured** (pixels per frame), **read by eye** (from frames 8 to 17 ms apart, about 15 degrees),
or **not measured**. Do not tighten a number past its row.

## 1. A tab change does not animate the page (measured, two apps)

- Clock, World clock to Timers: the page is replaced in **one frame**. No fade, no scale, no slide, no stagger.
- Play Store, Apps to Games: also one frame. The new page arrives with grey skeleton blocks that fill with content later; that is loading, not a transition.
- All of the motion is in the bottom bar. So a tab page does not get a fade-through, a staggered entrance or an arrival animation.
  (Alerts did, until this note: fade-through 90 ms out, 210 ms in from 96 %.)
- Not measured: how a page deeper than a tab (Settings and back, Predictive Back) moves in these apps. They are not in the recording.

## 2. The indicator pill (measured)

- Size **56 x 32 dp** (164 x 96 px), the M3 Expressive indicator. Alerts and the old `:family` bar draw 64 x 32.
- Colours in the recording (a dark, blue tinted scheme): page `#0B0C11`, bar `#15191F`, pill `#394554`, selected icon `#B3BED3`.
  Use the theme's roles (`secondaryContainer`, `onSecondaryContainer`), not these numbers.
- The bar is 88 dp from its top to the screen bottom: 64 dp of bar plus the gesture inset.
- Opening, tap at 0: the pill is **not** a full capsule scaled from the centre. It starts at about the icon's own width (12 dp) at full
  height and grows **sideways**. Width in dp: +14 ms 15, +31 23, +47 26, +64 34, +82 39, +98 47, +115 48, +133 49, +148 51, +182 52, +198 53, then 55.
  About 90 % at +100 ms, 98 % at +200 ms.
- **No overshoot** was found in the width (monotonic). An earlier note in this repo said "a touch past its width"; that was not supported.
  It fits a critically damped spring: `spring(dampingRatio = 1f, stiffness = 900f to 1500f)`. Reading, not Google's constant.
- The pill that is let go shrinks and fades in about 70 ms, before the new one is half open.
- Ink (icon and label) of the chosen tab changes colour **in the first frame after the tap**; only the pill and the icon motion take time.

## 3. The icon (measured for one icon, read by eye)

Hourglass (Timers), tap at 0, in this order:

| t after tap | what happens |
|---|---|
| +8 ms | starts turning |
| about +90 ms | at 90 degrees |
| about +170 to +200 ms | at 180 degrees (the glyph is symmetric) |
| to about +300 ms | settles with a wobble of about 8 degrees either way |
| about +200 to +300 ms | **the sand in the lower bulb fills**, after the turn, as its own part |

- The fill is not a cross-fade from outline to solid. It is a part of the glyph that grows once the glyph has finished its main move.
- The whole thing is about **350 ms**, and it overlaps the pill's growth, so the eye reads it as one gesture.
- World clock (globe), Alarms: the inner lines of the globe fill quickly while the pill is still growing. No larger move.
- Not measured: the bell, map, bolt, history and stopwatch gestures. Their timing here is unconfirmed.

## 4. What this means for an owner app

1. Tab pages change at once. Motion budget goes to the bar.
2. Pill: 56 x 32 dp, grows sideways from the icon's width at full height, about 200 ms, critically damped, no overshoot; the old one goes in about 70 ms.
3. Ink changes colour at once.
4. Each icon's gesture is one move of about 350 ms whose fill belongs to the move (the part that fills does so at the end of it), never a separate
   fade that starts at a fixed delay.
5. The label weight change in the bar was not seen in the recording; do not rely on it.

## 5. How this was measured (to repeat for another recording)

1. `ffprobe -show_entries frame=best_effort_timestamp_time` gives each frame's real time. The file is variable frame rate.
2. `ffmpeg -ss T -t D -vsync passthrough -vf crop=...` writes every frame of a window; tile them with a time label (Pillow).
3. Pill width: per frame, the horizontal extent of pixels that differ from the bar colour on the row through the icon centre.
4. Density: a known size (the 32 dp indicator) over its pixel height.
5. Say in the note which numbers are measured and which are read by eye.
