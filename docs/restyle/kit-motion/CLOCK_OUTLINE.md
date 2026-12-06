# The Clock tab indicator outline

At PTS 5.836411 s in the 5 December Clock 122250 recording, the arriving pill already has its full height. The kit used to choose the smaller of width and height as its corner diameter. This made the narrow indicator's sides too straight. The shared `FamilyNavBar` now draws the full-height pill with its horizontal corner radius scaled by the width fraction. The icon, press area, opacity and progress keep their own geometry.

## Measured comparison

The test samples the left and right threshold crossings on twelve scan lines between 8% and 92% of the pill height. It interpolates the crossing between adjacent pixels at half the local fill-to-background contrast. The centre chord gives width. The moving comparison uses the rendered frame nearest in width with opacity above 0.5. Only the shape error normalizes the chords to equal centre width. Raw width remains separately reported. The phone and rendered crops are both at 3 px/dp. The previously published width-over-time comparison still checks motion onset.

| State | Phone width, dp | Old kit width, dp | New kit width, dp | Old shape RMS, dp | New shape RMS, dp | New maximum chord error, dp |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Moving, rendered frame 6 | 28.656 | 29.627 | 29.593 | 2.471 | 0.116 | 0.161 |
| Rest, independent final image | 55.859 | 55.973 | 55.973 | 0.281 | 0.281 | 0.431 |

Values are `measured` from pixels. The moving comparison was selected by visible width. It establishes the shape at this phase. The old implementation fails the 1 dp RMS shape gate, and the independent resting image passes in both implementations. CI also checks width within 1 dp at rest and within 3 dp at the nearest moving sample, an explicit sampling allowance at this phase. The local scan of the old and new images used the same frozen reference. The Kit's two rendered tabs and Clock's five tabs have different centres. No whole-screen similarity score is claimed.

[Numeric phone profile](phone/clock-outline.json) · [Phone extraction](../../../tests/phone_measure/pill_outline.py) · [Render comparison](../../../tests/compare_pill_outline.py)
