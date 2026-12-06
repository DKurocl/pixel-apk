# Film clock calibration

ClockProbeTest measures a linear bar over 1000 ms (choice of test signal). It counts magenta pixels halfway down each image, converts the width back to elapsed animation time and records the Compose clock immediately before and after each capture. Every combination runs three consecutive times. The table contains the measured Windows sample results in ms. The Scaffold gallery step prints the full per-repeat CSV and uploads it with the films.

| Method | Requested | Actual clock step | Capture shift | Rendered step |
| --- | ---: | ---: | ---: | ---: |
| compose | 0 | 0 | 0 | 0 |
| compose | 8 | 16 | 0 | 16 |
| compose | 16 | 16 | 0 | 16 |
| compose | 33 | 48 | 0 | 48 |
| decor | 0 | 0 | 0 | 0 |
| decor | 8 | 16 | 0 | 16 |
| decor | 16 | 16 | 0 | 16 |
| decor | 33 | 48 | 0 | 48 |

Use `onRoot().captureToImage()` with automatic advancement disabled and one explicit 16 ms step per frame. Both capture paths added zero clock time in this probe. The Compose root also excludes the Android window decorations. Record the clock value for each capture. This sample measures virtual time only. The phone scanner uses packet timestamps.
