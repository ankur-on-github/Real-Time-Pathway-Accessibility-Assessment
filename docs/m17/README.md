# M17 | Outdoor visual classification

[Planner](../roadmap.md) · [M16 baseline](../m16/report.md) · [Dataset details](../datasets.md)

## M17.1 Data audit and protocol

Run `python study_access.py` after preparing Mobile Path Passability. The [audit](audit.json) decoded all 813 outdoor images, checked their dimensions and compared each resized RGB array with the prepared split. All matched. No identical resized frames or source videos crossed splits. Nearby views of the same place can still recur.

| Split | Frames | Clear | Constrained | Videos | Videos containing clear frames |
|---|---:|---:|---:|---:|---:|
| Train | 571 | 96 | 475 | 17 | 6 |
| Validation | 99 | 10 | 89 | 3 | 1 |
| Test | 143 | 29 | 114 | 4 | 2 |

The M16 width rule missed every clear test frame. An alternative should consider scene appearance and obstacles throughout the image. Mobile supplies the relevant human labels. Seoul supplies survey widths and ETH3D supplies depth, so neither is a valid extra source of clear/constrained labels.

### Protocol before model fitting

- Compare a frozen ImageNet ResNet-18 embedding against a lower-cost gradient orientation descriptor. Use RGB images alone at inference. Never give the classifier filenames, video or scene IDs, human obstacle annotations, or target masks.
- Fit class-balanced ridge classifiers with fixed regularisation on unit-length features. Produce one out-of-fold score per training frame by withholding its entire video. Choose the threshold and descriptor maximising pooled balanced accuracy subject to at most 15% false clears among constrained training frames. Break ties by fewer false clears. Include an always-constrained fallback.
- Lock the choice before scoring validation or test. Report both descriptors, M16, counts, AUC and per-video variation. Repeat evaluation on unseen scene groups within training as a sensitivity check. Report failures even if the chosen rule loses. M16 already examined the test set, so the comparison is exploratory.
- Keep the model offline. A human visual label does not measure wheelchair clearance. Leave M5.2 pending and keep live guidance unchanged.

## M17.2 Image descriptors

Install `requirements-ai.txt` and run `python study_access.py extract`. Both descriptors use the same full 160 by 288 RGB view. HOG uses half-resolution grayscale and nine orientation bins. ResNet-18 uses the frozen ImageNet V1 weights, standard channel normalisation and global average pooling without cropping. Unit-normalise both vectors. Check the first four frames per split again in a smaller batch. The local cache stores input fingerprints and features separately from labels.

[Feature checks](features.json) cover 813 frames. The repeat check found a maximum absolute difference of 0.000154 on the initial training subset with reduced precision. Disabling TF32 convolution yielded identical repeated vectors in the sampled batches on CUDA.

## M17.3 Training

Run `python study_access.py fit`. Leave one of the 17 training videos out in turn. For each fold, give each class equal total weight, normalise the weights to sum to the training count, centre the features on that fold and regress to +1 for clear and -1 for constrained with a unit ridge penalty. Use greater than or equal to the selected threshold for clear. Refit each model on all training frames. These scores measure selection performance, not independent accuracy. The 15% constraint applies to training only.

[Frozen selection](selection.json) chose ResNet at 0.409597. It classified 63/96 clear frames correctly with 23/475 false clears across the training folds. HOG recovered 34/96 with 69/475 false clears. The classifiers and image-level features stay local.

## M17.4 Locked comparison

Run `python study_access.py evaluate` from the project root after M16 frame caching. This compares the saved selection with the published training thresholds, reconstructs M16 contiguous scores by image identifier, and confirms the original confusion counts before comparison. AUC gives half credit for ties. Single-class videos have no balanced accuracy.

[Per-video results](evaluation.json) include every outdoor validation and test frame.

| Method | Validation balanced accuracy | Test balanced accuracy | Test AUC | False clear | Missed clear |
|---|---:|---:|---:|---:|---:|
| M16 contiguous | 88.2% | 42.1% | 0.330 | 18/114 | 29/29 |
| HOG | 94.4% | 62.1% | 0.832 | 0/114 | 22/29 |
| Selected ResNet | 97.2% | 64.6% | 0.939 | 2/114 | 20/29 |

The selected model ranks frames well but the operating threshold misses 20 of the 23 clear frames in a single passage video. It detects all six clear frames at the gate and mislabels one constrained frame there and one in the second passage. HOG made fewer false clears in this sample. Neither model has enough independent evidence for operational clearance. No test-set threshold adjustment was made.

## M17.5 Scene sensitivity and offline prediction

Run `python study_access.py sensitivity`. For each descriptor, hold out an entire training scene family (all passages, all gravel variants or wide paving). Use only remaining videos for inner threshold selection and refit on those remaining images. This sensitivity check uses training data only. No evaluation frames enter the fits.

Run `python main.py visual-study --photo path/to/image.jpg` after fitting. The result is a visual label and ridge score, not a calibrated probability. The expected input is a portrait path photo similar to Mobile. The command uses a local model and saves no image.

[Scene check](sensitivity.json) shows poor transfer. Across outer folds ResNet reached 49.0% balanced accuracy and made 128/475 false clear calls, all in the passage fold. With gravel withheld, inner folds selected the all-constrained fallback. Wide paving had no clear detections. HOG reached 25.3%. Pooling here combines different fitted models. These three scene families are too few to estimate performance on new locations reliably.

## M17.6 Integration decision

Run `python main.py visual-study reproduce` after preparing Mobile and the M16 frames. [Reproduction](reproduction.json) repeated extraction and fitting, matched the published evaluation and scene results, and reproduced all four M13 aggregate methods across 160 paired and 352 perturbed layouts. The simulated layouts check the separate ground-grid algorithm.

**Keep the visual classifier offline.** The severe scene-transfer errors rule out using it to authorise, veto or override a route. For M18, optimise the fixed-camera pipeline with unchanged geometric decisions and mandatory verification. Future evaluation needs independent sites with both labels at each site and measured widths for physical claims.
