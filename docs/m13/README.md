# M13 · Evidence and uncertainty

[Planner](../roadmap.md) · [Original benchmark](../experiment.md) · [Previous real-image audit](../m12/image-audit.md)

## Protocol before new runs

1. Combine aligned observations of static simulated ground only. Reject stale, conflicting or unregistered views. Separately test temporal agreement on all 143 actual Mobile test frames, grouped chronologically by video. Score masks against annotations. Never assume that a moving camera supplies a registered metric grid.
2. Use the existing WalkSafe adaptation of Depth Pro and the frozen M11 segmentation model on Seoul. Estimate a visible cross-section using depth, focal length and the largest floor run outside box regions. Preserve missing estimates. Never supply measured widths to inference.
3. Widen the 5 cm grid error allowance under weak evidence. Only a separately verified tighter bound can reduce it. Keep the 5 cm side margins unchanged. Evaluate illustrative precision changes separately.
4. Use all 514 Seoul images. Compare direct estimates to field width and a constant median baseline. Reserve archive 1 for residual calibration and archives 2–3 for evaluation. Archive separation cannot guarantee geographic independence. Report missing results, MAE, RMSE and empirical interval coverage on estimates. These photos were previously inspected in aggregate.
5. Exercise the 160 paired layouts and a separate deterministic set with observation errors, masked regions and deliberately broken assumptions. Count both error directions and withheld decisions. Preserve failed cases.
6. Compare coverage against the frozen baseline and report limitations. Treat 90% decision coverage, no observed false clears and 3 cm width MAE as goals only. Do not tune on the evaluation archives or deploy changes automatically.

All experiments are offline. Keep M5.2 pending and data, weights, GPS and local outputs outside Git.

## M13.1 · Two different uses of a second frame

Run `python observe.py` with the prepared Mobile split and M11 weights. [Counts](observation.json).

- On 143 actual frames across four videos, optical flow aligns the prior predicted mask to the current frame for 139 pairs. The first frame of each video uses its own prediction. Intersection raised pooled pixel precision from 96.05% to 97.32%, but recall fell from 97.17% to 91.36% and IoU fell from 93.43% to 89.12%. Keep optional. This comparison uses floor outside obstacle boxes, not physical clearances.
- On the 160 M12 maps, fill unknown cells only from a registered second observation of the same static scene. Reject conflicts and evidence older than 0.5 seconds, an experimental cutoff. Registration and stability must be supplied by the caller. The ideal simulated reveal increased definite decisions from 80 to 88, with zero false clears among 60 blocked cases. These are matched observations from the prior study, not new independent trials.

## M13.2 · Depth and segmentation

Install both [AI](../../requirements-ai.txt) and [depth](../../requirements-depth.txt) dependencies, the local M11 weights and [datasets](../datasets.md). Run `python cache_depth.py` from the root to populate the resumable Seoul cache, or `python photo_section.py "path/to/image.jpg"` for one photo. Uses the existing WalkSafe depth adaptation with Apple Depth Pro. No route labels are produced.

Use full-frame predictions at a common resolution, long edge 512 pixels. At 11 rows between 60% and 80% height, select the longest contiguous floor run outside obstacle boxes. Require at least five pixels and 90% positive finite depth. Multiply run length by median depth and divide by predicted focal length in the same pixel units. Take the median across at least six valid rows. Record median absolute deviation, range to ground and edge contact. This assumes roughly constant depth across each opening. Edge truncation, perspective and disconnected objects can bias the result.

Three analytic tests cover separated gaps, missing evidence and edge/outlier handling. The first 50 Seoul frames produced 30 estimates and 20 explicit abstentions before comparison with any measured widths.

## M13.3 · Evidence-dependent uncertainty

[Experimental functions](../../src/evidence.py) have two separate roles.

