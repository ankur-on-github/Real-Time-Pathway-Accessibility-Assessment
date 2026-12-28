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
