# M14 · Seoul width results

Archives 2 and 3 contain 344 evaluation photographs. All seven methods returned an estimate on the same 266 photographs. Errors are in centimetres. Signed bias is positive for overestimation.

| Method | Estimated | MAE | RMSE | Bias | Within 3 cm | Matched MAE |
|---|---:|---:|---:|---:|---:|---:|
| Constant median | 344 | 120.65 | 133.13 | +14.36 | 7/344 | 119.85 |
| M13 | 272 | 93.55 | 124.31 | -41.52 | 8/272 | 95.02 |
| M13 scaled | 272 | 103.54 | 148.41 | +38.77 | 8/272 | 104.76 |
| Guided mask | 273 | 92.96 | 123.49 | -41.12 | 5/273 | 94.61 |
| Guided mask scaled | 273 | 101.74 | 145.61 | +35.91 | 7/273 | 102.82 |
| Ground plane | 267 | 94.19 | 125.30 | -39.83 | 9/267 | 94.40 |
| Ground plane scaled | 267 | 100.74 | 143.40 | +28.95 | 12/267 | 100.63 |

## How often does the estimated interval resolve a width threshold?

The interval must lie entirely on one side of the threshold. Equality means uncertain. Missing photos remain in the denominator. Every measured sidewalk exceeded both thresholds, so the false-above rate is unidentifiable. The constant median ignores the photo and cannot identify a narrow stretch.

| Method | References in interval | Missing | Definite at 80 cm | Definite at 90 cm | Uncertain at 90 cm | Incorrect below at 90 cm |
|---|---:|---:|---:|---:|---:|---:|
| Constant median | 325/344 | 0 | 344/344 (100.0%) | 344/344 (100.0%) | 0 | 0 |
| M13 | 264/272 | 72 | 52/344 (15.1%) | 45/344 (13.1%) | 227 | 0 |
| M13 scaled | 245/272 | 72 | 101/344 (29.4%) | 98/344 (28.5%) | 174 | 0 |
| Guided mask | 266/273 | 71 | 50/344 (14.5%) | 44/344 (12.8%) | 229 | 0 |
| Guided mask scaled | 247/273 | 71 | 101/344 (29.4%) | 98/344 (28.5%) | 175 | 0 |
| Ground plane | 259/267 | 77 | 56/344 (16.3%) | 45/344 (13.1%) | 222 | 0 |
| Ground plane scaled | 242/267 | 77 | 96/344 (27.9%) | 91/344 (26.5%) | 176 | 0 |

## Separate simulation regression

We reran the original ground-grid experiment and stress suite without feeding photo intervals into the planner. All four M13 methods reproduced their aggregate counts. The stress suite includes deliberately incorrect error bounds.

| Suite | Method | Definite | False clear | False block |
|---|---|---:|---:|---:|
| paired | original | 80/160 | 0/60 | 0/100 |
| paired | combined | 88/160 | 0/60 | 0/100 |
| noise | original | 112/352 | 8/160 | 12/192 |
| noise | combined | 184/352 | 8/160 | 12/192 |

These are separate outcomes. An image width estimate cannot establish a continuous route. Physical calibration remains pending.
