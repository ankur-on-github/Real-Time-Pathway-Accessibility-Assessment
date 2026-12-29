# M18 | Vision pipeline performance

The [M17 study](../m17/README.md) leaves visual classification offline. Retain the measured grid, explicit uncertainty, one-second expiry, signed preview and audit requirements.

## M18.1 Baseline

Run `python profile_vision.py --baseline` on the baseline revision. [Baseline](baseline.json) includes output hashes and processing times. Use the first two images in metadata order for each of the 24 outdoor Mobile videos at 160 by 288 pixels. Adjacent mobile frames are **only** a varied pixel workload for change detection. They have no stationary-camera calibration.

Measure mapping on eight 640 by 500 simulated scenes at 5 cm. Measure route search on those layouts at 5 and 2 cm. Time five passes for changes and mapping, three for routes, with one warm-up call per kernel. Exclude decoding, hashing, model inference, rendering and communication. Require identical hashes for both change masks, the projected grid and detailed mask, and the full decision including every route point. Timing is machine-specific.

## M18.2 Optimisation

Run `python profile_vision.py` for the [comparison](comparison.json). Pairwise channel minima and maxima replace reductions along the RGB axis. Four-connected component labels identify admissible diameters before one breadth-first search reconstructs the same winning route. The optimistic bound requires no route reconstruction.

| Median time | Before | After |
|---|---:|---:|
| Mobile image changes | 8.47 ms | 1.66 ms |
| Simulated mapping | 73.75 ms | 25.50 ms |
| Simulated route | 42.35 ms | 6.02 ms |

The before and after hashes agree on all three workloads. A separate 150-case randomised check compares each route with exhaustive breadth-first search, including tied widths and single-row or single-column maps. These short runs do not measure end-to-end display delay.

## M18.3 Integrated viewer

Run `python main.py simulate --benchmark` then `python main.py verify --simulate`. The [60-second window](viewer.json) on this machine included 648 fresh displays (10.8/s) and 155.6 ms median and 201.4 ms p95 delay. No pauses or pre-display expiries occurred. The full session verified 651 audit events including shutdown and assessments outside the scoring window. This was a simulated camera with the 70 cm profile, 10 cm margins, 5 cm grid and no AI veto or phone. It measures end-to-end laptop software delay, excluding physical sensor and monitor delays.

All 164 tests passed. The 160 paired and 352 perturbed M13 layouts matched their prior aggregate counts for every method. Do not infer field readiness or attribute the entire difference from M8 timing to this optimisation. M5.2 remains pending.
