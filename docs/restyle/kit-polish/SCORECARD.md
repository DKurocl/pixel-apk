# Pixel parity scorecard

Baseline is kit-motion f000b23. A question mark means a missing observation. Scores use the requested per-row pass thresholds; a single confirmed feature never establishes a whole row. The owner's initial 6.5/10 was a subjective rating.

| # | Baseline | Candidate evidence |
| --- | --- | --- |
| 1. Spacing | Settings gutter, standard row height and join match; not all roles compared | See google-spacing.md |
| 2. Shapes | Outer group 28 vs 20.03..20.05 dp; timer card 28 vs 28.03 dp | Settings 20 dp, card 28 dp |
| 3. Type | No full physical baseline set | Baselines, weight and tracking still need independent measurements |
| 4. Colour | No lossless capture of this palette | Compressed RGB cannot certify all roles within two levels |
| 5. Bar pill | 11/12 within 1 dp | See both alignment tables in Scaffold gallery |
| 6. Bar icons | Different glyphs and durations; no frame-level parity gate | See icon-traces/summary.json |
| 7. Pages and Back | B1 and B2 match at all 123 samples. Page open differs; other gestures incomplete | See kit-motion/PHONE_BACK_FRAMES.md |
| 8. Other motion | Components measured individually, mixed coverage | See kit-motion/PHONE_CHECKS.md |
| 9. Clean film | Existing detector reports reviewed findings; strict zero not met | See kit-motion/film-findings.json |
| 10. Blind test | Unobserved | Waiting for separate consent |
