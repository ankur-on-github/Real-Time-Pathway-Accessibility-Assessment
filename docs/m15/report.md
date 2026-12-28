# M15 · Camera geometry and measurement accuracy

## Middlebury stereo scenes

Ten scenes supplied 446 valid reference distances out of 480 targets. Errors below use the 251 point pairs where all five methods gave an answer. Each method's availability uses all valid targets. Distances are in centimetres.

| Method | Available | Mean absolute error | Median absolute error | RMSE | Within 3 cm |
|---|---:|---:|---:|---:|---:|
| Depth Pro | 446/446 | 11.27 | 3.24 | 27.70 | 114/251 |
| Depth Pro with camera intrinsics | 446/446 | 11.73 | 3.39 | 28.00 | 110/251 |
| Depth Pro with one known length | 446/446 | 11.39 | 2.86 | 27.48 | 127/251 |
| Depth Pro with both | 446/446 | 11.43 | 2.96 | 27.81 | 126/251 |
| Calibrated stereo | 251/446 | 6.76 | 0.63 | 25.99 | 196/251 |

The known length comes from a separate reference segment in the same scene. Stereo uses two calibrated views and can abstain where matching fails. Its large RMSE relative to the median reflects occasional large errors.

## Seoul sidewalk widths

The camera height is unknown. These sensitivity tests use identical image boundaries and an estimated ground normal. Error statistics use 267 available estimates. All 344 evaluation photographs count toward decision coverage, including 77 missing estimates.

| Height assumption | MAE (cm) | Bias (cm) | Within 3 cm | Radius (m) | Definite at 80 cm | Definite at 90 cm |
|---|---:|---:|---:|---:|---:|---:|
| M14 implied height | 94.19 | -39.83 | 9/267 | 2.72 | 56/344 (16.3%) | 45/344 (13.1%) |
| 1.2 m | 92.21 | +22.91 | 11/267 | 2.54 | 101/344 (29.4%) | 93/344 (27.0%) |
| 1.5 m | 134.79 | +98.82 | 8/267 | 3.76 | 90/344 (26.2%) | 80/344 (23.3%) |
| 1.8 m | 195.24 | +174.72 | 2/267 | 4.96 | 73/344 (21.2%) | 71/344 (20.6%) |

No measured sidewalk was below either threshold. The false-clear rate is therefore unavailable. Resolving an interval above a width threshold does not establish route feasibility.

## Decision

Keep M15 offline. Calibrated stereo merits a future field trial. Neither assumed camera height nor one reference length reliably corrected single-image estimates. No physical field calibration was performed. The live settings are unchanged.
