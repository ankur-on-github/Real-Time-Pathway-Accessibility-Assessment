# M11 · Dataset and AI development

Run from the repository root in an environment with CUDA-enabled PyTorch and torchvision. Install the remaining packages using `python -m pip install -r requirements-ai.txt`. Keep the original core environment available for the CPU prototype. Downloads use the curl executable and Python requests.

## M11.1 · Rebuild the local data

- `python acquire.py mobile` retrieves [Mobile Path Passability](https://huggingface.co/datasets/VasilchikovAV/Mobile_path_passability_dataset/tree/7eaeea41b2fb9708978e0b9c746b50b04c0cf3d6) from VasilchikovAV (CC BY-NC 4.0). Each file is checked against its Git blob ID or LFS SHA-256. Source files stay in `datasets/mobile`.
- `python acquire.py seoul` downloads [Seoul Sidewalk Accessibility](https://zenodo.org/records/22908353) to `datasets/seoul`. It verifies the publisher checksums, decodes the images and checks dimensions against the measurement CSV. Many source names use HEIC while distributed files use JPEG. Matching uses unique case-insensitive stems and rejects duplicates. The local pairs.csv omits GPS coordinates. Repeating the command reuses verified files and completed chunks. Allow at least 10 GB of temporary free space.

The mobile annotations distinguish visible free-space polygons from rectangular obstacle regions. Seoul contains field attributes on a different collection. Never merge its width labels into the mobile masks. Use Seoul separately once the imagery is paired. The 514 listed measurements range from 0.92 to 10.15 m. None is below the 90 cm example requirement. The local scale check remains pending.

All 1,011 mobile files passed checksum verification, including 994 JPEGs. All five Seoul files passed their published MD5 checks. Each of the three image archives was verified before decoding. The archives contained 170, 170 and 174 images. All 514 exported JPEGs matched unique source IDs and the expected pixel dimensions, including 464 names originally ending in HEIC. These images were reserved for separate experiments and did not enter training.

## M11.2 · Prepare targets

Run `python prepare.py`. It checks the official image lists against metadata and COCO IDs, checks every decoded size and annotation count, and rejects overlap by source video. It writes RGB and two independent binary channels at 160 × 288 pixels in `datasets/prepared`. Obstacle box regions can overlap floor polygons. They include background pixels and should never be read as exact obstacle outlines.

| Split | Frames | Videos | Floor pixels | Box pixels | Frames with boxes |
| --- | ---: | ---: | ---: | ---: | ---: |
| Training | 696 | 21 | 43.33% | 8.80% | 451 |
| Validation | 155 | 5 | 54.00% | 2.49% | 95 |
| Test | 143 | 4 | 36.00% | 6.89% | 74 |

## M11.3 · Baseline and selection

Run `python learn.py baseline`. At each pixel, predict a label if at least half of training images have it at that location. This tests how much can be inferred from composition alone. Validation IoU was 0.6144 for floor and zero for box regions. No box pixels were predicted, so precision is undefined.

The learned model fine-tunes a torchvision ResNet-18 with ImageNet weights. It combines four feature scales and predicts two independent probability maps. The fixed threshold is 0.5 for each channel. Select the checkpoint with highest mean of the two validation IoUs over 15 epochs before testing. Scores pool pixel counts across frames. They do not measure wheelchair passability.

## M11.4 · GPU training

Run `python learn.py train` with CUDA to reproduce the experiment. The first run downloads the torchvision ResNet-18 weights. The optimizer uses AdamW, cosine learning-rate decay, mixed precision, horizontal flips and brightness jitter. Binary cross-entropy and soft Dice loss supervise both outputs. See [run settings](ai/training.json) and [validation history](ai/history.json). The seed sets the sampling order and initialization. GPU kernels can introduce small differences across runs.

The RTX 4060 Laptop GPU ran 15 epochs in 38.03 seconds of combined epoch time including validation, excluding setup and checkpoint writes. Epoch 6 achieved the best mean validation IoU (0.8360). The selected local file is `datasets/model/best.pt` with SHA-256 `49292abcf65aa35bf5a5c57c97d67b0c052c47d8625e9d2c47e60c8a0724f358`. Training again replaces the local checkpoint. The repository contains no weights.

## M11.5 · Frozen evaluation

Run `python learn.py test` for the selected model. [Held-out scores](ai/test.json) cover 143 frames from four source videos. The mean IoU across both outputs was 90.56%. Pixels were evaluated at model resolution, pooled across the test split. Strong correlations within videos mean the effective number of independent settings is small.

| Method and output | IoU | Precision | Recall | F1 |
| --- | ---: | ---: | ---: | ---: |
| Position prior · floor | 66.23% | 76.17% | 83.53% | 79.68% |
| Learned · floor | 93.43% | 96.05% | 97.17% | 96.61% |
| Position prior · box region | 0% | undefined | 0% | 0% |
| Learned · box region | 87.69% | 95.75% | 91.24% | 93.44% |

Floor IoU ranged from 91.26% to 94.71% across videos. Box-region IoU ranged from 77.79% to 93.65% on the three videos with positive regions. The remaining video had neither positive labels nor predicted boxes. No model selection used test scores.

## M11.6 · Optional calibrated integration

Append `--model datasets/model/best.pt` to the fixed-pair `map_ground.py` command, `python main.py demo`, `python main.py replay`, `python main.py simulate` or the calibrated live command. For live and simulated cameras, first [pair the same model](../README.md#secure-live-mode) and pass the same pairing folder on launch. The original geometry-only mode remains the default. Run the acquisition, preparation and training steps first on a new machine.

Floor probability must reach 0.5 and box probability must stay below 0.5 to retain free evidence. Other cells lose visibility. The network cannot erase existing contacts or reveal unseen ground. Calibration and an aligned empty reference remain necessary for a metric route. Synthetic and landscape images can differ substantially from the portrait training images.

On Windows the live tool uses a dedicated process for inference. Direct use of PyTorch in the GUI background worker caused an access violation in this environment. The isolated worker completed 30 fresh assessments in a six-second simulated run. This was a smoke test only.

## M11.7 · Single photo or recording

```powershell
python main.py segment --image path/to/photo.jpg
python main.py segment --video path/to/video.mp4
```

After Seoul verification run `python main.py segment --seoul 1` to try a row from 1 through 514 without extracting archives. The reader corrects orientation and limits the longest edge to 1280 pixels. Neither the recorded width nor coordinates enter the model. Rows 1, 171 and 341 ran on CUDA, one per archive. This checks input handling only. No segmentation labels or camera calibration were assumed.

Use the checkpoint from training. The tool writes an overlay plus timing metadata in a new local results folder. For a still, it also saves the separate probability images. Teal indicates predicted free space, orange indicates the predicted obstacle region, and the original colours remain elsewhere. The uncalibrated mode never outputs centimetres or clearance decisions.

A native 1280 × 2276 validation photo and an ordered 29-frame clip assembled from a single validation source were checked on CUDA. The original source recording is not distributed. The synthetic clip uses sampled images at 320 × 568 and 4 fps. All 29 output frames decoded. Median inference after the first frame was 4.5 ms, excluding decoding, overlay drawing and encoding.

## M11.8 · Paired comparison

Run `python ai_review.py` to repeat the validation media checks and compare the original and AI-assisted map on eight development camera pairs. The source and overlays stay local. [Recorded comparison](ai/review.json).

| Input | Geometry only | Strict AI support |
| --- | --- | --- |
| Empty and edge box | 2 passable | 2 uncertain |
| Centre box | 1 blocked | 1 blocked |
| Hidden floor and shadow | 2 uncertain | 2 uncertain |
| 85, 90 and 95 cm openings | 3 uncertain | 3 uncertain |

On held-out mobile images the model improved floor IoU by 27.21 percentage points over the position prior. On the stylised synthetic camera pairs it removed all complete observed routes. A zero observed width here means no supported route through the full frame. It does not establish a physical width of zero. Strong image scores alone therefore do not justify making the strict mask mandatory. The previous depth tool estimates isolated widths and has no equivalent pixel target. Metric comparison needs measured scenes.

### Change-only support

For a second experiment, add `--change-only` alongside `--model datasets/model/best.pt` on the calibrated commands. It compares floor support in the original empty image and the current frame, withholding newly lost support. Existing geometric contacts, unknowns and margin checks are still enforced. An area the model never recognised as floor gets no extra protection from this check.

[The second run](ai/change-review.json) preserved the original decisions on all eight synthetic pairs, including both open routes. The 40-frame replay recovered after both interruptions. A simulated live run showed 38 assessments in eight seconds. This is a development comparison made after observing the strict-mask failures. It shows no improvement in field accuracy. Geometry alone remains the default pending real tests.
