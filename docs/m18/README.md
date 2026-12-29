# M18 | Vision pipeline performance

The [M17 study](../m17/README.md) leaves visual classification offline. Retain the measured grid, explicit uncertainty, one-second expiry, signed preview and audit requirements.

## M18.1 Baseline

Run `python profile_vision.py --baseline` on the baseline revision. [Baseline](baseline.json) includes output hashes and processing times. Use the first two images in metadata order for each of the 24 outdoor Mobile videos at 160 by 288 pixels. Adjacent mobile frames are **only** a varied pixel workload for change detection. They have no stationary-camera calibration.

Measure mapping on eight 640 by 500 simulated scenes at 5 cm. Measure route search on those layouts at 5 and 2 cm. Time five passes for changes and mapping, three for routes, with one warm-up call per kernel. Exclude decoding, hashing, model inference, rendering and communication. Require identical hashes for both change masks, the projected grid and detailed mask, and the full decision including every route point. Timing is machine-specific.
