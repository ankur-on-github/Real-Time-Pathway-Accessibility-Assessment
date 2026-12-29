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
