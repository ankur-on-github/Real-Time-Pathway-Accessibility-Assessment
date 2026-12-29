# M12.4 · Frozen experiment protocol, version 1

[Research question](research-gap.md) · [Planner](roadmap.md)

Before running any new cases, fix the following rules. Preserve this version and label any later changes or exploratory analyses. The primary experiment isolates decisions on synthetic overhead maps. It does not test camera calibration, autonomous driving or physical safety. Exclude the ten development examples from scoring. M5.2 stays pending.

## Paired cases and independent answers

All coordinates in cm, x across a 180 cm path, y from entrance 0 to exit 300. Use 5 cm square cells, open ends, continuous side walls and half-open rectangles. Chair widths 70 and 80 plus 5 on each side give required diameters D of 80 and 90. Use 5 cm total error allowance e. This is a stress setting, not a measured confidence limit.

Cross each family with k = −10, −5, 0, 5, 10 cm, both chairs, both horizontal reflections and both variants. This gives 40 cases per family and 160 paired observations. Reflections are related, not independent samples. Reference pass means an ideal disc fits with tangency allowed. Use full geometry before hiding cells. Never pass labels or k to a classifier.

| Family | Variants and geometry | Independent reference |
|---|---|---|
| Split | At y = 130–160 place a 60 + 2k wide obstacle against the left wall or centred. | Largest single gap is 120 − 2k or 60 − k respectively. Compare with D. |
| Staggered | A left obstacle spans x = 0–90 at y = 60–90. A second 90 wide obstacle starts at y = 90 + D + k and lasts 30. Attach it to the same or opposite wall. | Same side leaves a straight 90 corridor. Opposite sides fit iff the vertical separation D + k ≥ D. Otherwise the expanded obstacles join the side walls into a barrier. |
| Limit | Leave a right gap D + k at y = 40–70 or 200–230. | Pass iff k ≥ 0. |
| Obscured | Leave a right gap D + k at y = 130–160. Supply either full visibility or hide the full y = 120–170 band including any obstacle. | Pass iff k ≥ 0 under either visibility condition. Record visibility separately. |

Check totals before scoring. Expected 20 + 32 + 24 + 24 = 100 passable and 60 blocked. Preserve the 20 hidden views even where observations coincide.

## Three rules on identical maps

1. **Local** adapts the area-of-interest trigger in [the base study](base-paper.md). Inspect the centred D-wide strip over the first 100 cm only. Any known blocked cell means blocked, otherwise any unknown means uncertain, else passable. This binary trigger has no metric width estimate. No steering, history or replication claim.
2. **Summed** uses the minimum across rows of total free width, even if split. Compute O excluding unknown and P including unknown.
3. **Connected** uses the existing distance transform and four-neighbour search for the widest continuous diameter, with the same two visibility assumptions.

For both width rules, pass if O − e > D, block if P = 0 or P + e < D, else uncertain. Keep malformed observations as unassessable. No tuning or dropping failures. The local rule differs in both horizon and decision criterion. Summed versus connected isolates connectivity more directly.

**Secondary AI stress test.** Render each observed grid at 8 pixels per cell, RGB free (180,180,180), blocked (160,60,40), hidden (0,0,0). Use the frozen M11 checkpoint on GPU when available. Keep known obstacles and unknown cells. Change a free cell to unknown if fewer than half its pixels satisfy floor ≥ 0.5 and obstacle < 0.5. Repeat connected search. This deliberately tests transfer to schematic views outside the training distribution. Do not infer outdoor accuracy or tune colours. Report separately from the three primary rules. No model training.

## Scoring and reproducibility

- Primary false clears = passable predictions / truly blocked cases within the blocked subset. False blocks reverse the classes. Include withheld answers in denominators. Report raw counts, percentages, overall and by family, definite coverage overall and by true class, uncertain and unassessable separately. Zero denominator means unavailable.
- For each baseline versus connected, also count errors among jointly definite cases. Show wins, losses and ties. No significance claims from correlated layouts. Treat lower error with lower coverage as a trade-off.
- Warm up each method once. Cycle method order by case. Measure one call per method per case with a monotonic clock, report median and p95 in ms using linear interpolation. Include rendering, inference and return to CPU for AI. Exclude scene creation, file output and camera capture. Record hardware, software and checkpoint digest. Times are machine-specific.
- Retain IDs, geometry parameters, references, visibility, decisions, timings and exceptions. Run tests on boundaries, masking, labels and metrics. M12.6 reports simulated outcomes only. Physical MAE/RMSE await independent measurements. Segmentation IoU remains a separate M11 result.
