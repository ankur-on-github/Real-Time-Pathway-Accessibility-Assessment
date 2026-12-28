# M14 · Sidewalk width estimation

[Planner](../roadmap.md) · [Previous results](../m13/comparison.md)

## Protocol before new experiments

Results are exploratory because M13 already examined Seoul. Use archive 1 only for diagnostics and fitting. Keep archives 2 and 3 out of fitting. Preserve missing predictions and all negative findings. Keep M5.2 pending and live settings unchanged.

1. Reproduce previous errors, audit signed misses and frame edges.
2. Test image-guided boundary refinement on all 143 Mobile test frames at 160 × 288. Report IoU and pooled boundary F1 within two pixels against floor outside boxes. Apply the same rule to Seoul.
3. Fit a robust ground plane to depth and compare ray-intersection width with row medians.
4. Fit a median scale ratio per method on archive 1 excluding every third member. Reserve those members for 90% residual radii.
5. Compare median, raw, refined and plane methods and corrected variants on archives 2 and 3. Primary comparison is corrected plane versus M13 on matched photos. Report availability, errors, bias and 3 cm hits.
6. Count width decisions only for intervals wholly above or below 80 and 90 cm. Show withheld cases. Neither threshold has negative Seoul examples. Compare against simulated route outcomes separately.

All raw data and per-image diagnostics remain local.

## M14.1 · Error audit

Run `python width_audit.py` after M13. It verifies the existing model signature, archive manifest and evaluation MAE. The local ranked list is results/m14/largest.csv. [Aggregate counts](audit.json).

Archive 1 had 136 estimates and 34 missing. Errors exceeded 1 m on 60 estimates. Among the 20 largest misses, 19 underestimated width and 10 touched an image boundary. The worst miss was 5.02 m. Interior estimates also underestimated width by 0.94 m on average. Cropping alone cannot explain the observed bias. The reference protocol does not identify an exact image row.

## M14.2 · Boundary refinement

Run `python boundary_study.py` after the verified M13 cache and prepared Mobile test split. A local linear filter uses grayscale image structure to smooth the floor mask, limiting edits to a one-pixel boundary band. These experimental masks do not replace operational obstacle evidence.

[Results](boundary.json) on 143 real frames using the RTX 4060 Laptop GPU show pooled boundary F1 rising from 61.75% to 62.02%. We use a 3 × 3 morphological gradient and nearest-edge matches within two pixels. Floor IoU rose from 93.43% to 93.45%. The 514 original Seoul photos guided 157,795 pixel changes across their cached masks. Seoul has no reference masks in this study, so changed pixels alone do not show better detection.

## M14.3 · Ground geometry

Run `python width_features.py`. It verifies archive and model identities. Depth Pro predicts axial depth and focal length. Assuming a centred principal point and square pixels, fit inverse depth as a linear function of normalised camera rays on the lower visible floor. Five weighted least-squares passes downweight outliers. Reject sparse or poorly conditioned fits, nonpositive vertical depth gradients in inverse depth and median relative residuals over 15%. Intersect the two endpoint rays of the widest run on each sampled row with the plane. Use the median 3D separation from six or more valid rows.

[Available estimates](available.json) out of 514 photographs were 408 original, 410 guided and 403 plane. Missing rows stay blank in results/m14/features.csv. Tests cover known geometry with outliers and unsupported fits. Depth scale still comes from a learned model. The fit cannot supply independent metric calibration.

## M14.4 · Separate scale and residual fitting

Run `python width_calibration.py`. Archive 1 provides 114 fitting rows and 56 separate interval rows. Multiply each available image estimate by the median ratio of field width to model width in the fitting subset. The constant baseline uses its median field width. For each method sort absolute errors on the interval subset and use the one-based ceiling of 0.9 × (n+1). [Fitted values](models.json) retain counts for each method.

The plane correction was 1.286× from 90 usable fits. Its empirical radius was 2.66 m from 46 other examples. A large radius limits usefulness. Coverage on new locations is not guaranteed. Tests change evaluation labels and verify identical fitted parameters.

## M14.5 · Paired comparison

Run `python width_comparison.py`. [All methods and archive breakdown](comparison.json). Local predictions stay in results/m14/predictions.csv. MAE means mean absolute error, RMSE means root mean squared error and bias is estimate minus field width.

The primary comparison on 266 shared photos went against the proposed scale correction. Corrected plane MAE was 1.006 m versus 0.950 m for M13. Absolute error decreased in 157 cases but increased in 109, with larger losses outweighing the gains. In archive 2 the correction plus plane reduced MAE from 0.812 to 0.784 m relative to M13. In archive 3 it raised MAE from 1.107 to 1.258 m. The fitted scale did not transfer consistently.

## M14.6 · Coverage and deployment decision

[Comparison tables](report.md) · [Counts for each threshold](decisions.json)

Keep M14 offline. On the common 266 photos the unscaled plane lowered MAE by 0.62 cm relative to M13, but both averaged over 94 cm. Across all 344 evaluation photos the scaled plane resolved 91 width comparisons at 90 cm, versus 45 for M13 when using the same interval-fitting protocol. The scale correction increased overall error. All field widths exceed both thresholds. Even a constant estimate resolves every case here, illustrating why this sample cannot validate false-clear rates.

Rechecked all four M13 methods on the original 160 layouts and 352 stress cases. The photo methods were not used for simulated route labels or deployed. No M5.2 physical measurements were collected.

### Reproduction

- `python main.py width-study --published` regenerates the report from tracked aggregate files with the project core environment.
- `python main.py width-study` runs all six stages from the project root with the [M13 data and depth cache](../m13/README.md), prepared Mobile samples and frozen weights. Results and local diagnostics go to results/m14.
- `python -m unittest discover` checks the project, including independent scale and interval splits, paired scoring and reproduction of this report.

Before reconsidering deployment, collect independent measurements at marked image locations, including both sides of the clearance threshold.
