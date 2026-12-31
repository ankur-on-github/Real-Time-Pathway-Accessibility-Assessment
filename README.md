# Real-Time Pathway Accessibility Assessment Using Monocular Vision-Based Gap Estimation and Obstacle Analysis

**Computer Vision · VIT Chennai · Project Report**

[Start here](AGENTS.md) · [Antigravity handoff and code index](docs/ANTIGRAVITY_HANDOFF.md)

Ankur Yadav and Rishav Kumar

**[Contributing](CONTRIBUTING.md) · [Code of conduct](CODE_OF_CONDUCT.md) · [Open an issue](https://github.com/ankur-on-github/Real-Time-Pathway-Accessibility-Assessment/issues/new/choose)**

**[Open the project planner](docs/roadmap.md)** · [Next session](docs/roadmap.md#next-session) · [Field tests](docs/roadmap.md#field-tests) · [Session log](docs/roadmap.md#session-log)

[Setup and first run](#setup-and-first-run) · Double-click **Open Pathway.cmd** for the [desktop launcher](docs/m20/README.md), or use `python main.py` for the authenticated simulation.

Run `python main.py walkthrough --width 70 --margin 10` for a 35-second offline presentation. The output stays under results. Add `--review` for a [53-second classroom walkthrough](docs/m21/README.md) including outdoor results, transfer limitations and Android verification.

[Read the development report](docs/development-report.md) · Physical trials remain pending.

[Dataset and AI workflow](docs/datasets.md) · Double-click **Open AI Image or Video.cmd** with the local trained checkpoint to inspect predicted free space and obstacle regions. This tool does not measure distances.

[Proposed M17 through M21](docs/roadmap.md#proposed-release-plan) | [Security module options](docs/security-options.md) | [Secure live mode](#secure-live-mode)

[M17 visual classification](docs/m17/README.md) · Training-video selection improved the Mobile comparison, but scene transfer failed. Offline only.

[M16 outdoor comparison](docs/m16/report.md) · [Methods and limitations](docs/m16/README.md) · Experimental visual classifications did not generalise to the test videos.

[M15 camera geometry](docs/m15/report.md) · [Reproduction steps](docs/m15/README.md) · Experimental scale and stereo results.

[M14 width results](docs/m14/report.md) · [Reproduction steps](docs/m14/README.md) · The image methods remain experimental.

[M13 comparison](docs/m13/comparison.md) · [Reproduction steps](docs/m13/README.md) · Run `python main.py evidence --published` for a model-free summary. These offline results do not validate physical passage.

## Overview

Our first goal is to help a wheelchair user assess whether there is enough room to get through a pathway. The prototype converts a calibrated empty/current image pair into a ground map and tests it for a continuous route. Route validation uses simulated scenes. The optional segmentation model was evaluated on real mobile frames. A single uncalibrated photo still produces opening estimates only.

## Team progress

- **What we reused.** WalkSafe uses Apple's Depth Pro to estimate how far away things are in a photo. We adapted that part and kept WalkSafe's original gap detector for comparison.
- **What we added.** The photo tool looks for two visible edges across several horizontal strips. It estimates the width between them, draws the measurement and flags uncertain estimates. A separate manual tool uses a measured rectangle on the ground as a reference.
- **What we tested.** On two street photos, the RTX 4060 Laptop GPU took about one second per photo after startup. The bus photo produced estimates of 19 cm and 146 cm. The wider estimate was uncertain. The other photo had no reliable pair of edges. Neither scene had a known width, so these tests checked operation and speed only.
- **What comes next.** Physical scale validation, fixed-camera trials and independent evaluation remain pending.

## Calibrate the ground plane

**[M5.2 field guide](docs/field-check.md)** · Use **Open Scale Check.cmd** after calibration to compare six tape measurements against the overhead view.

Open **Open Calibration.cmd** on the configured Windows computer. Choose **Example** to see a synthetic 200 × 300 cm rectangle and five red check points. For a new environment install the packages in `requirements.txt` and use Python with Tkinter. Calibration runs without Depth Pro.

1. Fix the camera looking down a level path. Keep the near edge at the bottom. Mark a physical rectangle on the ground and measure its width and length in centimetres.
2. Choose **Open photo** and click far left, far right, near right, then near left. Use **Undo** for a misplaced corner.
3. Enter a setup ID, width, length and centimetres per pixel. Choose **Generate**. The overhead view starts at the entrance, so the vertical direction reverses while left and right stay fixed.
4. For another image from the same unchanged camera, open the photo and choose **Use saved setup**. Select the saved JSON. A resolution change is rejected. Camera movement, cropping, rotation or zoom can invalidate calibration even at the same resolution. Recalibrate after any of these changes.

Each export creates a new `results/calibration-…/` folder. Use `overhead.png` for measurements, `comparison.png` for the labelled preview and `setup.json` to repeat the mapping. Pixel (0, 0) is the near left corner. The output includes the origin and every full pixel step inside the measured extent. A 200 cm span at 1 cm per pixel therefore has 201 sample positions. The preview scales the image to fit the screen.

For a command-line example run `python calibrate.py --demo`. Reuse a calibration with `python calibrate.py --photo frame.png --setup setup.json`, using the actual paths. This is a ground-plane transform. Lens distortion, elevated objects and real-world measurement error still need separate checks.

## M9 · Comparative evaluation

[Field protocol](docs/trial-protocol.md) · [Blank manifest for 18 independent layouts](docs/trial-manifest.csv). Keep filled copies in the ignored results folder. No held-out measurements have been collected.

[Development comparison](docs/development/comparison.md) · [Raw synthetic observations](docs/development/observations.csv). Regenerate the grids, plots and score table in a new results folder.

Run `python compare.py` for ten development scenes. Eight come from simulated camera pairs and two staggered cases use hand-built grids. Each method sees exactly the same map. Run `python compare.py --manifest results/trials.csv` only for independently labelled cases. Grid paths are relative to the manifest. Leave a missing grid blank and record a reason. The software rejects mixed settings and duplicate IDs. Width comparisons require separately matched gaps. Review the protocol before collecting data.

## M8.3 · Measure live processing

[Timing results and limitations](docs/benchmark.md)

Run `python live.py --simulate --benchmark` for a paced synthetic scene with a moving box. Use `python live.py --private --benchmark` for a camera diagnostic or add `--benchmark` to the calibrated command below. The timer starts after the first displayed result. Let the window run for 60 more seconds without resetting the camera. The diagnostic computes the complete preview but displays a private status panel. It uses temporary geometry and cannot establish physical accuracy.

The local `results/benchmark-…/` folder contains a summary and per-frame timings for fresh displayed results. Delay runs from the return of the camera read through the GUI event pump. It excludes sensor exposure, driver buffering and monitor scanout. A queued input may be replaced by a newer frame. Throughput counts displayed assessments, excluding repeated redraws. The target requires at least two per second over 60 seconds and a 95th percentile under 1,000 ms. The implementation also fails the target if a completed assessment expires.

## M8.2 · Live fixed camera

Double-click **Open Live Camera.cmd** for a webcam diagnostic. This exercises the route pipeline with temporary geometry and suppresses all clearance advice. No frames are written to disk. Press Q to close and R to reconnect and recheck alignment.

- For a measured setup [pair the inputs](#secure-live-mode) first, then run `python live.py --setup setup.json --empty empty.png`. Keep the fixed camera, crop and resolution unchanged. Use `--camera 1` during pairing to select a second device.
- To calibrate in memory, run `python live.py --ground 180 300` using your actual rectangle width and length in cm. Press C on an empty view. Click far left, far right, near right and near left, then Enter. C restarts selection. Recalibration reuses the specified dimensions. Do not include obstacles in the reference.
- The newest frame replaces older waiting frames. A stale view or result expires after one second. Camera movement, missing landmarks or a changed resolution pause the display. Temporary landmark loss requires three consecutive alignment matches to resume. For a camera shift or stale input, restore the original view and press R. Re-pair saved calibrations after changes. Alignment relies on distributed background features and can fail in both directions. Do not use this prototype for navigation.

## M8.1 · Replay a recorded video

Double-click **Open Video Demo.cmd** on Windows or run `python replay.py --demo`. The demo records a 10-second synthetic clip at 4 frames per second and then decodes it. A box moves in from the side, blocks the route and moves away. The camera goes dark for one second before the view recovers. During replay the demo deliberately drops frame 5 after decoding. Replaying the saved source directly skips this fault injection.

For your own constant-rate recording, use a matching empty reference and calibration from the same fixed camera, resolution, zoom and crop.

```powershell
python replay.py --video walk.mp4 --empty empty.png --setup setup.json --width 70 --margin 10 --cell 5
```

Open the new `results/replay-…/` folder. The annotated `review.mp4` uses the source's nominal frame rate. [Example transition log](docs/m8-1-transitions.csv).

- `frames.csv` records each output slot, playback time, source index and timestamp when available, decision, reason, widths and route visibility. Processing time includes assessment, rendering and submitting the frame to the encoder. It excludes decoding and final encoder flush.
- `transitions.csv` records the initial decision and every change in status or cause. Each event also has a numbered PNG. `run.json` and `setup.json` preserve the settings.
- A blank, severely clipped or mismatched frame replaces the previous view with an uncertain panel. Missing timestamp slots and stalled timestamps after the clock starts also clear the route. An early decoder stop before the reported frame count writes a warning frame and reports a partial run. Gaps over ten seconds stop the replay.

This is offline processing. Timestamp checks depend on the recording and decoder. With no usable timestamps, replay follows frame order and cannot identify every missing or duplicated frame. A frozen picture with advancing timestamps, partial lens coverage or camera movement can go undetected. Physical validation remains pending.

## M7.3 · Check borderline openings

Run `python map_ground.py --limits` for nominal 85, 90 and 95 cm openings. Run `python map_ground.py --demo` for the five original layouts. Both commands use a 70 cm chair plus 10 cm on each side by default. See [all 16 simulated results](docs/m7-3-simulated.csv).

![An exact 90 cm fit is uncertain on a 5 cm grid](docs/m7-3-limit.png)

The lower estimate subtracts the width allowance from the widest observed route, down to zero. The upper estimate treats hidden ground as open and adds the allowance. If even that map has no connected passage, the upper estimate stays zero. Only the observed route can appear on screen.

- **Passable** when the lower estimate exceeds the request.
- **Blocked** when the upper estimate falls short.
- **Uncertain** when the range touches or spans the request. Both overlays omit the route and bottleneck.

**Provisional simulation rule.** The original five scenes differed by up to 1 cm between grids. In the three extra scenes, the largest deviation from the nominal opening was 1 cm on the fine grid and 5 cm on the coarse grid. The camera workflow therefore uses one cell with a 1 cm minimum. This is a development heuristic, not a statistical confidence interval or a validated field bound. Revisit it after M5.2 and the obstacle checks.

Use `--extra-error 4` to add 4 cm once to the total width allowance. The requested side margins stay unchanged. Manual grids retain exact comparisons by default. The preview, `assessment.json` and `summary.csv` report the range and reason. The exports also separate the grid and extra error terms.

## M7.2 · See the route in both views

Run `python map_ground.py --demo` and open `examples.png` in the new `results/mapping-…/` folder. Each scene has a `comparison.png` showing the decision, reason, clearance and individual openings. The camera entrance is at the bottom and the overhead entrance is at the top.

![Simulated route beside a box with 120 cm available and 90 cm required](docs/m7-2-edge.png)

The green line follows the centre of a passable route. The gold marker shows one point of minimum clearance. When several points tie, the display favours a row with more obstacle or boundary cells, then one near the middle of the path. Blocked and uncertain scenes omit both marks. The dashed line shows the sampled cross-section, which may differ from the tightest point.

Inspect `camera-overlay.png` at the original camera resolution and `overhead-overlay.png` for the enlarged grid. The saved `assessment.json` includes camera pixel coordinates, the reason and all gaps at the sampled section. These simulations check the projection only. Real-world scale validation is pending.

## M7.1 · Check a route from a camera pair

Open **Open Ground Map.cmd** and enter the wheelchair width and the extra clearance on each side. Select **Yes** to run the simulations. To repeat from the command line, run `python map_ground.py --demo --width 70 --margin 10`. The same options apply to the fixed-camera command below.

The route checker receives the complete grid at its original scale. Each run saves `assessment.json` with the inputs, decision, largest confirmed continuous width, minimum row total and route coordinates. Coordinates are [x, y] in centimetres from the entrance's left corner, with y increasing toward the exit. Only passable examples include a route and a bottleneck. A blocked result rules out passage even if unseen ground is open. Unseen ground, measurement error or both can make the result uncertain. All outputs remain experimental pending M5.2 and field checks.

The demo writes `summary.csv` across both grid resolutions. See the [ten simulated results](docs/m7-1-simulated.csv) for the 90 cm requirement. The centre box has two 60 cm gaps at its front edge on the 1 cm grid. Because the map treats unseen ground behind it conservatively, the widest confirmed route is only 56 cm. Even the minimum row total of 111 cm would incorrectly suggest passage if used alone.

## M6 · Map obstacles and measure gaps

Double-click **Open Ground Map.cmd** and select **Yes** for five simulated scenes or **No** for a saved calibration and a pair of matching photographs. The empty reference and current scene must come from the same fixed camera at the calibrated resolution, crop and zoom. The tool checks dimensions only. A shifted camera requires a new calibration and reference.

```powershell
python map_ground.py --demo
python map_ground.py --setup setup.json --empty empty.png --current current.png --cell 5
```

Use the actual paths. Cell size is in centimetres. Choose a multiple of the calibration scale that divides the path length. A partial strip at the right edge is excluded and reported in centimetres. By default the measured rectangle defines the path. Optional command-line flags `--pathway path.png` and `--visible visible.png` take aligned binary images at camera resolution. White means inside the path or visible. Black means outside the path or hidden respectively.

Look under `results/mapping-…/`. Each run saves the setup, a labelled comparison, evidence and grid images, `grid.npy` and `sections.json`. Read the maps from the top entrance to the bottom exit. Green cells are provisionally free (0), dark cells are contact estimates or boundaries (1), and amber cells are unknown (2). The dashed line on the overlays marks one sample cross-section. Each row in the JSON lists the start distance from the entrance, spans measured from the left, their widths, the largest gap and the sum.

The algorithm compensates for moderate exposure changes and searches for colour changes relative to the empty image. It estimates a narrow contact band from the nearest edge of each connected change. The rest of the changed region stays unknown. A cell counts as free only if every sampled point is free. Brightness-only shadows can reduce observed space. Low-contrast objects can go undetected, coloured shadows can look like objects, and merged or overhanging objects can have misleading edges. The route decision inherits these limitations.

The demo repeats each layout with 5 cm and 1 cm cells. On the 180 cm synthetic path the edge box leaves 120 cm at both scales. For the centred box, the left gap is 55 cm at 5 cm resolution and 60 cm at 1 cm resolution. The right gap is 60 cm in both. The shadow and hidden patch remain unknown. Physical measurements are pending.

## Try the wheelchair route demo

Double-click **Open Route Demo.cmd** in the configured Windows project, or run `python route_demo.py` with NumPy, OpenCV and Tkinter installed. The demo works offline without a depth model. Keep the example width of 70 cm and 10 cm on each side to test a 90 cm requirement. These are adjustable examples.

Choose a layout or draw obstacles and hidden cells. Each square represents 10 cm on level ground. The minimum row total adds separate gaps together. The route check instead searches from the top to the bottom while preserving clearance around the whole circular footprint.

| Layout | Minimum row total | Result for 90 cm |
| --- | ---: | --- |
| Obstacle at edge | 120 cm | Passable |
| Obstacle in centre | 120 cm | Blocked |
| Staggered obstacles | 100 cm | Blocked |
| Hidden ground | 60 cm visible | Uncertain |

The demo works with known dimensions. A real wheelchair also has length, turning limits and surface constraints. Never use the demo as a safety decision.

For example, a 90 cm clearance requirement could fit through a single 120 cm opening. Two separate 60 cm openings would be too narrow. Even the wider opening only tells us about one section of the path.

## Estimate openings in a photograph

On the configured Windows computer, double-click **Open Photo Tool.cmd**, choose a JPEG, PNG or WebP, and wait for the numbered overlay. Toggle **Show depth map** to inspect what the model saw. Each run saves an annotated photo, a depth visualisation and a JSON report under a new local `results/photo-…` directory. Keep these files private if the scene contains people.

For a fresh installation, use Python with Tkinter and a virtual environment. Run these commands in the repository root.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-depth.txt
.\.venv\Scripts\python.exe photo_gaps.py
```

For batch processing, append one or more image paths to the last command. The model loader uses a local DepthPro snapshot inside the virtual environment when present. Otherwise it downloads [Apple Depth Pro](https://huggingface.co/apple/DepthPro-hf/tree/de816c8ce7168afcb231f96d501d72b869d0beda) on first use (about 1.9 GB). Inference runs locally on CPU or a supported CUDA installation. No photo upload to a server is required.

The photo tool displays the device and elapsed time after each analysis. The first photo includes model startup. Keep the window open to reuse the model. CUDA inference uses half precision with full-precision depth postprocessing. CPU inference uses full precision.

For the tested Windows x64 Python 3.15 environment with an RTX 4060 Laptop GPU, install these CUDA builds after installing the depth requirements. A CPU-only PyTorch build cannot use the GPU.

```powershell
.\.venv\Scripts\python.exe -m pip install --index-url https://download.pytorch.org/whl/cu126 torch==2.14.1+cu126 torchvision==0.29.1+cu126
```

### Interpreting the numbers

Aim straight down the path with both obstacles visible from the middle to three quarters of the way down the photo. The original WalkSafe percentile detector remains available in the depth baseline below. The photo tool instead pairs a depth increase with a depth decrease across six horizontal bands. It discards spans touching the frame and estimates lateral width as pixel span times nearer boundary depth divided by the model's estimated focal length in pixels. This projects both endpoints onto a common plane. Only compare edges at approximately the same distance from the camera.

The detector looks for a 7% depth change over approximately 1% of the image width, at least 50 pixels between edges and 5% contrast inside the gap. Amber indicates a detection in only two consecutive bands or an edge depth difference over 25%. These are heuristic thresholds. Check the overlay even for unflagged results. A candidate can reflect open ground, shadows or perspective instead of two object boundaries. No detection means insufficient evidence. The tool cannot certify a wheelchair route. Check known widths with a tape measure before drawing conclusions.

The original [WalkSafe depth pipeline](https://github.com/shahalam22/WalkSafe/blob/5c33a15e34af270545024089b1b73beee2c22cb1/pipeline/depth.py) is adapted in `src/walksafe/depth.py` with package imports, lazy depth-only model loading and optional focal length output. The model loader adapts upstream `models.py`. The new edge pairing and projection are in `src/photo_analysis.py`. This optional depth estimate is separate from the calibrated live camera path. Field validation remains pending.

## Try a manual measurement

Run `python measure.py` with Python and Tkinter. In the demo, click the four white corners clockwise from the top left, then the two cyan dots from left to right. The synthetic gap is 120 cm. Use **Undo** to correct a click or **New gap** to keep the same calibration.

1. Mark a rectangle on level ground with its length along the pathway. Measure its width and length in centimetres. Include the entire test area inside it.
2. Photograph the rectangle and obstacles from a fixed angle with all corners visible. Choose **Open PNG** and enter the two measured dimensions. Use a frame with minimal lens distortion.
3. Click far left, far right, near right and near left. Mark the two facing obstacle edges where they meet the ground at the same distance along the pathway.
4. Read **Across** for the lateral separation. **Ground distance** is the straight line between clicks. If **Depth difference** is appreciable, the points are staggered. Re-mark them on the same cross-section before interpreting the gap.
5. Check the reading against an independent tape measurement. Repeat at several depths and record the absolute errors. Do not infer a safe wheelchair route from one section. A route also needs continuous clearance and room to manoeuvre.

The demo uses synthetic geometry. The tests in `python -m unittest discover` check the mapping and invalid inputs. Real-world accuracy remains unknown.

## WalkSafe depth baseline

The manual tool uses independent geometry. A separate comparison tool uses [WalkSafe by shahalam22](https://github.com/shahalam22/WalkSafe/tree/5c33a15e34af270545024089b1b73beee2c22cb1). The file `src/walksafe/gaps.py` comes from upstream `pipeline/gaps.py` with only the configuration import changed to a relative import. The gap and colour settings in `src/walksafe/__init__.py` come from upstream `config.py`. The authorisation reported by the project team does not establish a general licence for downstream users.

From the repository root in PowerShell, use the project virtual environment with NumPy installed.

```powershell
.\.venv\Scripts\python.exe depth_gaps.py
.\.venv\Scripts\python.exe depth_gaps.py data/images/depth.npy --clearance-cm 90
.\.venv\Scripts\python.exe -m unittest discover
```

The first command generates two synthetic examples. For the second, provide your own 2D array of positive metric depths in metres. Ordinary photographs need a separate depth estimation step. No model weights are included.

The detector uses relative depth in the lower image and a default horizontal field of view of 70 degrees. It assumes the median depth in an opening represents the plane where the width should be measured. Visible background behind an obstacle can make that estimate too large. The wrapper rejects invalid maps and ambiguous full-frame detections. Compare against tape measurements before interpreting estimates. A width comparison alone cannot confirm wheelchair access.

## Problem and motivation

A parked motorcycle can leave 120 cm of free space in two different arrangements.

| Position | Open gaps | Total free width | Can a 90 cm object clear this section? |
| --- | --- | --- | --- |
| Along the edge | 120 cm | 120 cm | Yes |
| In the centre | 60 cm on each side | 120 cm | No |

Even a sufficiently wide gap at every section may be inaccessible if successive gaps do not connect. A route assessment must account for where the openings are and whether an object can move between them.

## Objectives

- Measure each opening in centimetres and estimate the widest continuous passage.
- Check a requested clearance and identify the bottleneck along a feasible route.
- Compare route decisions with a baseline that sums free widths at each section.

## Proposed methodology and novelty

Four measured ground points will define a scaled overhead view of a level pathway. Comparing each frame with an empty reference will help locate obstacles. A grid will distinguish free, blocked and unseen ground.

For a 90 cm clearance, a route centre must stay at least 45 cm from obstacles and pathway edges. Breadth-first search will test connectivity after applying that margin. Repeating the search at different widths will estimate the widest passage.

The proposed contribution is to assess how obstacle placement changes **connected, usable width** over time. The display will flag uncertainty when visibility is insufficient. See the [methodology](docs/methodology.md) for assumptions and evaluation plans.

## Fixed-camera architecture

```mermaid
flowchart TD
    A[Measured ground points] --> B[Ground plane calibration]
    B --> C[Scaled overhead views]
    D[Camera frames and empty reference] --> C
    C --> E[Obstacle and visibility masks]
    E --> F[Occupancy grid]
    F --> G[Individual gaps and total width baseline]
    F --> H[Clearance margins and route search]
    I[Requested width] --> H
    H --> J[Route and bottleneck estimate]
    G --> K[Display and comparison]
    J --> K
```

## Technology and repository structure

Python provides the application and search logic. OpenCV and NumPy process frames and grids. Pillow renders the review panels.

```text
main.py              Prototype launcher
photo_gaps.py        Automatic photo analysis and local image picker
measure.py           Manual PNG measurement and synthetic demo
config/settings.py   Example clearance in centimetres
src/                 Calibration, perspective transform, obstacle detection,
                     occupancy grid, gap estimation, path assessment, visualisation
data/images/         Local still images
data/videos/         Local recordings
docs/                Methodology and development roadmap
notebooks/           Exploratory work
results/             Local generated outputs
tests/               Automated checks for geometry, photos and routes
requirements.txt     Core numerical and vision dependencies
CONTRIBUTING.md      Contribution and review standards
```

## Setup and first run

Use Python 3.10 or newer with Tkinter. The clean Windows review used Python 3.15.2, NumPy 2.5.5, OpenCV 4.14.0.94 and Pillow 13.0.0. Check out the `main` branch and open PowerShell at its root.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
.\.venv\Scripts\python.exe -m unittest discover
```

Use `.venv/bin/python` on Linux and macOS. The default command opens the authenticated simulation. Use `python main.py demo` to generate an offline replay MP4. It requires no webcam, downloads or weights after installation. The fixed-camera path runs on CPU. The separate uncalibrated photo experiment uses `requirements-depth.txt`, optional CUDA and model weights.

Use `python main.py calibration` for the calibration example, `scenes` or `limits` for paired images, `simulate` for the moving obstacle, `compare` for the development report, and `live` to open the webcam. Pass options after a mode, for example `python main.py simulate --benchmark`.

## Potential applications

Possible studies include campus walkways, warehouse aisles and vehicle access lanes. The proposed width model assumes a level surface and a circular footprint. Turning limits and overhead clearance would require additional modelling.

## Development roadmap

The [project planner](docs/roadmap.md) tracks milestones, dependencies, completion checks and the final demonstration. Use its [session log](docs/roadmap.md#session-log) to pick up the next task.

## Team and contributions

Anyone can pick up a ready task. Check open issues and pull requests first, then share the task ID, scope and working branch. Credit collaborators for code, measurements, testing, analysis, documentation and review. See the [contribution guide](CONTRIBUTING.md) for the workflow and the [code of conduct](CODE_OF_CONDUCT.md) for community expectations.

## Secure live mode

[Connect an Android phone](docs/android.md) as a paired, read-only display. Generate its Termux receiver with `python main.py phone-kit`. The laptop keeps all camera images local.

Every live or simulated camera assessment requires an approved configuration, mutual TLS, a fresh signed decision matching the preview, and a successful audit write. The footer shows verification status. Press **Q** to exit and check the signed audit checkpoint.

For the classroom demo, run **Open Secure Demo.cmd**. The equivalent commands are

```powershell
python main.py simulate
python main.py verify --simulate
```

The built-in simulation creates its own pairing under `.pathway-simulation` in your home folder on first use. Webcam diagnostics use `.pathway-diagnostic`. Diagnostics suppress guidance until you explicitly approve the session calibration with Enter. The saved calibration path requires prior pairing. Use a fresh private folder outside the repository for each configuration.

```powershell
python main.py pair --setup setup.json --empty empty.png --width 70 --margin 10 --folder "$HOME/paired-camera"
python main.py live --setup setup.json --empty empty.png --folder "$HOME/paired-camera"
python main.py verify --folder "$HOME/paired-camera"
```

If using a trained checkpoint, supply `--model datasets/model/best.pt` at pairing and launch. For a custom synthetic profile, pair with `--simulate` and use `main.py simulate` with the same folder. Never approve unfamiliar inputs. To run without a window, add `--headless --seconds 10`.

The full viewer uses two local TLS endpoints in one process. The compact `secure_live.py run` viewer uses two processes. Only signed status metadata crosses the connection, including a preview digest in the full viewer. Keys and checkpoints rely on OS permissions. Full control of the pairing directory permits trust replacement or rollback. Audit statuses are plaintext. Offline analysis, replay and training are separate research tools. Verification cannot establish physical safety.