- For static metric maps use the largest of the original 5 cm allowance, grid pitch and the sum of supplied calibration residual and repeatability error. The 5 cm per-side margin remains separate. A smaller starting allowance requires explicit independent evidence and a sufficiently fine grid. No such field validation exists. The live tool remains unchanged.
- For single photographs, compare a fixed residual radius with an adaptive radius. The latter scales with a heuristic of 0.05 m plus row-width scatter, 2% of distance, 0.03 m per missing row and 0.25 m if any run touches an edge. Use the ceiling of 0.9 × (n+1) as the one-based rank of absolute calibration errors divided by scale, then multiply by the new scale. Floor radii at 0.05 m, truncate negative endpoints to zero and withhold missing predictions. Archive differences may break the exchangeability assumption. These are empirical intervals for widths, never clearance bounds for routes.

Tests cover insufficient calibration samples, weak evidence, positive finite bounds and the transition to uncertain when error increases.

## M13.4 · Field width comparison

Run `python seoul_benchmark.py` after the depth cache completes. [Aggregate results](seoul.json) include the model and archive-order fingerprints. The local CSV in results/m13/sections.csv retains missing estimates. The GPU ran all 514 images, including 170 calibration photos (136 estimates) and 344 evaluation photos (272 estimates). The cache order follows the verified pairs manifest. Do not reuse it with changed images.

The matched constant baseline predicts 3.035 m for every photograph. Direct estimates reduced MAE from 1.208 to 0.936 m, a 22.5% reduction. Mean signed error was −0.415 m. Only 8 of 272 estimates fell within 3 cm. Of the evaluation estimates, the 78 touching an image edge had MAE 1.345 m versus 0.771 m for the others. The median surveyed width of the 72 missing cases was 4.10 m. These groups contain different scenes and do not isolate the cause of error.

The [dataset](https://doi.org/10.5281/zenodo.22908353) protocol defines sidewalk width in metres but does not specify a corresponding image row. Modelled visible floor, surveyed sidewalk width and traversable clearance are distinct. Fixed intervals included 249/272 references and adaptive intervals 260/272, with median interval lengths over four metres. These widths are unsuitable for centimetre-scale decisions.

## M13.5 · Controlled failures

Run `python stress_routes.py` to regenerate [counts](stress.json) and the paired.csv and noise.csv records under results/m13. No model weights required.

The 160 original cases use 5 cm cells. The 352 additional trials use 1 cm cells, two chair widths, eleven true offsets from −12 to +12 cm around the required opening, two visibility states and eight perturbation settings. A single rectangular obstruction extends from the left wall. The true gap determines the reference, including equality. A reveal removes the visibility mask but retains the same measurement error. The algorithm sees only the observed grid and declared error class.

- Standard and degraded classes declare their respective 5 and 10 cm bounds. Each includes both error extremes and zero error. Across these 264 trials the fixed rule gave 80 definite decisions, 4 false clears and 6 false blocks. Combined evidence gave 120 definite decisions with zero errors on this subset.
- The remaining 88 trials declare 5 cm despite ±10 cm perturbations. Additional views increased false clears from 4 to 8 out of 40 blocked cases. This is a deliberately adversarial reliability check. Never promote the second view without validating the measurement model.

Repeated and mirrored cases are correlated. Preserve all groups, including failures.

## M13.6 · Decision and reproduction

[Final comparison](comparison.md). Keep the live defaults unchanged. Temporal agreement loses usable floor pixels. A second registered observation recovers some decisions but cannot correct a shared calibration error. None of the simulated coverage improvements establishes real-world performance. The 90% route coverage and 3 cm width targets remain unmet. Keep M5.2 separate.

From the root directory use Python in the project environment.

- `python main.py evidence --published` rebuilds the comparison from committed aggregates with standard Python only.
- `python main.py evidence` runs both dataset evaluations and the simulation suite, reusing completed local depth predictions. To recompute from scratch, use a fresh results/m13/depth directory. Use the same versioned datasets, prepared splits and checkpoint. Outputs stay in results/m13.
- `python main.py section "path/to/image.jpg"` estimates a visible cross-section for inspection only.
- `python -m unittest discover` runs the regression suite. The PDF check from M12 requires PyMuPDF.

The evidence does not justify enabling autonomous clearance decisions or narrowing the grid error allowance.
