# M13 · What changes when a second observation is available?

Methods and reproduction steps are in docs/m13/README.md. The planner is in docs/roadmap.md.

## Mobile Path Passability

143 real frames from 4 videos, including 139 consecutive sampled pairs. Scores measure floor pixels outside obstacle boxes.

| Mask | Precision | Recall | IoU | False positive pixels |
|---|---:|---:|---:|---:|
| Current frame | 96.05% | 97.17% | 93.43% | 94,754 |
| Temporal agreement | 97.32% | 91.36% | 89.12% | 59,702 |

## Seoul Sidewalk Accessibility

Archive 1 supplied 170 field widths and 136 usable estimates for interval calibration. Its median field width was 3.04 m. Across archives 2 and 3 the method withheld 72 estimates. Errors are in metres. Positive bias means overestimation.

| Evaluation | Estimates | Direct MAE | Direct RMSE | Bias | Median baseline MAE on same photos | Within 3 cm |
|---|---:|---:|---:|---:|---:|---:|
| Archive 2 | 144/170 (84.7%) | 0.802 | 1.121 | -0.473 | 1.219 | 5/144 (3.5%) |
| Archive 3 | 128/174 (73.6%) | 1.085 | 1.367 | -0.350 | 1.195 | 3/128 (2.3%) |
| Combined | 272/344 (79.1%) | 0.936 | 1.243 | -0.415 | 1.208 | 8/272 (2.9%) |

The constant median has MAE 1.207 m across all evaluation photos. The matched column above excludes missing predictions from both methods.

| Width interval | Field widths inside interval among estimates | Median interval length |
|---|---:|---:|
| Fixed | 249/272 (91.5%) | 4.19 m |
| Adaptive | 260/272 (95.6%) | 4.21 m |

An interval can cover the true width simply by being wide. Read its length alongside its hit rate. The publisher describes sidewalk width in metres without specifying its exact image row. The predicted visible opening and the surveyed width may differ. Neither is a complete route label.

## Simulated route decisions

Each row uses the same cases within its group. The baseline uses 5 cm of total error. The reveal uses a second static view. Adaptive uses the declared error if larger. Combined uses both. Withheld cases remain in the denominators.

| Scenario | Method | Definite | Uncertain | False clears | False blocks |
|---|---|---:|---:|---:|---:|
| Original layouts | original | 80/160 (50.0%) | 80 | 0/60 (0.0%) | 0/100 (0.0%) |
| Original layouts | reveal | 88/160 (55.0%) | 72 | 0/60 (0.0%) | 0/100 (0.0%) |
| Original layouts | adaptive | 80/160 (50.0%) | 80 | 0/60 (0.0%) | 0/100 (0.0%) |
| Original layouts | combined | 88/160 (55.0%) | 72 | 0/60 (0.0%) | 0/100 (0.0%) |
| 5 cm bound | original | 36/132 (27.3%) | 96 | 0/60 (0.0%) | 0/72 (0.0%) |
| 5 cm bound | reveal | 72/132 (54.5%) | 60 | 0/60 (0.0%) | 0/72 (0.0%) |
| 5 cm bound | adaptive | 36/132 (27.3%) | 96 | 0/60 (0.0%) | 0/72 (0.0%) |
| 5 cm bound | combined | 72/132 (54.5%) | 60 | 0/60 (0.0%) | 0/72 (0.0%) |
| 10 cm bound | original | 44/132 (33.3%) | 88 | 4/60 (6.7%) | 6/72 (8.3%) |
| 10 cm bound | reveal | 88/132 (66.7%) | 44 | 8/60 (13.3%) | 12/72 (16.7%) |
| 10 cm bound | adaptive | 24/132 (18.2%) | 108 | 0/60 (0.0%) | 0/72 (0.0%) |
| 10 cm bound | combined | 48/132 (36.4%) | 84 | 0/60 (0.0%) | 0/72 (0.0%) |
| 10 cm error declared as 5 cm | original | 32/88 (36.4%) | 56 | 4/40 (10.0%) | 6/48 (12.5%) |
| 10 cm error declared as 5 cm | reveal | 64/88 (72.7%) | 24 | 8/40 (20.0%) | 12/48 (25.0%) |
| 10 cm error declared as 5 cm | adaptive | 32/88 (36.4%) | 56 | 4/40 (10.0%) | 6/48 (12.5%) |
| 10 cm error declared as 5 cm | combined | 64/88 (72.7%) | 24 | 8/40 (20.0%) | 12/48 (25.0%) |

These are controlled comparisons with repeated layouts. Error frequencies describe this test set only. A second view cannot correct systematic bias shared by both views. Field validation and M5.2 remain pending.
