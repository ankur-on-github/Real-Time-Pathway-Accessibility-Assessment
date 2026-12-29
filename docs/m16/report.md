# M16 · Outdoor results

## ETH3D depth

17 outdoor pairs supplied 3,030,958 reference pixels. The errors use only locations supported by both methods. Availability uses all reference pixels.

| Method | Available | MAE (m) | RMSE (m) | Mean absolute relative error |
|---|---:|---:|---:|---:|
| Depth Pro | 100.0% | 1.842 | 2.964 | 35.47% |
| Stereo | 79.2% | 0.638 | 2.839 | 8.42% |

## Mobile outdoor test frames

Floor labels exclude annotated obstacle boxes. The width metric compares the longest run on each sampled row, counting absent runs as zero. Edge error uses only rows where both prediction and reference have a run.

| Mask | Floor IoU | Boundary F1 | Width MAE (px) | Edge MAE (px) | Matched rows |
|---|---:|---:|---:|---:|---:|
| Original | 93.43% | 61.75% | 5.37 | 2.93 | 1494/1573 |
| Depth filter | 93.45% | 61.98% | 5.33 | 2.90 | 1494/1573 |

## Frame classification

A false clear here means that the method called a frame clear when the annotator marked it constrained. It does not establish wheelchair fit. Balanced accuracy weights the two labels equally. AUC measures how well scores rank the two labels.

| Score | Threshold | Validation balanced accuracy | Test balanced accuracy | Test AUC | False clear | False constrained |
|---|---:|---:|---:|---:|---:|---:|
| total | 1.00000 | 88.2% | 42.1% | 0.308 | 18/114 | 29/29 |
| contiguous | 1.00000 | 88.2% | 42.1% | 0.330 | 18/114 | 29/29 |
| depth | 1.00000 | 88.2% | 42.1% | 0.330 | 18/114 | 29/29 |
| connected | 0.99375 | 88.2% | 42.1% | 0.330 | 18/114 | 29/29 |

### Why width alone failed

The validation split had only 10 clear frames. It favoured a threshold requiring a nearly full-width opening. All four rules missed every clear test frame. All 18 incorrect clear calls came from the gate scene.

With manual masks and the unchanged contiguous threshold, the rule still missed 29/29 clear frames and mislabelled 15/114 constrained frames. This follow-up isolates a limitation of the width rule even with annotated boundaries.

## Seoul sidewalk widths

MAE compares all methods on the same 230 photos. The last columns count definite width comparisons among all 344 evaluation photographs, including missing estimates.

| Method | Available | Matched MAE (cm) | Error radius (m) | At 80 cm | At 90 cm |
|---|---:|---:|---:|---:|---:|
| Original | 272 | 85.63 | 2.73 | 52/344 (15.1%) | 45/344 (13.1%) |
| Depth filter | 272 | 85.64 | 2.73 | 50/344 (14.5%) | 43/344 (12.5%) |
| Exclude clipped spans | 230 | 87.91 | 2.72 | 24/344 (7.0%) | 20/344 (5.8%) |

Seoul has no below-threshold examples for these widths. The physical false-clear rate remains unknown. M5.2 is pending. The separate simulated ground-grid regression uses the M13 tests. No photographic measurement is converted to a live route decision.
