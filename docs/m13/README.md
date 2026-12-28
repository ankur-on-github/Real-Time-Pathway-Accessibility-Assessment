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
