# Pathway accessibility | Antigravity engineering handoff

Snapshot prepared 31 December 2026 on Windows. Read the first three chapters before taking action.
This document describes one existing checkout of Real-Time-Pathway-Accessibility-Assessment.
It is a handoff from the prior assistant and the project team. It grants no new account, publication or device permissions.
The repository is public. It intentionally excludes personal chat history, local identifiers and private files.

## 01 Resume in place

**Starting state** — Integrated software on `main`, after the merge at `ed71554012f7f0c4f6741b1410e6bbb215a44eef`.
The handoff branch is `docs/antigravity-handoff`, based on main. Keep this branch available until its documents have been reviewed and merged. Switching to an older main hides the tracked handoff files. Never reset the checkout to the snapshot.
Before editing, compare the current [planner](roadmap.md#next-session), the request in the active conversation and the relevant code.
If the planner changes after this snapshot, use the newer evidence and append a dated entry rather than overwriting history.

**Next milestone** — M21.3. Field results and the remaining faculty-specific submissions are open.
**Explicit hold** — M5.2 remains pending. Do not replace it with a synthetic measurement or start a field session unprompted.
**Do not redo** — The repo is already public, the code has been merged, the phone was tested, and the desktop and demonstration exist.
**Decision** — The fixed-camera algorithm handles live guidance under research assumptions. The learned frame classifier stays offline.
**Boundary** — No study here demonstrates safe independent wheelchair navigation.
**What the user asked at transition** — Transfer the entire project to a separate local Antigravity project without touching other workspaces.
A handoff is not a request to launch training, pair another phone, rewrite the application or submit the assignment.

### Find the right chapter

| Need | Read first |
|---|---|
| Start a session or decide what remains | 01 to 03 |
| Explain the work to a teammate | 04 and 05 |
| Reproduce the local setup | 06 to 08 |
| Diagnose a geometry or vision result | 09 to 12 |
| Understand the experiments | 13 to 16 |
| Work on authenticated guidance or Android | 17 to 19 |
| Collect physical evidence when authorised | 20 and 21 |
| Prepare assignments and releases | 22 to 24 |
| Locate code, flags and dependencies | 25 |
| Find a focused regression test | 26 |
| Locate public result fields and reading material | 27 and 28 |
| Trace past revisions and return to live priorities | 29 and 30 |

Read selectively. Search for an exact filename, class, function, CLI option, exception or test name.
Do not load the whole file into every prompt. The detailed sections are a reference.
The file paths in backticks are relative to the repository root unless stated otherwise.
Markdown links in this document are relative to the docs folder.

## 02 First five minutes

1. Confirm the Antigravity project selector says Real-Time-Pathway-Accessibility-Assessment.
2. Verify the root contains `main.py`, `src/path_assessment.py`, `docs/roadmap.md`, `tests/` and `.git`.
3. Confirm this is the intended local checkout. Do not create a second repository.
4. Check for unsaved teammate work, untracked files, staged changes and an active merge.
5. Check upstream before selecting a branch. The original feature branches are historical.
6. Read the planner's next-session entry, the open milestone and the most recent session log rows.
7. Use the existing project environment. Check installed optional modules only for the task at hand.
8. If a status-only handoff was requested, report the state and stop before changing code.
9. For a scoped implementation, follow the contribution guide and retain current ownership.
10. Keep the human informed of findings, decisions and actual tests. Do not promise future background work.

```powershell
git rev-parse --show-toplevel
git status -sb
git branch --show-current
git log -5 --oneline
git remote get-url origin
git rev-parse HEAD
git ls-remote origin refs/heads/main
Get-Content docs/roadmap.md -Tail 18
```

A failure to reach GitHub does not mean local commits disappeared.
If upstream moved, fetch before reconciling rather than using a forced reset.
A different current branch can be legitimate work in progress. Do not discard it.
The repository is [public on GitHub](https://github.com/ankur-on-github/Real-Time-Pathway-Accessibility-Assessment).
The reference point is [the integration merge](https://github.com/ankur-on-github/Real-Time-Pathway-Accessibility-Assessment/commit/ed71554012f7f0c4f6741b1410e6bbb215a44eef).

## 03 What to do when the user returns

### If the user asks what is left

Report the following as separate categories.

- Ready for a controlled classroom demo — authenticated simulated vision, connected route search, desktop launcher, audit verification and paired Android display.
- Demonstrated on datasets — segmentation, depth and image classification studies with their own metrics and limitations.
- Still awaiting measurements — M5.2, contact and drift checks, fixed calibrated camera retest and independent route evaluation.
- Still awaiting the presenter — M12.8 face-visible recording, video link, PDF verification and Teams receipt.
- Still awaiting instructions — any new cryptography course deliverable. The user explicitly rejected importing the AI rubric automatically.
- Still open on the planner — final M10 evidence, M21.3, and any newer tasks introduced after the snapshot.

### If the user says continue

Identify the first unblocked item in the latest plan. Development through M21.2 has been completed.
Do not relabel old tasks as new milestones to create activity.
If only field or personal inputs are missing, identify the exact missing material and do preparatory checks that do not alter the evidence.
Do not invent a paper, field result, teammate contribution, video URL or submission receipt.
If the user requests a new capability, preserve the live constraints in chapters 09 through 12 and 17 through 19.
If the request is a simple explanation, answer it directly. Do not make changes just because the user asks why.

### If the teammate sends measurements

Keep received photos and readings out of Git.
Check whether the six independent spans, setup, unchanged camera evidence, and units are all available.
If only obstacle gaps are supplied, retain them separately. A measured gap alone does not complete the transformation check.
Use the physical workflow in chapter 20 only after the owner releases the hold.
If the owner has not released the hold, inventory supplied material privately and leave status unchanged.

### If the user asks to demo the application immediately

Start the simulation without opening the webcam or phone listener.
Show the 90 cm requirement, the movement of the box and the disappearing route.
Close the viewer with Q. Run the audit check for the same profile.
Use the prerecorded walkthrough as backup, never as a live trial.
Explain the physical measurement limitation in the demo itself.

## 04 Working agreements and privacy

- Communicate in plain English. Use concise WhatsApp-style Hinglish for a teammate only when requested.
- Keep AI prompts and engineering documentation in English.
- The team shares work based on availability. No permanent division of labour was agreed.
- The teammate was asked to handle physical capture because their location made it practical. No completion report is on file.
- The owner values proactive implementation within an agreed scope, including tests against actual data.
- Prefer the RTX GPU for supported neural inference. Geometry, GUI, decoding and much of the numerical evaluation are CPU work.
- Report elapsed time and scope accurately. A kernel benchmark is not an end-to-end latency measurement.
- Never infer available assistant credits. Do not claim background execution or access to another conversation.
- Use [CONTRIBUTING.md](../CONTRIBUTING.md) and the [code of conduct](../CODE_OF_CONDUCT.md).
- The team prefers a separate branch for a coherent change, focused commits, push after the tested step, and an independent review.
- The historical direct integration into main was explicitly requested. Future work should follow normal review practice.
- Preserve true authorship. Never backdate, split for appearance, impersonate a contributor or make an empty contribution.
- Do not disclose personal network addresses, device names, university registration numbers, phone identifiers, account information, or private recording links.
- Use the repository's existing public credits. Personal details in private academic templates stay out of tracked files.
- Do not inspect other local projects to fill in a missing detail. This handoff is bounded by the one selected repository.
- Never add raw datasets, private photos, checkpoints, private keys, pairing folders, personal presentations or device-specific receiver bundles.
- Keep any filled field manifest in ignored local storage. The published CSV is deliberately blank.
- Check that diagnostic outputs and screenshots do not include personal folders, Wi-Fi details or unrelated desktop windows.
- The existing public files contain sample IPs and default values. Do not substitute the actual workstation configuration.
- The project once used wireless Android debugging for user-approved setup. No ADB code or access is required for ordinary demonstrations.
- Never assume the user wants a message sent to an outside recipient. A drafted message and a sent message are different deliverables.

## 05 Product and research intent

The core question is whether a wheelchair-sized circular footprint can move continuously across the observed rectangular ground.
The device watches a fixed view, the operator supplies scale, and a separately captured empty reference defines the background.
The route must fit at every position, not just at a single horizontal slice.
The operator can change chair width and side clearance through an approved profile.
The default example uses 70 cm width and 10 cm on each side. The required diameter is 90 cm.
A 180 cm corridor with a 60 cm object against one side has one nominal 120 cm opening.
The same object in the centre creates two nominal 60 cm gaps. Adding them overstates what the footprint can use.
The reported grid measurements can differ from ideal geometry due to rasterisation and unknown cells. Use actual output numbers in a demo.
A staggered layout can have wide gaps on individual rows yet fail to connect them through space.
The camera image says where the evidence came from. The overhead map explains the metric interpretation.
A smartphone is a read-only display for an authenticated result. It is not a motor controller.
The project has no steering, braking, obstacle avoidance actuator, GPS navigation or guarantee of reachability beyond the observed area.
Additional vehicle profiles, bikes, orientation-aware turns and transport functions were discussed only as future ideas.
A different vehicle changes the footprint and motion model. A wider number alone does not model a bicycle or powered chair.

## 06 Environment and locations

The machine at transfer uses Windows, PowerShell and a project-local virtual environment.
Use a terminal opened at this repository. Translate paths to the appropriate shell on another machine.
The existing checkout lives under the owner's Projects folder. The absolute machine path belongs in local UI settings only.
Always quote paths with spaces. Avoid replacing a working environment or altering global Python.
The verified environment has Python 3.15.2, OpenCV 4.14.0, NumPy 2.5.5, Pillow 13.0.0, cryptography 51.0.1 and PyTorch 2.14.1+cu126.
CUDA reported available on the original laptop. GPU studies used an RTX 4060 Laptop GPU.
These are observations, not mandatory minimum versions. Consult dependency files for the supported ranges.
The separate clean Windows build used NumPy 2.6.0. Do not report both environments as identical.

| Location | Role | Treatment |
|---|---|---|
| `.venv/` | Project interpreter, optional local model assets | Keep local |
| `requirements.txt` | Core replay, GUI and security dependencies | Versioned |
| `requirements-ai.txt` | Optional acquisition and learning | Versioned |
| `requirements-depth.txt` | Optional standalone image depth | Versioned |
| `datasets/mobile/` | Original Mobile images, metadata and annotations | Ignore |
| `datasets/prepared/` | Aligned RGB, targets, names and video IDs | Ignore |
| `datasets/model/best.pt` | M11 learned checkpoint | Ignore and preserve |
| `datasets/seoul/` | Survey and sidewalk data | Ignore |
| `datasets/middlebury2014/` | Calibrated stereo examples | Ignore |
| `datasets/eth3d/` | Outdoor stereo and depth reference | Ignore |
| `results/M12/lib/` | Optional local PDF tooling on this machine | Ignore |
| `results/M12/run/` | Exploratory run artifacts | Ignore |
| `results/m13/` through `results/m18/` | Experimental outputs and caches | Ignore |
| `results/m17/classifier.npz` | Offline ridge weights and locked recipe | Ignore |
| `results/m19.pyz` | Locally prepared simulation receiver | Ignore |
| `results/Pathway-Classroom.zip` | Existing pre-handoff classroom package | Ignore |
| `docs/` | Reviewed reports, aggregate evidence, protocols | Public |
| `tests/` | Functional and regression checks | Public |
| Home folder `.pathway-simulation/` | Local simulation identities and logs | Never copy into Git |
| Home folder `.pathway-diagnostic/` | Camera diagnostic identity | Local only |
| Home folder `.pathway-secure/` | Default custom pairing location if used | Local only |
| Termux home `.pathway-phone/` | Android identity | Private to phone |

The classroom archive predates this document and the integration merge. Rebuild it from a reviewed revision when packaging new work.
A clean clone has neither the local AI checkpoints nor the device pairing. It can still run the synthetic camera and the core tests.
Do not reinstall GPU packages merely because a standalone depth tool is unavailable. Check which mode the user actually needs.

## 07 Commands for this workstation

Run the following from the repository root in PowerShell. Use one interactive task at a time.
The short-lived PYTHONPATH setting makes the optional PDF tests available in this terminal.

```powershell
$python = ".\.venv\Scripts\python.exe"
& $python --version
& $python -m pip check
$env:PYTHONPATH = (Resolve-Path "results/M12/lib").Path
& $python -m unittest discover
& $python main.py simulate --headless --seconds 4
& $python main.py verify --simulate
```

On a fresh clone skip the PYTHONPATH line if that local library is absent. Optional tests may skip.
The transfer check ran 167 tests successfully and matched the 512 M13 aggregate regression cases.
A fresh four-second simulation at handoff counted 39 assessments and verified 40 audit events including shutdown.
The subsequent history check covered 1,296 events across ten simulation sessions on the transfer workstation.
These totals grow on each launch. Never assert these values as fixed constants in tests.
An observed PyMuPDF warning about typing.ByteString concerns a future Python release. The current full suite passed.
Recheck optional PDF tooling before a future Python upgrade.

### Clean environment if there is genuinely no working venv

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py simulate --headless --seconds 4
.\.venv\Scripts\python.exe -m unittest discover
```

- Tkinter must be available in the Python installation for the desktop window.
- Installing core requirements does not install all GPU, training or PDF dependencies.
- If script activation is blocked, invoking the venv interpreter directly avoids changing execution policy.
- Do not disable certificate validation or modify OS security controls to force a package install.
- Inspect `README.md` before choosing a CUDA wheel. Keep working CUDA and torch versions together.
- For acquisition, verify space, dataset licence and existing files before downloading anything.
- If CUDA appears unavailable, check `torch.cuda.is_available()` and a tiny allocation before rerunning an expensive study.

## 08 User entry points

| Task | Command with the project Python | What it should do |
|---|---|---|
| Desktop | `main.py desktop` | Open the launcher and controls |
| Default | `main.py` | Start authenticated simulated camera |
| Visual smoke test | `main.py simulate --seconds 8` | Display the synthetic route and signed status |
| Performance | `main.py simulate --benchmark` | Run the 60-second scored interval after warm-up |
| Audit | `main.py verify --simulate` | Verify local simulation history |
| Camera diagnostic | `main.py live --private` | Use a real webcam only with permission, suppress diagnostic imagery |
| Offline replay | `main.py demo` | Generate and process a synthetic clip with interruptions |
| Fixtures | `main.py scenes` | Generate standard ground-map examples |
| Limits | `main.py limits` | Run near-threshold layouts |
| Geometry | `main.py calibration` | Synthetic calibration demonstration |
| Baseline comparison | `main.py compare` | Generate the development comparison |
| Short presentation | `main.py walkthrough` | Render 35 seconds |
| Extended presentation | `main.py walkthrough --review` | Render 53 seconds with evidence cards |
| Offline study | `main.py visual-study --photo IMAGE` | Requires the local model and AI environment |
| Published M16 | `main.py outdoor-study --published` | Rebuild aggregate report without rerunning neural inference |
| Published M13 | `main.py evidence --published` | Rebuild from tracked records |
| Package Android | `main.py phone-kit --output results/new-receiver.pyz` | Export public trust bundle for current simulation |

Q closes the running viewer. R reconnects and resets the session. The desktop launcher remains until closed.
The live viewer and offline tools are distinct. The viewer requires verification even for simulation.
The webcam diagnostic hides guidance until a reference and calibration are explicitly approved.
Do not conflate a successful simulation with an authenticated physical camera session.

## 09 Camera geometry and coordinate conventions

The fixed-camera system uses a measured plane rather than assuming depth from a single image.
Start with `calibrate.py`, `src/calibration.py` and `src/perspective_transform.py`.
The four image points are far left, far right, near right, near left in that order.
Calibrated width runs across the path. Length runs from near entrance toward far exit.
The origin is near-left. In the overhead display the top row is nearest to the user.
Grid coordinates use row then column. Rendered centimetre coordinates use x then y.
A point at row r and column c becomes x = c times cell pitch and y = r times cell pitch.
The doubled lattice introduces half cells. Never round route coordinates before reprojection.
Camera resolution is stored as width then height, while NumPy shape starts height then width.
A setup records the camera dimensions and corners, rectangle dimensions, centimetres per pixel and orientation.
The input quadrilateral must be convex, ordered and nondegenerate. A wrong order changes the map.
The homography maps ground contact points. Elevated surfaces can be projected to incorrect positions.
A change of crop, zoom, rotation or camera position invalidates previous scale even at identical resolution.
Clicking the four calibration corners again is not an independent accuracy test.
The detailed overhead image can include both boundary samples. Grid cells cover areas using a half-sample offset.
A grid cell needs an integer number of overhead samples.
The length must divide into complete cells. A partial right strip is excluded from the usable width.
For irregular geometry, resurvey the rectangle rather than silently changing the cell size.
See [the scale guide](field-check.md) for field validation and keep each setup with its matching overhead view.

## 10 From pixels to obstacles

Follow `live.Session.process` into `replay.evaluate`, `map_ground.analyse_frame` and `src.obstacle_detection.ground_map`.
Both frames must be aligned RGB uint8 images with the same dimensions.
OpenCV capture supplies BGR. The main camera converts it to RGB. The standalone depth adapter expects BGR.
Do not add a second channel reversal without checking the caller.
The reference should show the unchanged floor without the test obstacle.
A changed wall texture or moving camera can resemble a new obstacle.
Use distributed reference landmarks rather than assuming a successful image read implies registration.

1. Sample intensity at every eighth row and column and estimate modest brightness gain.
2. Use only reference values between 35 and 235 in that gain calculation. Fall back to one when necessary.
3. Clamp the multiplicative gain to the range 0.85 through 1.15.
4. Form floating-point colour deltas and channel ratio spread.
5. A pixel is dark if either frame has channel maximum below 16.
6. Changes of at least 24 or dark pixels are ambiguous.
7. Strong evidence needs difference at least 42, chroma at least 36, ratio spread at least 0.18 and a non-dark observation.
8. Keep brightness-only changes unknown. They could represent shadows or neutral obstacles.
9. Project masks with nearest-neighbour sampling. Bilinear interpolation would introduce artificial label values.
10. Apply any camera-space visibility and pathway masks in the same geometry.
11. Identify connected candidates. Ignore tiny contact candidates and entrance-clipped components as prescribed in code.
12. Keep contact evidence near the visible base. Preserve uncertainty behind an object.
13. A model support mask can veto apparently free pixels. It cannot convert hidden ground into observed floor.
14. Build the detailed ternary mask and aggregate to the coarser grid.
15. A single occupied sample can block a cell. A free cell requires support throughout the cell.
16. Review both the evidence mask and grid when debugging an unexpected decision.

The core grid codes are FREE = 0, BLOCKED = 1 and UNKNOWN = 2.
The binary source masks may use zero, one or 255. Do not feed a three-class grid to a binary mask parameter.
Store the distinction between an obstacle and a missing observation when changing any transform.
Most failures warrant checking the reference, alignment and colour interpretation before tuning thresholds.

## 11 Connected route decisions

Read `src/path_assessment.py` with `map_ground.assess_map` and `src/visualization.py`.
The search assumes a circular footprint on a rectangular ground plane and four-connected movement.
Required diameter = chair width + two times side margin.
The uncertainty amount applies to the total width once. The margin applies separately on both sides.
The map wrapper uses a grid allowance of at least one centimetre or one cell as defined in code.
The M13 experimental allowance is a separate rule. Do not mix the two conventions.

### Reading one assessment

1. Create a fine lattice with two intervals per cell to include cell boundaries and midpoints.
2. Treat occupied squares as including their edges. Block the two corridor side boundaries.
3. Use a Euclidean distance transform to derive supported disc diameters in centimetres.
4. Search candidate widths for four-connected components touching both entrance and exit.
5. Recover the winning path with breadth-first search. Preserve its tie order to keep overlays stable.
6. Observed search closes unknown cells. Optimistic search permits unknown cells only for the upper bound.
7. The optimistic search never produces a displayed route.
8. Compute the lower bound from observed width less error, clamped to zero.
9. Compute the upper bound from possible width plus error, preserving zero when there is no possible route.
10. If the lower bound exceeds the requirement, return passable. At zero error an exact fit also passes.
11. If the upper bound is below the requirement, return blocked.
12. Otherwise retain uncertainty. Inspect the cause for hidden ground, measurement or combined uncertainty.
13. Publish route points and a bottleneck only when the route is confirmed by the implemented rule.
14. Preserve the interval, reason and required width in serialized assessments.
15. If multiple points have equal observed clearance, the contact-row preference helps locate a visible limiting obstacle.

### Example with a 90 cm requirement

| Observed | Possible | Error | Expected decision | Why |
|---:|---:|---:|---|---|
| 100 | 100 | 5 | Passable | Lower bound 95 exceeds 90 |
| 95 | 95 | 5 | Uncertain | Lower bound equals 90 with nonzero error |
| 90 | 90 | 0 | Passable | Exact mathematical fit with zero allowance |
| 80 | 80 | 5 | Blocked | Upper bound 85 is below 90 |
| 75 | 110 | 5 | Uncertain | Hidden capacity could change the answer |
| 0 | 0 | 5 | Blocked | No possible connection |

These arithmetic examples describe the program. They are not real-world operating instructions.
The visual indicator must never treat an unauthenticated status as a geometric blockage.
Do not present a stale green line on the next unverified image.
The summed-width baseline intentionally ignores connectivity. Keep it for fair comparisons, never as a fallback pass.

## 12 Video, GUI and performance

- `live.Camera` has one replaceable latest sample. A slow consumer must not create a backlog.
- Arrival time is monotonic. Duplicate captured frames do not refresh freshness.
- A sample age of one second reaches the expiry boundary. The viewer suppresses old guidance.
- The alignment stage checks for enough distributed features. Textureless backgrounds can prevent a useful result.
- A temporary loss requires a sequence of matching views for recovery. Movement or resolution changes require operator action.
- A covered lens, missing frame or invalid geometry removes the previous overlay.
- A session-only recalibration is explicit. Pair saved files again if the persistent approved setup changes.
- `live.LivePredictor` runs inference in a separate worker. The verified input buffer must be used instead of reopening a mutable file.
- `replay.py` uses a nominal timeline. Short synthetic videos deliberately include missing evidence.
- The demonstration replay covers 40 timeline slots at 4 fps, with a moving obstacle and covered lens.
- `desktop.py` is a Tk launcher. It starts the standard project commands, drains process output and restores controls after completion.
- `main.py` is a dispatcher. Add new user-facing commands deliberately and test the default simulated mode.
- `secure_live.py run` is a compact two-process status viewer. It does not replace the full camera preview.
- The fixed-camera full viewer uses local TLS endpoints in one process. Do not claim that process separation protects the full viewer.
- The Android link is an additional network hop. Laptop timing numbers exclude wireless delivery.

### Performance evidence

Read [historical M8 timing](benchmark.md) and [the M18 study](m18/README.md).
The historical simulated stream achieved 6.12 displays per second at 278 ms p95.
The earlier camera diagnostics lost alignment. They are not evidence of a reliable mounted field setup.
M18 replaced short channel reductions and used component checks before reconstructing the widest path once.
Median pixel-change time fell from 8.47 to 1.66 ms on a real-image workload.
Median simulated mapping fell from 73.75 to 25.50 ms.
Median simulated route timing fell from 42.35 to 6.02 ms.
The three output hashes were unchanged. An additional 150 random maps checked BFS path and tie behaviour.
Run `python profile_vision.py` for the comparison. Do not overwrite the original tracked baseline.
The full authenticated benchmark showed 648 fresh displays in 60 seconds, or 10.8 per second.
Median software delay was 155.6 ms and p95 was 201.4 ms. It had zero pre-display expiries.
The test used simulated 640 by 500 input, the default profile, no AI veto and no phone.
The full audit session had 651 events because warm-up, scoring and shutdown have different boundaries.
Do not add stage medians together. They are marginal summaries, not aligned observations.
For timing comparisons preserve the same input, warm-up, hardware, measurement window, profile and feature set.

## 13 Model and dataset lineage

| Source | What it can support | What it cannot establish |
|---|---|---|
| Mobile Path Passability | Pixel segmentation, obstacle-region prediction, frame labels | Measured wheelchair fit |
| Seoul Sidewalk Accessibility | Survey width error and availability | False clear rate below 80 or 90 cm without negative examples |
| Middlebury | Depth and distance with known stereo geometry | Accuracy on arbitrary outdoor paths |
| ETH3D outdoor | Pixel depth against documented reference | Accurate wheelchair apertures from one image |
| Synthetic grids | Known topology, exact boundary cases, controlled noise | Street prevalence or field performance |
| Independent measured layouts | Future scale and end-to-end evidence | Presently unavailable |

See [dataset notes](datasets.md) for acquisition, licences and split definitions.
Mobile labels are correlated within source video. Do not shuffle individual frames across folds.
The source dataset describes a CC BY-NC 4.0 licence. Confirm reuse terms before redistribution.
Do not commit samples to illustrate a paper when a local example or synthetic diagram suffices.
The user reported author permission for the WalkSafe adaptation. Retain upstream attribution and verify scope before redistributing upstream material.
The project uses adapted code in `src/walksafe/` and a Depth Pro revision pinned in its loader.
The original adaptation and the team's geometry, uncertainty, evaluation and verification work should be distinguishable in any report.
No claim of sole authorship or novel cryptography is appropriate.

### M11 segmentation

The prepared Mobile corpus contains 994 frames from 30 source videos.
The official partition contains 696 training, 155 validation and 143 test frames.
Prepared images are 160 pixels wide and 288 high. NumPy order is H by W by C.
Polygon annotations produce floor support. Obstacle annotations represent rectangles.
Two independent output channels allow floor and box support to overlap.
The frozen default decision requires floor probability at least 0.5 and obstacle probability below 0.5.
The M11 model combines four ResNet-18 feature scales. It is distinct from the M17 frozen image classifier.
The training run used 15 epochs. Epoch 6 maximised mean validation IoU at 0.8360.
The two-channel test mean IoU was 90.56% across 143 frames. It is a pooled pixel measure.
The position prior has no predicted obstacle pixels. Undefined precision is not zero accuracy.
The existing best checkpoint's SHA-256 matched the [recorded training result](datasets.md) at handoff.
Check it with `Get-FileHash datasets/model/best.pt -Algorithm SHA256` before repeating the test.
Training can replace the local best checkpoint and invalidate approved profiles and downstream caches.
Preserve the trusted old version before an authorised retraining run and version the new experiment separately.
Use `python learn.py test` for the frozen model. Do not select another epoch on the test set.

### Separate photographic depth path

The photo tools estimate gaps between chosen or automatically identified visible edges.
Camera rays, depth estimates, ground plane assumptions and reference lengths have different error mechanisms.
A single image does not reveal occluded floor, exact metric scale or turning space reliably.
The Depth Pro pipeline uses a processor, floating point depth postprocessing and optionally focal length.
Preserve original orientation and image dimensions when mapping any endpoint into a depth array.
A quick execution on two photographs checked software operation, not metric accuracy.
The calibration and photo experiments must retain independent evidence and units.

## 14 Research results and their limits

### M12 controlled comparison

The base paper is the May 2026 corridor-following study by A. H. Abdul Hafez.
See the [base paper](base-paper.md), [literature review](literature-review.md), [gap](research-gap.md), [method](methodology.md) and [experiment](experiment.md).
The question is whether considering a continuous clearance route helps when independent local gaps are misleading.
The comparison uses a short-range adaptation. It is not an exact implementation of the paper's controller.
The [matched study](m12/README.md) used 60 blocked and 100 passable synthetic layouts.
Connected search made 80 definite decisions and withheld 80.
It observed zero false clears and zero false blocks in that controlled set.
Summed width gave 24 false clears on blocked layouts and made 84 definite decisions.
The local method issued a decision on every layout, missed 44 barriers and rejected 44 usable paths.
On 78 jointly decided trials connected search corrected 22 errors without introducing a new one.
The segmentation veto reduced coverage to 36 of 160. Keep this stress test separate from real photograph performance.
A correct result on a hand-built grid does not prove the camera measured that grid correctly.

### M13 second observations

See [M13 comparison](m13/comparison.md), [methods](m13/README.md) and `src/observations.py`.
Registered static ground maps may replace unknown cells when registration, age and agreement conditions hold.
The maximum permitted age for that experimental pair is 0.5 seconds. Known conflicts are rejected.
An optical flow check is deliberately different. It may veto current mask evidence, never add unseen ground.
On 143 real frames the mask agreement increased precision from 96.05% to 97.32%.
Recall decreased from 97.17% to 91.36%. IoU decreased from 93.43% to 89.12%.
False-positive pixels dropped from 94,754 to 59,702. These are pixels, not false clear events.
The 160-layout comparison rose from 80 to 88 definite decisions with registered second evidence.
The separate 352 perturbed layouts include controlled error and misreported error cases.
When the actual error exceeded the declared bound, combining observations could increase false clear calls.
An overly small uncertainty allowance cannot be repaired simply by observing the same biased width twice.
Do not reduce the allowance to achieve higher coverage on paper.

### M14 width and M15 scale

See [M14 report](m14/report.md) and [M15 report](m15/report.md).
Archive 1 is used for calibration and archives 2 and 3 for evaluation. Geographic independence is not guaranteed.
The M14 matched set included 266 photographs where all seven methods returned estimates.
M13 had 95.02 cm matched MAE. The ground-plane estimate had 94.40 cm matched MAE.
These errors are large compared with typical threshold differences. Avoid centimetre precision claims.
The M15 comparison used 446 reference distances, of which calibrated stereo supported 251.
On those matched cases stereo had 6.76 cm MAE. Large errors remain even with a small median.
Changing the assumed camera height changes both bias and availability of usable decisions.
A single scale reference does not resolve unreliable endpoints or occlusion.
No measured Seoul width below the two evaluated thresholds means no denominator for false clear rate at those thresholds.
Record that rate as unavailable rather than zero.

### M16 outdoor benchmarks

See [M16 results](m16/report.md) and [reproduction notes](m16/README.md).
There are 17 outdoor ETH3D pairs with 3,030,958 reference pixels.
Stereo covered 79.2% of them. Depth Pro covered all reference locations.
On the common region the depth MAEs were 0.638 m for stereo and 1.842 m for monocular depth.
Pixels from a scene are dependent observations. Those numbers cannot be read as independent walkway trials.
Mobile mask IoU changed from 93.43% to 93.45% after the depth filter.
The mean visible width error changed from 5.37 to 5.33 pixels. It is measured in the image.
For Seoul, the three-way matched comparison uses 230 photos while width decision coverage uses 344.
M16 frame classification used a threshold chosen on 99 validation images with only ten clear frames.
The four width-based rules all reached 42.1% balanced accuracy on 143 test frames.
They missed all 29 clear test frames and incorrectly cleared 18 of 114 constrained frames.
A manual-mask diagnostic still missed every clear frame. Better masks alone did not solve the task.

## 15 M17 classification and the decision to keep it offline

[Full protocol and per-video results](m17/README.md). Use `study_access.py` from the root.
A clear frame is the publisher's visual label. It does not indicate wheelchair width in centimetres.
The trial deliberately sought a replacement for a poor visual baseline while keeping the live grid independent.

| Partition | Frames | Source videos | Clear | Constrained |
|---|---:|---:|---:|---:|
| Outdoor train | 571 | 17 | 96 | 475 |
| Outdoor validation | 99 | 3 | 10 | 89 |
| Outdoor test | 143 | 4 | 29 | 114 |

All 813 source images matched the prepared arrays. No exact resized duplicate or source video crossed partitions.
The M17 selection uses only training videos. A held-out video must not contribute to the fitted weights in its fold.
The two descriptors are 1,152-component HOG and 512-component ImageNet ResNet-18 features.
Both are normalised per frame. Use the full portrait view. Changing cropping or contrast can shift the scores.
Reduced-precision convolution initially changed features across batch sizes. The recorded run disabled TF32 convolution.
Each fold uses class-balanced ridge regression with an unpenalised intercept and unit penalty.
Threshold selection maximises pooled balanced accuracy subject to at most 15% false clears on constrained training frames.
That cap is a selection rule, not a guarantee about test or field false clears.
The all-constrained fallback is a legitimate outcome when no admissible split helps.
Training selected ResNet at about 0.409597. The score is not a probability.
Evaluation used the frozen recipe. Test reuse from M16 makes the comparison exploratory.

| Method | Test balanced accuracy | AUC | False clear | Missed clear |
|---|---:|---:|---:|---:|
| Original contiguous width | 42.1% | 0.330 | 18/114 | 29/29 |
| Gradient descriptor | 62.1% | 0.832 | 0/114 | 22/29 |
| Selected ResNet | 64.6% | 0.939 | 2/114 | 20/29 |

All 20 missed clear frames came from a single passage video.
The separate scene-family study held out all passage, gravel or wide-paving clips together in outer folds.
ResNet reached 49.0% pooled balanced accuracy with 128 false clears among 475 constrained frames.
HOG reached 25.3%. Pooling combines different fits. Three families give limited information on new sites.
Do not promote the visual classifier to a live route override, even as a veto.
Future work should obtain additional independent sites with both labels per site.
New development data should be separated from a fresh untouched final evaluation.

### Reproducing the M17 pipeline

The individual commands below write under `results/m17`. Back up unique local work before regenerating.
The fit writes a classifier. Full reproduction includes fitting and depends on Mobile and M16 caches.

```powershell
$python = ".\.venv\Scripts\python.exe"
& $python study_access.py audit
& $python study_access.py extract
& $python study_access.py fit
& $python study_access.py evaluate
& $python study_access.py sensitivity
```

For the integrated repeat use `python main.py visual-study reproduce`.
The reproducibility check compares saved counts against the published records and rechecks the M13 route experiments.
If a signature differs, check software versions, preprocessing, model hash and split membership before interpreting new results.
Do not overwrite prior tracked evidence just to make a failing check pass.

## 16 Measurement and reporting rules

- False clear on the physical route task means predicting passable for a blocked reference.
- The physical denominator includes all reference blocks, including those for which the algorithm withheld guidance.
- False block reverses that relationship. Use all reference passes as its denominator.
- Coverage is the share of all trials with a definite decision.
- Report unassessable inputs separately from uncertain geometric outcomes.
- A detector with no definite calls can have zero false clears while giving no useful guidance.
- Balanced accuracy averages the per-class recalls. It is undefined for a one-class subset.
- AUC measures pair ranking with half credit for ties. It does not set the operating threshold.
- Pixel IoU counts overlap relative to union. It is not a route-level measure.
- Boundary F1 depends on tolerance and resolution. Always report both.
- MAE is mean absolute error. RMSE accentuates larger deviations. State unit, sign convention for bias and matched sample count.
- Abstaining methods must report availability. Compare them on a shared sample before discussing relative accuracy.
- An error interval can be conservative in one distribution and fail elsewhere.
- An empty denominator is unavailable. Do not convert undefined into a success.
- Security polls, camera assessments, model frames, distinct scenes and participants are different observational units.
- Avoid combining the 512 synthetic cases and the 813 Mobile images into a single accuracy claim.
- For presentations, use the [classroom guide](m21/README.md) and cite the individual report linked beside each result.

## 17 Integrated security design

The selected scope is Approach A, options 1, 2 and 6 in [the security design](security-options.md).
The current implementation takes precedence over proposed HTTP transport in the early brainstorming notes.
The implementation uses signed JSON and mutually authenticated TLS. There is no HTTP Message Signatures implementation.
User privacy was discussed explicitly. Mandatory verification and data minimisation are in scope.
Face blurring, encrypted media archives, user accounts and location anonymity are not delivered features.

### Trust establishment

1. Approve an intended configuration only when the supplied files come from a trusted source.
2. A one-time Ed25519 signer signs the configuration and artifact digests. Its approval public key remains for verification.
3. Runtime checks compare actual bytes with the signed manifest and load from checked buffers.
4. Changing model, reference or calibration should fail the old pairing.
5. The camera and display use separate local TLS identities with mutual verification.
6. Route signing and audit signing have separate keys. The trust directory is sensitive even when only public material seems relevant.
7. Fresh built-in simulation and diagnostic profiles can initialise themselves. Custom files require deliberate prior pairing.
8. A session-only calibration is approved by an explicit Enter action. That is distinct from a persistent approved setup.
9. If there is an error, withhold guidance. Do not remove verification checks to unblock a demo.
10. A person controlling the local trust folder could replace public keys or roll back local evidence. This prototype does not provide hardware attestation.

### Decision pipeline

Read `src/security.py`, `src/channel.py`, `src/live_guard.py`, `src/audit.py` and `live.py` together.
The payload includes a session, configuration digest, frame sequence, capture time, status and optional preview digest.
The viewer checks the signer, expected context, exact keys, sequence and age. Repeated or stale messages must not refresh the display.
The laptop uses a shared monotonic clock. Never compare laptop and handset monotonic clocks directly.
The full viewer signs a preview digest. Pixel data remain local to the laptop.
A check ties the returned result to the submitted sample number and capture time.
The audit write happens before the viewer publishes a verified decision.
A cryptographically valid prediction can still be wrong. A signature verifies the record, not the underlying scene.

### Audit and recovery

Audit events have a sequence and a digest of the preceding record. A separate signed checkpoint commits to the latest head and count.
The historic integrity check expects logs and checkpoint names to correspond.
This is tamper-evident within the stated trust assumptions. Audit statuses are plaintext.
A missing endpoint or partial write can prevent verification. Preserve all suspect records for review before any repair.
Do not delete, edit, resign or regenerate disputed logs to manufacture a passing result.
The application verifies its session on shutdown. History verification is an additional explicit operation.
Use the same pairing directory when verifying a custom profile. Verifying the default simulation directory checks a different history.
A fresh simulation under a new profile tests current operation, not the integrity of an old run.

## 18 Android receiver and previous device evidence

Read [the Android procedure](android.md) before any device work.
This is a Python receiver running in Termux on Android. There is no requirement for an APK.
The laptop computes decisions. The phone receives authenticated guidance.
The transport is for the small guidance messages. It does not share images or expose a camera stream.
The user prefers Wi-Fi because the cable connection can be unreliable.
The earlier transfer used a trusted laptop hotspot. Shared campus Wi-Fi is inappropriate for a new pairing session.
Neither a webcam bridge nor desktop file sharing is part of the protocol.
Wireless debugging was a setup convenience. It is unnecessary for normal receiver operation.
Never assume prior pairing codes are valid. Keep debugging disabled when unused.

### Resume an existing pairing only on request

1. Confirm both devices are available and connected to the same trusted private network.
2. Confirm the phone still has Termux, Python, cryptography and its paired receiver.
3. Confirm the original laptop profile exists and its public identity still matches the kit.
4. Confirm the corresponding public phone certificate exists locally. Do not paste it into chat.
5. Use a synthetic source first. No camera is required to diagnose communication.
6. Substitute the laptop's current private address for the placeholder in both commands.
7. Keep the laptop process alive while starting the phone.
8. Check both ends. A listening socket alone proves very little.
9. Observe that stale guidance disappears on interruption and shutdown.
10. Close both processes when finished. Document counts and withdrawal behaviour without addresses.

Historical workstation example in the activated environment, with a placeholder to replace before use.

~~~powershell
python main.py simulate --phone-host <laptop-private-ip> --phone-cert "$HOME/Downloads/phone.crt"
~~~

Historical Termux command if the receiver is still in the same location.

~~~sh
python ~/m19.pyz <laptop-private-ip>
~~~

If a profile changed, stop and follow the documented pairing flow.
For a deliberately new kit, choose an unused output path.

~~~powershell
python main.py phone-kit --output results/new-receiver.pyz
~~~

The kit is tied to the laptop identity. Do not overwrite a trusted kit to silence a mismatch.
Transmit public pairing material via the agreed channel and verify it independently.
Private keys stay with their original endpoint.
Use the Android instructions for first launch and certificate exchange.
Keep the phone's private storage separate from shared download storage.
Never post screenshots of the pairing screen or a raw session directory to an issue.

### Historical evidence from real hardware

| Session | Fresh decisions | Replies | Interpretation |
|---|---:|---:|---|
| First | 166 | 206 | Actual wireless communication |
| Second | 95 | 113 | Repeat connection |
| Third | 82 | 85 | Continued device checks |
| Fourth | 104 | 122 | Pause, recovery and shutdown |
| Total | 447 | 526 | Synthetic scene input on real endpoints |

There were 451 audit events including the four terminal records.
Replies and fresh decisions measure different things. A reply may withdraw guidance.
A 150 ms reserve was introduced to avoid briefly displaying almost expired guidance.
The final pause check withheld updates from second 2 to second 5.
Reply 24 withdrew guidance, reply 48 resumed it and reply 122 ended the session.
These numbers are historical observations. Do not hard-code them as protocol constants.
No physical phone session was repeated during this handoff.

## 19 Diagnose failures without weakening security

| Symptom | First question | Next action |
|---|---|---|
| Cannot locate a received archive | Which app actually saved it? | Check the destination and Android permissions before transferring another copy |
| Phone cannot import cryptography | Is this the Termux Python environment? | Check the package in Termux, separate from Windows dependencies |
| Connection times out | Are both endpoints on the intended hotspot? | Check the current host address and listener scope, then local firewall policy |
| Unrecognised peer | Is this the same certificate and profile? | Stop and verify the pairing instead of bypassing identity checks |
| Input integrity mismatch | Were weights, configuration or calibration changed? | Compare against the approved inputs and establish provenance |
| Frequent withdrawal | Are frames or responses arriving late? | Compare capture, inference, transport and display age separately |
| Guidance survives a pause | Does the consumer enforce expiry? | Treat this as a release blocker and reproduce with synthetic input |
| Shutdown verification fails | Is the correct session and profile selected? | Preserve evidence and inspect the first failing event |
| History fails after a move | Were the session files and trust state separated? | Recover the original local context without editing signed records |
| CLI succeeds but desktop fails | Which environment did the shortcut select? | Compare working directory, arguments and interpreter |
| No GPU | Does this interpreter see CUDA? | Check the local build before changing packages |
| An evaluation yields zero samples | Is the manifest still valid? | Verify input paths and split membership before reporting a metric |

Keep diagnostics proportional. Never open all network interfaces, disable the firewall or publish a private log for convenience.
A simulated test can localise a fault. It cannot replace the device acceptance check.
Separate upstream model errors from secure delivery. A correctly signed wrong prediction is still wrong.

## 20 Physical scale protocol — deferred M5.2

Only resume after the owner explicitly releases the hold.
Use [field check](field-check.md) as the operational source.
The teammate can collect the physical material. The software cannot recreate an unmeasured scene later.
A known, independently measured length is essential. A specific brand or unit of tape is immaterial.
Record every value in the units required by the tool. Preserve the original reading for conversion checks.

### Before recording

1. Choose a flat area without identifiable passers-by, traffic or private location markers.
2. Keep the camera fixed and retain the original resolution and orientation.
3. Establish a rectangle on the ground. Record measured width and length.
4. Check that both diagonals agree. Correct a skewed layout before recording.
5. Keep all four corners visible. Avoid glare, shadows that obscure marks and camera shake.
6. Record an empty reference view and a marked view without moving the camera.
7. Include independent check spans at near, middle and far distances.
8. Use two spans in each zone. Record N1, N2, M1, M2, F1 and F2.
9. Measure centre to centre and record the physical values before reading the model output.
10. Preserve the original files privately and assign neutral scene identifiers.

### At the laptop

1. Open `Open Calibration.cmd` and use the matching camera view.
2. Enter the rectangle dimensions in the displayed units.
3. Select far left, far right, near right and near left in that order.
4. Inspect the overhead map and confirm orientation against the physical setup.
5. Preserve the generated setup JSON and overhead PNG under ignored local results.
6. Open `Open Scale Check.cmd` and use the same geometry and marked view.
7. Record the independent endpoints and pair each with the right measured span.
8. Preserve the input spans CSV, predictions and error report for this specific setup.
9. Review absolute errors per span and by zone. A mean can hide a large far-zone error.
10. Apply the provisional rule to all six spans. Each absolute error must be at most 5 cm.
11. If any fail, document the failure. Investigate geometry before preparing another independent capture.
12. Mark only the tested setup as checked. Do not generalise to other cameras or sites.

Do not use calibration rectangle edges as independent validation spans.
Changing the resolution, lens, tilt, crop or mounting point can invalidate a previous calibration.
A scale pass measures geometry only. It cannot validate obstacle detection or real-world safety.

## 21 After physical scale validation

Follow [the trial protocol](trial-protocol.md) and the evidence gates in the planner.
Do not silently advance these milestones on the strength of earlier unit tests.

### M6 contact checks

- Collect independent obstacle footprints and relevant physical gap measurements.
- Compare predicted ground contact against actual marks, including uncertain or occluded boundaries.
- Examine missed contacts and excess occupied ground separately.
- Keep scale error, detection error and projection error distinguishable.
- Preserve representative failures before changing parameters.

### M8 stability and drift

- Check a stable empty view before introducing changes.
- Recheck reference geometry after the sequence.
- Test an obstacle entering, pausing and leaving the view.
- Record capture interruptions separately from classification changes.
- Compare recorded playback with live operation using the same scene definition.
- Require withdrawal when input is stale or geometry unreliable.

### M9 independent trial set

- Freeze the protocol, dimensions, thresholds and implementation revision before scoring.
- Use the planned 18 scenes and the project's measurement template.
- Record independent ground truth before reading the prediction.
- Keep near-threshold cases and failures in the results.
- Count uncertain decisions explicitly. Report denominators alongside rates.
- Do not tune against the final evaluation and continue calling it independent.
- If a revision follows inspection, record the earlier result and use new held-out material.
- Store identifiable evidence privately. Publish only reviewed anonymised summaries.

### What to ask for if a teammate returns with data

Ask for scene IDs, units, capture settings, physical dimensions, the relation between reference and marked views and any camera movement.
Check that the measurements and filenames correspond before importing them.
Identify missing fields explicitly. Never impute a measurement from the algorithm being evaluated.
Credit the collector for capture and measurements even if someone else writes the analysis code.

## 22 Courses and submission boundaries

The same engineering project supports separate courses. Keep their assessment requirements distinct.
The Computer Vision work evaluates the algorithm and its evidence.
The cryptography and network security work protects input integrity, decision delivery and accountability.
A user interface by itself does not establish either contribution.

### Computer Vision research review

Use the actual [submission checklist](m12/submission.md) and faculty template.
The written requirement asks for a recent research paper, its methods, limitations, a gap and a proposed improvement.
The owner requested a five-year publication window and a supporting review of eight to ten recent papers.
Check the window again if the submission year changes.
Keep attribution for borrowed components and distinguish a reimplementation from published author results.
The verbal emphasis was on meaningful computer science, measurable performance and comparison with prior work.
Explain the paired baseline, the operational decision rule, uncertainty and what constitutes a false clearance.
State exactly which claims come from generated scenes, labelled images, devices and physical measurements.
Do not replace a missing comparison with a screenshot of the interface.

### M12.8 belongs to the presenter

1. Confirm the current deck still contains all required template topics and the correct personal details locally.
2. Rehearse a four to five minute explanation with the presenter's face clearly visible throughout.
3. Explain one concrete case where a local gap does not imply a continuous route.
4. Explain the comparison, units, number of cases and limitation of the dataset labels.
5. Record the presentation. The short software demonstration alone does not satisfy this requirement.
6. Upload the reviewed recording to the presenter's Google Drive.
7. Set the required permission to Anyone with the link, Viewer.
8. Test playback using an account without owner access.
9. Put the working link on slide one before exporting the entire deck.
10. Check all 12 expected PDF pages against the deck and test the exported link.
11. Submit the final PDF in Microsoft Teams and retain the receipt privately.
12. Update the planner only when evidence of the relevant action exists.

The handoff does not authorise publication of a face recording, submission or distribution of a personal link.
The original weighting is six marks for PPT completeness and four for video explanation.

### Cryptography and network security

The owner chose Approach A and implementation first.
Explain the privacy objective, what leaves the laptop, identity trust, input verification, signed decisions and tamper-evident records.
Demonstrate expiry and shutdown as well as a successful response.
Separate protection of content from network metadata and endpoint compromise.
Avoid claims that cryptography verifies physical accessibility.
Wait for that course's own deliverable instructions. Do not import the Computer Vision paper format by default.

## 23 Collaboration and reproducible updates

Use [the contribution guide](../CONTRIBUTING.md) for branch names, review, authorship and credit.
The team works according to available time. Check current ownership before duplicating a task.
Keep each change independently understandable. A regular push should represent a coherent tested outcome.
For a new change, inspect the base branch and worktree, create a focused branch, then review the complete diff.
Prefer explicit staging. Avoid sweeping local evidence into a commit.
Keep the existing author identity and check that the public commit address is appropriate.
Use a concise type and scope in the commit subject.
Record tests run, counts, skips, findings and remaining limitations in the handoff to the reviewer.
Push without rewriting shared history. Request independent review before merging.
If another contributor updates the branch, preserve both sets of work and rerun the affected checks.
Do not claim a pushed feature branch is already merged.
Keep the session log accurate. Use a result path or an immutable revision for each material outcome.

### Minimum change record

| Field | Information to preserve |
|---|---|
| Question | What observable behaviour should change? |
| Starting point | Base revision, branch and relevant existing result |
| Inputs | Dataset version or scene IDs, split and units |
| Configuration | Thresholds, profile, seed, environment and hardware class |
| Result | Counts, denominators, timing and errors |
| Evidence | Reviewed public summary and private location category |
| Limitations | Missing inputs, skips, unresolved failures and generalisation limits |
| Credit | Who collected, implemented, reviewed and analysed |
| Next action | One concrete dependency or check |

## 24 Release state and transition acceptance

M10 demo and submission work still depends on the outstanding physical and course evidence.
M21.1 refreshed the classroom walkthrough. M21.2 checked the isolated build.
See [the release notes](m21/README.md) before regenerating any distribution.
The extracted classroom archive completed 31 synthetic assessments and verified 32 events including shutdown. All 212 demo frames decoded.
The full development suite at transition passed 167 tests. Check the release notes for the final packaged run.
The ZIP and approximately 53-second walkthrough serve a software demonstration.
They cannot stand in for the required face-visible presentation.
M21.3 is the next open release step. Do not silently close it.

### Transition verification on this workstation

- The integrated checkout matched the remote main commit before adding these documents.
- The existing project interpreter passed package consistency checks.
- CUDA was visible and the saved M11 model matched its recorded checksum.
- The paired and stress regression covered 512 cases and matched the recorded aggregate checks.
- A new four-second headless simulation produced 39 fresh decisions and 40 verified events.
- A separate history check verified 1,296 events across ten sessions at that point in time.
- Counts from new runs may vary. Preserve the distinction between assertions and timing observations.
- The phone, physical camera, coursework submission and full training runs were outside this transfer.
- The original folder remains the source of local private assets. A fresh clone cannot reproduce them by itself.

### First response expected from a successor

Identify the latest request, the relevant chapter and the current working branch.
If asked for status, explain M21.3, the M5.2 hold and the limits of the existing evidence first.
If asked for a change, use the source and test map below to find the smallest relevant checks.
If the request depends on missing real measurements, explain exactly which evidence is missing.
When the owner is only transferring context, acknowledge the state and wait.

## 25 Source and integration map

Snapshot of the tracked Python sources at `ed71554`. Search a filename to locate its dependencies, callers, tests, flags and definitions.
Line ranges use the original revision. After edits search by symbol. Dependencies include direct static imports even when conditional.
CLI dispatch, subprocesses, dynamic imports, fixtures and re-exports can add edges. An absent test link does not imply no coverage.
Signatures, field lists and guard summaries are navigation aids. Long expressions are abbreviated. Read the implementation before changing behaviour.

### [main.py](../main.py)

Single entry point for the fixed-camera prototype. Defaults to authenticated simulation.

Direct test imports — `tests/test_security.py`.

Command arguments in source order

- L36 `mode` · `choices=COMMANDS, default='simulate', nargs='?'`
- L37 `options` · `nargs=argparse.REMAINDER`

- L34–41 `main()`

### [src/__init__.py](../src/__init__.py)

Planned stages for monocular pathway assessment.



### [src/audit.py](../src/audit.py)

One append-only file per display session and a separately signed head.

Local imports — `src/security.py`.
Imported by — `secure_live.py`, `src/live_guard.py`.
Direct test imports — `tests/test_security.py`.

- L8–36 `class Audit`
  - L9–15 `Audit.__init__(self, logs, checkpoints, session, key)`
  - L17–24 `Audit.checkpoint(self)`
  - L26–36 `Audit.append(self, event)`
    - L27 raises `ValueError` when `event not in ('passable', 'blocked', 'uncertain', 'unavailable', 'rejected', 'closed')`
- L39–51 `check(logs, head, key)`
  - L49 raises `ValueError` when `expected != dict(session=session, count=count, last=last)`

### [src/benchmark.py](../src/benchmark.py)

Local, image-free timing reports for fixed-window runs.

Imported by — `live.py`.
Direct test imports — `tests/test_benchmark.py`.

- L9–16 `summarize(rows, duration)`
- L19–33 `export(root, rows, duration, startup, settings, diagnostic, expired)`

### [src/boundary.py](../src/boundary.py)

Image-guided refinement of binary visual evidence. Not a route mask.

Imported by — `boundary_study.py`, `outdoor_masks.py`.
Direct test imports — `tests/test_boundary.py`.

- L6–25 `refine(rgb, mask)`
  - L8 raises `ValueError` when `mask.ndim != 2 or not mask.size or (not np.isin(mask, (0, 1)).all())`
- L28–40 `counts(predicted, truth)`
- L43–48 `metrics(total)`

### [src/calibration.py](../src/calibration.py)

Four-point calibration of a level rectangular ground plane.

Imported by — `calibrate.py`, `src/perspective_transform.py`, `validate_scale.py`.
Direct test imports — `tests/test_calibration.py`.

- L13–25 `_quad(points)`
  - L17 raises `ValueError` when `p.shape != (4, 2) or not np.isfinite(p).all()`
  - L23 raises `ValueError` when `not (np.all(turns > tolerance) or np.all(turns < -tolerance))`
- L28–37 `estimate_homography(image_px, ground_cm)` — Map four ordered image points to matching ground coordinates in cm.
  - L35 raises `ValueError` when `matrix is None or not np.isfinite(matrix).all()`
- L41–97 `class Calibration`
  - Fields `setup_id: str`, `image_size: tuple[int, int]`, `corners: tuple[tuple[float, float], ...]`, `width_cm: float`, `length_cm: float`, `cm_per_px: float = 1.0`, `orientation: str = ORIENTATION`
  - L50–73 `Calibration.__post_init__(self)`
    - L51 raises `ValueError` when `not isinstance(self.setup_id, str) or not self.setup_id.strip()`
    - L53 raises `ValueError` when `self.orientation != ORIENTATION`
    - L55 raises `ValueError` when `len(self.image_size) != 2 or any((type(n) is not int or not 1 < n < 32767 for n in self.image_size))`
    - L58 raises `ValueError` when `not all((isfinite(n) and n > 0 for n in (self.width_cm, self.length_cm, self.cm_per_px)))`
    - L61 raises `ValueError` when `max(self.width_cm, self.length_cm) / self.cm_per_px > 32765`
    - L64 raises `ValueError` when `min(w, h) < 2 or w * h > 16000000`
    - L67 raises `ValueError` when `(p < 0).any() or (p >= self.image_size).any()`
    - L70 raises `ValueError` when `a[0] >= b[0] or d[0] >= c[0] or a[1] >= d[1] or (b[1] >= c[1])`
  - L76–79 `Calibration.output_size(self)` — Include the origin and the last whole pixel inside each extent.
  - L82–84 `Calibration.matrix(self)`
  - L86–87 `Calibration.save(self, path)`
  - L90–97 `Calibration.load(cls, path)`
    - L92 raises `ValueError` when `not isinstance(fields, dict) or set(fields) != set(cls.__dataclass_fields__)`

### [src/channel.py](../src/channel.py)

Local camera/display pairing and signed decision protocol.

Local imports — `src/security.py`.
Imported by — `secure_live.py`, `src/live_guard.py`, `src/phone.py`.
Direct test imports — `tests/test_security.py`.

- L12–26 `identity(folder, role)`
- L29–32 `pair(folder)`
- L35–42 `context(folder, server)`
- L45–48 `message(key, session, config, sample, status, *, preview=None)`
- L51–77 `class Receiver` — Both processes use the same host monotonic clock.
  - L53–56 `Receiver.__init__(self, key, session, config, max_age)`
  - L58–71 `Receiver.accept(self, record, now, *, preview=None)`
    - L61 raises `ValueError` when `not isinstance(data, dict) or set(data) != {'session', 'config', 'seq', 'capture', 'status', 'preview'} or data['preview'] != preview or…`
  - L73–77 `Receiver.visible(self, now)`

### [src/evidence.py](../src/evidence.py)

Offline experimental uncertainty. Photo intervals are never route inputs.

Local imports — `src/observations.py`, `src/path_assessment.py`.
Imported by — `seoul_benchmark.py`, `stress_routes.py`.
Direct test imports — `tests/test_evidence.py`.

- L8–14 `allowance(*, cell_cm, residual_cm=0, repeat_cm=0, verified_cm=None)` — Keep the original floor unless an independent bound is explicitly supplied.
  - L11 raises `ValueError` when `any((not isfinite(v) or v < 0 for v in values)) or not cell_cm > 0 or (verified_cm is not None and (not isfinite(verified_cm) or verified_cm <=…`
- L17–26 `route_check(grid, width_cm, cell_cm, *, residual_cm=0, repeat_cm=0, verified_cm=None, view=None, age_s=None, registered=False, static=False)` — For registered ground grids only. Invalid evidence raises rather than allowing travel.
- L29–35 `scale_m(section)` — Fixed heuristic proxy for uncertainty, in metres. Calibrate residuals separately.
  - L31 raises `ValueError` when `not 6 <= section.valid_rows <= 11 or not all((isfinite(x) and x >= 0 for x in (section.scatter_m, section.width_m, section.distance_m)))`
- L38–50 `radius_factor(samples, *, adaptive=True)` — 90% finite-sample order statistic on available calibration predictions.
  - L48 raises `ValueError` when `index >= len(values)`
- L53–59 `interval(section, factor, *, adaptive=True)`
  - L56 raises `ValueError` when `not isfinite(factor) or factor < 0`

### [src/experiment.py](../src/experiment.py)

Fixed synthetic design from docs/experiment.md. Distances are centimetres.

Local imports — `src/occupancy_grid.py`, `src/path_assessment.py`.
Imported by — `coverage_study.py`, `experiment.py`, `observe.py`, `replay_experiment.py`, `score_experiment.py`, `stress_routes.py`.
Direct test imports — `tests/test_experiment.py`.

- L13–39 `cases()`
- L42–47 `local(grid, width)`
- L50–55 `summed(grid, width)`
- L58–59 `connected(grid, width)`
- L62–66 `supported(grid, predictor)`

### [src/gap_estimation.py](../src/gap_estimation.py)

Individual free runs and the separate summed-width baseline.

Local imports — `src/occupancy_grid.py`.
Imported by — `map_ground.py`.
Direct test imports — `tests/test_mapping.py`.

- L7–17 `intervals_cm(row, cm_per_cell: float) -> list[tuple[float, float]]` — Return [left, right) distances from the left boundary in cm.
  - L12 raises `ValueError` when `row.ndim != 1 or not row.size or (not np.isin(row, (FREE, BLOCKED, UNKNOWN)).all()) or (not isfinite(cm_per_cell)) or (cm_per_cell <= 0)`
- L20–21 `gap_widths_cm(row, cm_per_cell: float) -> list[float]`
- L24–31 `sections(grid, cm_per_cell)` — Summarise every cross-section from entrance to exit.

### [src/ground_measurement.py](../src/ground_measurement.py)

Manual measurements on a level rectangular patch in a fixed camera image.

Imported by — `measure.py`.
Direct test imports — `tests/test_ground_measurement.py`.

- L8–39 `ground_point(corners: list[Point], size_cm: Point, point: Point) -> Point` — Map a pixel to a measured rectangle, starting at the far left, clockwise.
  - L10 raises `ValueError` when `len(corners) != 4 or not all((isfinite(v) and v > 0 for v in size_cm))`
  - L12 raises `ValueError` when `not all((isfinite(v) for p in [*corners, point] for v in p))`
  - L21 raises `ValueError` when `any((cross(a, b, corners[(i + 2) % 4]) <= 1e-05 * scale ** 2 for i, (a, b) in enumerate(edges)))`
  - L24 raises `ValueError` when `any((cross(a, b, point) < -1e-09 * scale ** 2 for a, b in edges))`

### [src/ground_plane.py](../src/ground_plane.py)

Fit inverse axial depth as an affine function of normalised image coordinates.

Imported by — `height_study.py`, `width_features.py`.
Direct test imports — `tests/test_ground_plane.py`.

- L5–31 `fit_plane(depth, mask, focal)`
  - L6 raises `ValueError` when `depth.ndim != 2 or mask.shape != depth.shape or (not np.isfinite(focal)) or (focal <= 0) or (not np.isin(mask, (0, 1)).all())`
- L34–53 `plane_width(depth, mask, focal)`

### [src/live_guard.py](../src/live_guard.py)

Mandatory local verification for the full camera and overhead viewer.

Local imports — `src/audit.py`, `src/channel.py`, `src/security.py`.
Imported by — `live.py`, `phone_kit.py`, `secure_live.py`.
Direct test imports — `tests/test_phone.py`, `tests/test_security.py`.

- L16–21 `enrol(folder, profile, paths)`
- L24–50 `prepare(args)`
  - L33 raises `ValueError` when `folder.is_relative_to(Path(__file__).resolve().parents[1])`
  - L38 raises `ValueError` when `not folder.is_dir()`
  - L42 raises `ValueError` when `profile['simulate'] != args.simulate`
- L53–122 `class LiveGuard` — The viewer keeps pixels local. Only a signed decision and digest cross TLS.
  - L55–65 `LiveGuard.__init__(self, folder, config, max_age)`
  - L67–72 `LiveGuard.approve_calibration(self, setup, reference)`
  - L74–76 `LiveGuard.restart(self)`
  - L78–93 `LiveGuard.__enter__(self)`
  - L95–101 `LiveGuard.__exit__(self, exc_type, *_)`
  - L103–115 `LiveGuard.process(self, session, sample, timings)`
    - L113 raises `ValueError` when `len(line) > 2048 or not line.endswith(b'\n')`
  - L117–122 `LiveGuard.accept(self, sample, page, packet)`
    - L119 raises `ValueError` when `self.receiver.last != sample.number or self.receiver.current['capture'] != sample.at`

### [src/metric_camera.py](../src/metric_camera.py)

Camera coordinates are x right, y down and z forward. Distances in metres.

Imported by — `src/segment_scale.py`.
Direct test imports — `tests/test_metric_camera.py`.

- L5–12 `rays(pixels, intrinsic)`
  - L8 raises `ValueError` when `uv.ndim != 2 or uv.shape[1] != 2 or (not np.isfinite(uv).all()) or (k.shape != (3, 3)) or (not np.isfinite(k).all()) or (min(k[0, 0], k[1, 1])…`
- L15–20 `ground_normal(pitch_deg, roll_deg=0)` — Positive pitch looks down. Positive roll rotates the normal toward image right.
  - L18 raises `ValueError` when `not np.isfinite([pitch, roll]).all() or abs(pitch_deg) > 90`
- L23–32 `ground_points(pixels, intrinsic, normal, height_m)`
  - L25 raises `ValueError` when `n.shape != (3,) or not np.isfinite(n).all() or np.linalg.norm(n) == 0 or (not np.isfinite(height_m)) or (height_m <= 0)`
  - L30 raises `ValueError` when `np.any(denom <= 1e-06)`

### [src/observations.py](../src/observations.py)

Offline second views and image-space temporal agreement.

Local imports — `src/occupancy_grid.py`.
Imported by — `observe.py`, `src/evidence.py`.
Direct test imports — `tests/test_observations.py`.

- L8–16 `registered_pair(first, second, *, age_s, registered, static)` — Caller verifies ground registration and unchanged scene. Reject stale evidence.
  - L10 raises `ValueError` when `registered is not True or static is not True or (not 0 <= age_s <= 0.5) or (first.shape != second.shape) or (first.ndim != 2) or (first.size ==…`
  - L14 raises `ValueError` when `((first != UNKNOWN) & (second != UNKNOWN) & (first != second)).any()`
- L19–28 `agreement(previous, current, old_mask, new_mask)` — Backward optical flow may veto uncertain pixels, never add free ground.
  - L22 raises `ValueError` when `previous.shape != current.shape or old_mask.shape != (h, w) or new_mask.shape != (h, w)`

### [src/obstacle_detection.py](../src/obstacle_detection.py)

Compare fixed-camera RGB frames and localise likely ground contacts.

Local imports — `src/occupancy_grid.py`.
Imported by — `map_ground.py`, `profile_vision.py`.
Direct test imports — `tests/test_mapping.py`, `tests/test_vision_profile.py`, `tests/test_visualization.py`.

- L8–34 `_changes(current, reference)`
  - L11 raises `ValueError` when `current.shape != reference.shape or current.ndim != 3 or current.shape[2] != 3 or (not current.size) or (current.dtype != np.uint8) or…`
- L37–39 `detect_changes(current, reference)` — Return strong colour changes only. For visibility use ground_map.
- L42–105 `ground_map(current, reference, setup, cm_per_cell=5, *, visible=None, pathway=None, support=None)` — Return grid and detailed masks. Optional binary masks use camera coordinates.
  - L47 raises `ValueError` when `current.shape[:2] != setup.image_size[::-1]`
  - L49 raises `ValueError` when `not np.isfinite(cm_per_cell) or cm_per_cell < setup.cm_per_px`
  - L52 raises `ValueError` when `not np.isclose(samples * setup.cm_per_px, cm_per_cell, rtol=1e-08)`
  - L56 raises `ValueError` when `not cols or not rows`
  - L60 raises `ValueError` when `not np.isclose(rows * cm_per_cell, setup.length_cm, rtol=1e-08)`

### [src/occupancy_grid.py](../src/occupancy_grid.py)

Ground masks on a uniform grid. Rows run from entrance to exit.

Imported by — `compare.py`, `coverage_study.py`, `map_ground.py`, `route_demo.py`, `src/experiment.py`, `src/gap_estimation.py`, `src/observations.py`, `src/obstacle_detection.py`, `src/path_assessment.py`, `stress_routes.py`.
Direct test imports — `tests/test_ai_support.py`, `tests/test_mapping.py`, `tests/test_routes.py`.

- L8–18 `build_grid(changes, visible, pathway)` — Combine aligned, binary footprint, visibility and pathway masks.
  - L13 raises `ValueError` when `any((m.ndim != 2 or not m.size or m.shape != masks[0].shape or (not np.isin(m, [0, 1, 255]).all()) for m in masks))`

### [src/openings.py](../src/openings.py)

Horizontal visible runs in image space. Endpoints are half-open pixel boundaries.

Imported by — `outdoor_compare.py`, `outdoor_openings.py`, `outdoor_width.py`.
Direct test imports — `tests/test_openings.py`.

- L7–17 `class Span`
  - Fields `y: int`, `left: int`, `right: int`, `frame_edge: bool`, `obstacle_edges: int`, `width_m: float / None`
  - L16–17 `Span.pixels(self)`
- L20–22 `runs(line)`
- L25–26 `rows(height)`
- L29–52 `openings(mask, depth, focal, boxes=None)`
  - L30 raises `ValueError` when `mask.ndim != 2 or mask.shape != depth.shape or (not np.isfinite(focal)) or (focal <= 0) or (min(mask.shape) < 60) or (not np.isin(mask, (0,…`
- L55–59 `visible_width(observations, *, interior=False)`

### [src/outdoor.py](../src/outdoor.py)

Experimental image-space measurements. These do not drive the live planner.

Imported by — `outdoor_masks.py`, `outdoor_width.py`.
Direct test imports — `tests/test_outdoor_masks.py`.

- L6–15 `fuse(mask, depth)` — Veto unreliable cells and 3x3 depth discontinuities over 25 percent.
  - L9 raises `ValueError` when `z.ndim != 2 or mask.shape != z.shape or (not np.isin(mask, [0, 1]).all())`

### [src/path_assessment.py](../src/path_assessment.py)

Clearance-aware route search on a measured rectangular ground grid.

Local imports — `src/occupancy_grid.py`.
Imported by — `coverage_study.py`, `map_ground.py`, `replay_experiment.py`, `route_demo.py`, `src/evidence.py`, `src/experiment.py`.
Direct test imports — `tests/test_coverage_study.py`, `tests/test_routes.py`, `tests/test_scene_clearance.py`, `tests/test_vision_profile.py`.

- L17–27 `class Assessment`
  - Fields `status: Literal['passable', 'blocked', 'uncertain']`, `required_cm: float`, `route: tuple[Point, ...]`, `bottleneck: Point / None`, `widest_cm: float`, `total_free_cm: float`, `error_cm: float`, `lower_cm: float`, `upper_cm: float`, `cause: str`
- L30–44 `_diameters(blocked, scale)` — Available disc diameters at corners, midpoints and cell centres.
- L47–67 `_search(diameters, required)` — Find a four-connected path from any entrance to any exit point.
- L70–89 `_widest(observed, *, route=True)`
- L92–142 `assess(grid, cm_per_cell: float, width_cm: float, margin_cm: float=0, *, error_cm: float=0) -> Assessment` — Search for the widest observed passage. Margin applies per side, error once to total width.
  - L98 raises `ValueError` when `grid.ndim != 2 or not grid.size or (not np.isin(grid, [FREE, BLOCKED, UNKNOWN]).all())`
  - L102 raises `ValueError` when `not all(map(isfinite, (cm_per_cell, width_cm, margin_cm, required))) or min(cm_per_cell, width_cm) <= 0 or margin_cm < 0`
  - L106 raises `ValueError` when `not isfinite(error_cm) or error_cm < 0`
- L145–147 `find_route(grid, cm_per_cell: float, clearance_cm: float) -> list[Point] / None` — Return a confirmed route in grid units, or None if none is confirmed.

### [src/perspective_transform.py](../src/perspective_transform.py)

Overhead resampling with row zero at the entrance.

Local imports — `src/calibration.py`.
Imported by — `calibrate.py`.
Direct test imports — `tests/test_calibration.py`.

- L8–23 `warp_frame(frame, homography, size_px: tuple[int, int], cm_per_px: float)` — Compose image-to-centimetre mapping with the output scale.
  - L13 raises `ValueError` when `not np.isfinite(cm_per_px) or cm_per_px <= 0`
  - L15 raises `ValueError` when `len(size_px) != 2 or any((type(n) is not int or not 1 <= n < 32767 for n in size_px)) or size_px[0] * size_px[1] > 16000000`
  - L19 raises `ValueError` when `matrix.shape != (3, 3) or not np.isfinite(matrix).all() or np.linalg.matrix_rank(matrix) != 3`
- L26–30 `overhead(frame, setup: Calibration)` — Check resolution on every frame, including frames from a saved setup.
  - L28 raises `ValueError` when `frame is None or frame.shape[:2] != setup.image_size[::-1]`

### [src/phone.py](../src/phone.py)

Small Termux receiver. This module and its public trust data ship in a zipapp.

Local imports — `src/channel.py`, `src/security.py`.
Imported by — `src/phone_link.py`.
Direct test imports — `tests/test_phone.py`.

Command arguments in source order

- L129 `host` — init or the laptop's private IPv4 address
- L130 `--port` · `type=int, default=8443`

- L22–26 `now()`
- L29–35 `initialise(home, export)`
- L38–48 `connect(home, trust, host, port)`
- L51–74 `class Display`
  - L52–58 `Display.__init__(self, trust)`
  - L60–74 `Display.accept(self, packet, challenge, started, received)`
    - L63 raises `ValueError` when `data['challenge'] != challenge or data['config'] != self.config or (self.session is not None and self.session != data['session']) or…`
- L77–82 `show(status, simulation, count)`
- L85–124 `watch(wire, trust, render=show)`
- L127–144 `main()`

### [src/phone_link.py](../src/phone_link.py)

Single paired Android display. Never bind a wildcard interface.

Local imports — `src/phone.py`, `src/security.py`.
Imported by — `desktop.py`, `live.py`.
Direct test imports — `tests/test_phone.py`.

- L15–20 `address(value)`
- L23–100 `class Link`
  - L24–45 `Link.__init__(self, folder, guard, host, port, phone_cert)`
  - L47–49 `Link.__enter__(self)`
  - L51–55 `Link.__exit__(self, *_)`
  - L57–59 `Link.update(self, verified)`
  - L61–71 `Link.response(self, challenge, seq)`
  - L73–100 `Link.serve(self)`

### [src/photo_analysis.py](../src/photo_analysis.py)

Measure candidate horizontal openings from one photograph.

Local imports — `src/walksafe/depth.py`.
Imported by — `photo_gaps.py`.
Direct test imports — `tests/test_photo_analysis.py`.

- L10–17 `_edges(profile, band)` — Locate sharp transitions, grouping neighbouring gradient samples.
- L20–66 `openings(depth: np.ndarray, focal_px: float) -> list[dict]` — Match two opposing depth edges across neighbouring horizontal bands.
  - L22 raises `ValueError` when `not math.isfinite(focal_px) or focal_px <= 0`
  - L24 raises `ValueError` when `depth.ndim != 2 or not np.isfinite(depth).all() or np.any(depth <= 0)`
- L69–93 `analyse(path)` — Read an oriented local photo and produce a report and display images.
  - L80 raises `ValueError` when `min(w, h) < 96`
  - L84 raises `ValueError` when `field.shape != (h, w)`

### [src/predictor.py](../src/predictor.py)

Inference for locally trained M11 checkpoints.

Local imports — `src/segmentation.py`.
Imported by — `ai_review.py`, `boundary_study.py`, `cache_depth.py`, `experiment.py`, `image_audit.py`, `live.py`, `map_ground.py`, `observe.py`, `outdoor_frames.py`, `outdoor_openings.py`, `photo_section.py`, `replay.py`, `secure_live.py`, `segment.py`.

- L7–29 `class Predictor` — Map native RGB frames to free-space and obstacle-region scores.
  - L9–16 `Predictor.__init__(self, checkpoint, device=None)`
  - L19–25 `Predictor.__call__(self, rgb)`
  - L27–29 `Predictor.support(self, rgb)`

### [src/scoring.py](../src/scoring.py)

Reproducible paired scores with explicit denominators.

Imported by — `compare.py`, `score_experiment.py`.
Direct test imports — `tests/test_compare.py`.

- L7–8 `rate(num, total)`
- L11–18 `scores(rows, method)`
- L21–33 `gaps(rows)`
- L36–55 `plot(folder, matches)`
- L58–92 `report(folder, rows, synthetic)`

### [src/section.py](../src/section.py)

Estimate one visible horizontal cross-section from image evidence, never a route.

Imported by — `photo_section.py`, `seoul_benchmark.py`, `width_features.py`.
Direct test imports — `tests/test_evidence.py`, `tests/test_section.py`, `tests/test_seoul_benchmark.py`.

- L9–14 `class Section`
  - Fields `width_m: float`, `scatter_m: float`, `distance_m: float`, `valid_rows: int`, `touches_edge: bool`
- L17–45 `section(depth, mask, focal)` — Sample 11 rows from 60% to 80% frame height with focal length in grid pixels.
  - L20 raises `ValueError` when `depth.ndim != 2 or depth.shape != mask.shape or min(depth.shape) < 60 or (not isfinite(focal)) or (focal <= 0) or (not np.isin(mask, (0,…`
- L48–50 `cached(path)`

### [src/security.py](../src/security.py)

Signed records and exact-byte startup verification for secure live mode.

Imported by — `desktop.py`, `phone_kit.py`, `secure_live.py`, `src/audit.py`, `src/channel.py`, `src/live_guard.py`, `src/phone.py`, `src/phone_link.py`.
Direct test imports — `tests/test_phone.py`, `tests/test_security.py`.

- L11–12 `encode(value)`
- L15–16 `digest(data)`
- L19–20 `sign(key, purpose, data)`
- L23–29 `verify(key, purpose, record)`
- L32–34 `private_file(path, data)`
- L37–41 `generate(folder, name)`
- L44–45 `private(folder, name)`
- L48–49 `public(folder, name)`
- L52–60 `approve(folder, profile, paths)` — Run once during trusted enrolment. Never approve automatically on startup.
- L63–65 `manifest(folder)`
- L68–73 `checked_inputs(folder, paths)`
  - L71 raises `ValueError` when `approved['files'] != {k: digest(v) for k, v in buffers.items()}`

### [src/segment_scale.py](../src/segment_scale.py)

Scale a monocular reconstruction using one known 3D distance.

Local imports — `src/metric_camera.py`.
Imported by — `distance_study.py`, `reference_length.py`.
Direct test imports — `tests/test_segment_scale.py`.

- L6–17 `lengths(pairs, depth, intrinsic)` — Nx2x2 integer (x,y) endpoints. Invalid depth yields a missing length.
  - L9 raises `ValueError` when `uv.ndim != 3 or uv.shape[1:] != (2, 2) or depth.ndim != 2 or (not np.issubdtype(uv.dtype, np.integer)) or np.any(uv < 0) or np.any(uv >=…`
- L20–23 `scaled(values, reference, known_m)`
  - L21 raises `ValueError` when `not np.isfinite([known_m, reference]).all() or min(known_m, reference) <= 0`
- L26–29 `independent(pairs)`
  - L28 raises `ValueError` when `len(np.unique(a, axis=0)) != len(a)`

### [src/segmentation.py](../src/segmentation.py)

Two independent dense outputs. Obstacle annotations are rectangles.

Imported by — `learn.py`, `src/predictor.py`.

- L11–36 `class PathNet`
  - L12–23 `PathNet.__init__(self, pretrained=False)`
  - L25–36 `PathNet.forward(self, rgb)`

### [src/visualization.py](../src/visualization.py)

Project confirmed ground routes into the camera and the assessed grid.

Imported by — `compare.py`, `map_ground.py`, `replay.py`, `walkthrough.py`.
Direct test imports — `tests/test_scene_clearance.py`, `tests/test_visualization.py`.

- L13–21 `project_xy(points, matrix)` — Transform ground (x, y) centimetres to subpixel display coordinates.
  - L19 raises `ValueError` when `not np.isfinite(projected).all() or (abs(projected[:, 2]) < 1e-10).any()`
- L24–50 `draw_assessment(image, decision, matrix, section)` — Draw only on a copy. A dashed line is a measurement, not a route.
  - L41 raises `ValueError` when `not route or tight not in route`
- L53–127 `render(frame, grid, setup, row, decision)` — Return full camera overlay, overhead overlay and a summary for review.

### [src/walksafe/__init__.py](../src/walksafe/__init__.py)

WalkSafe gap detector settings from shahalam22/WalkSafe config.py.



### [src/walksafe/depth.py](../src/walksafe/depth.py)

Adapted from shahalam22/WalkSafe pipeline/depth.py. See README.

Local imports — `src/walksafe/models.py`.
Imported by — `cache_depth.py`, `distance_study.py`, `outdoor_depth.py`, `outdoor_frames.py`, `reference_length.py`, `src/photo_analysis.py`.

- L15–31 `estimate(frame_bgr, H, W, *, return_focal=False)`
- L34–39 `colormap(depth_arr)`

### [src/walksafe/gaps.py](../src/walksafe/gaps.py)

Imported by — `depth_gaps.py`.

- L6–28 `find(depth_arr, H, W)`
- L31–47 `_gap_dict(depth_arr, surface_y, H, W, x1, x2)`

### [src/walksafe/models.py](../src/walksafe/models.py)

Depth-only adaptation of shahalam22/WalkSafe models.py.

Imported by — `cache_depth.py`, `outdoor_frames.py`, `photo_gaps.py`, `src/walksafe/depth.py`.

- L11–35 `load()` — Prefer a local snapshot. Otherwise use the pinned Hugging Face cache.

### [acquire.py](../acquire.py)

Download public research data with checksum verification. Raw data stays local.

Direct test imports — `tests/test_acquire.py`.

Command arguments in source order

- L184 `dataset` · `choices=('mobile', 'seoul')`

- L22–31 `verify(path, size, algo, digest)`
- L34–59 `fetch(job)`
- L62–113 `zenodo(job)` — Resume completed parts of the large archives across interrupted runs.
  - L107 raises `ValueError` when `not verify(temp, size, algo, digest)`
- L116–120 `destination(root, name)`
  - L118 raises `ValueError` when `not path.is_relative_to(root.resolve())`
- L123–155 `check_seoul(folder, expected=514)` — Reconcile source HEIC/JPG names to the exported JPEGs without exposing GPS.
  - L129 raises `ValueError` when `len(rows) != expected or len(names) != len(rows)`
  - L149 raises `ValueError` when `matched.keys() != names.keys()`
- L158–179 `jobs(dataset)`

### [ai_review.py](../ai_review.py)

Offline image/video smoke test and paired development checks for a frozen model.

Local imports — `compare.py`, `map_ground.py`, `prepare.py`, `replay.py`, `segment.py`, `src/predictor.py`.

- L16–26 `validate(media, expected)`
- L29–49 `smoke(model, folder)`
  - L34 raises `ValueError` when `len(names) < 2`
  - L47 raises `ValueError` when `cv2.imread(str(folder / 'still' / 'overlay.png')).shape[:2] != (2276, 1280)`
- L52–68 `paired(model, folder)`

### [boundary_study.py](../boundary_study.py)

M14.2. Run Mobile inference and refine all Seoul masks with their RGB photographs.

Local imports — `cache_depth.py`, `prepare.py`, `segment.py`, `src/boundary.py`, `src/predictor.py`, `width_audit.py`.

- L14–28 `mobile()`
- L31–37 `one(index)`

### [cache_depth.py](../cache_depth.py)

Cache image evidence only. No reference dimensions enter the models.

Local imports — `prepare.py`, `segment.py`, `src/predictor.py`, `src/walksafe/depth.py`, `src/walksafe/models.py`.
Imported by — `boundary_study.py`, `height_study.py`, `outdoor_data.py`, `outdoor_openings.py`, `outdoor_width.py`, `photo_section.py`, `seoul_benchmark.py`, `width_audit.py`, `width_calibration.py`, `width_features.py`.
Direct test imports — `tests/test_seoul_benchmark.py`.

- L16–31 `check_manifest(cache=CACHE, manifest=DATA / 'seoul/pairs.csv')` — Bind index-based predictions to the same ordered archive members.
  - L20 raises `ValueError` when `len(names) != 514 or len(set(names)) != len(names)`
- L34–42 `infer(rgb, model)`
- L45–68 `generate()`

### [calibrate.py](../calibrate.py)

Calibrate a fixed view, or run the independent synthetic ground example.

Local imports — `src/calibration.py`, `src/perspective_transform.py`.
Imported by — `live.py`, `map_ground.py`, `replay.py`, `secure_live.py`, `segment.py`.
Direct test imports — `tests/test_calibration.py`, `tests/test_scale_check.py`.

Command arguments in source order

- L189 `--demo` · `action='store_true'`
- L190 `--photo` · `type=Path`
- L191 `--setup` · `type=Path`

- L18–32 `fixture()` — Render a 200 x 300 cm plane by ray coordinates, without the fitted matrix.
- L35–70 `comparison(image, result, setup)` — Keep presentation labels separate from the scaled image.
- L73–80 `export(image, setup)`
- L83–85 `read_image(path)`
- L88–183 `window()`

### [camera_audit.py](../camera_audit.py)

Count metadata without retaining locations, identifiers or frame-level EXIF.

Imported by — `height_study.py`, `scale_decisions.py`.

- L16–21 `count(image, stats)`
- L24–41 `audit()`
  - L39 raises `ValueError` when `(mobile['images'], seoul['images']) != (994, 514)`

### [check_review.py](../check_review.py)

Local Review-1 checks. Never uploads files or opens the recording link.

Direct test imports — `tests/test_review.py`.

Command arguments in source order

- L48 `video` · `type=Path`
- L49 `pdf` · `type=Path`

- L10–18 `drive_video(uri)`
- L21–22 `duration_ok(seconds)`
- L25–34 `video_duration(path)`
- L37–43 `check_pdf(path)`
- L46–58 `main()`

### [compare.py](../compare.py)

Run summed-width and connected-route checks on identical saved maps.

Local imports — `map_ground.py`, `src/occupancy_grid.py`, `src/scoring.py`, `src/visualization.py`.
Imported by — `ai_review.py`, `walkthrough.py`.
Direct test imports — `tests/test_compare.py`, `tests/test_prototype.py`.

Command arguments in source order

- L121 `--manifest` · `type=Path` — Local filled trial manifest

- L15–30 `compare(grid, cell=5, width=70, margin=10, extra=0)`
- L33–51 `examples()`
- L54–59 `development(folder)`
- L62–82 `trial_rows(manifest)`
- L85–101 `paired_maps(folder)`
- L104–116 `run(folder, manifest=None)`
  - L107 raises `ValueError` when `not rows`

### [config/__init__.py](../config/__init__.py)

Shared configuration for the pathway assessment prototype.



### [config/settings.py](../config/settings.py)

Illustrative values for the starter check.

Imported by — `depth_gaps.py`.


### [coverage_study.py](../coverage_study.py)

Exploratory follow-up. The frozen protocol and deployed thresholds are unchanged.

Local imports — `src/experiment.py`, `src/occupancy_grid.py`, `src/path_assessment.py`.
Direct test imports — `tests/test_coverage_study.py`.

- L13–20 `combine(first, second)` — Only for aligned observations of the same static ground, never consecutive scenes.
  - L15 raises `ValueError` when `first.shape != second.shape or first.ndim != 2 or (not all((np.isin(a, [FREE, BLOCKED, UNKNOWN]).all() for a in (first, second))))`
  - L18 raises `ValueError` when `((first != UNKNOWN) & (second != UNKNOWN) & (first != second)).any()`
- L23–44 `study()`
- L47–67 `summary(rows)`

### [depth_gaps.py](../depth_gaps.py)

Run the WalkSafe baseline on a metric depth map or two simulated layouts.

Local imports — `config/settings.py`, `src/walksafe/gaps.py`.
Direct test imports — `tests/test_depth_gaps.py`.

Command arguments in source order

- L40 `depth` · `type=Path, nargs='?'` — 2D .npy depth in metres
- L41 `--clearance-cm` · `type=float, default=EXAMPLE_CLEARANCE_CM`

- L13–26 `estimate(depth: np.ndarray) -> list[dict]` — Reject invalid input and ambiguous full-frame detections.
  - L15 raises `ValueError` when `depth.ndim != 2 or not depth.size or depth.dtype.kind not in 'fiu'`
  - L18 raises `ValueError` when `not np.isfinite(depth).all() or np.any(depth <= 0)`
  - L21 raises `ValueError` when `w < CFG['gap_min_width_px']`
  - L24 raises `ValueError` when `any((g['width_px'] == w for g in candidates))`
- L29–35 `examples()` — Simulate the same total opening in one or two intervals.
- L38–69 `main() -> None`

### [desktop.py](../desktop.py)

Local launcher. All live actions use the mandatory authenticated viewer.

Local imports — `src/phone_link.py`, `src/security.py`.
Direct test imports — `tests/test_desktop.py`.

- L32–57 `command(mode, benchmark=False, *, profile=None, phone=None)`
  - L33 raises `ValueError` when `mode not in MODES`
  - L35 raises `ValueError` when `phone and mode not in ('simulate', 'paired')`
- L60–62 `label(parent, text, size=11, colour=INK, bold=False, **kw)`
- L65–68 `button(parent, title, action, bg=TEAL, fg=WHITE)`
- L71–82 `schematic(canvas)`
- L85–271 `class Desktop`
  - L86–138 `Desktop.__init__(self, root)`
  - L140–168 `Desktop.select(self, mode)`
  - L170–189 `Desktop.pick_phone(self)`
  - L191–215 `Desktop.pick_profile(self)`
  - L217–221 `Desktop.write(self, text)`
  - L223–240 `Desktop.launch(self, tool=None)`
  - L242–251 `Desktop.worker(self, args)`
  - L253–265 `Desktop.poll(self)`
  - L267–271 `Desktop.close(self)`

### [distance_study.py](../distance_study.py)

M15.5. Compare real camera models on disjoint reference and scoring segments.

Local imports — `src/segment_scale.py`, `src/walksafe/depth.py`, `stereo_data.py`.
Direct test imports — `tests/test_distance_study.py`.

- L14–20 `grid(h, w)`
- L23–26 `depth_from_disp(d, focal, baseline, offset)`
- L29–39 `stereo_map(left, right)`
- L42–67 `compare(scene)`
  - L56 raises `ValueError` when `not len(candidates)`
- L70–82 `summarize(rows)`
  - L73 raises `ValueError` when `not matched`

### [experiment.py](../experiment.py)

Run M12.5. Add --ai for the separate M11 transfer experiment.

Local imports — `src/experiment.py`, `src/predictor.py`.

Command arguments in source order

- L65 `--ai` · `action='store_true'`
- L66 `--out` · `type=Path, default=Path('results/M12/run')`

- L16–60 `run(folder, ai=False)`
  - L59 raises `RuntimeError` when `any((row[n] == 'unassessable' for row in rows for n in names))`

### [height_study.py](../height_study.py)

Reuse M14 endpoints and plane normal. Change only the camera-to-plane distance.

Local imports — `cache_depth.py`, `camera_audit.py`, `seoul_benchmark.py`, `src/ground_plane.py`, `width_audit.py`, `width_calibration.py`.
Imported by — `scale_decisions.py`.

- L17–27 `unit_width(row)`
  - L23 raises `ValueError` when `beta is None`
- L30–44 `study()`

### [image_audit.py](../image_audit.py)

Frozen image audit. No metric route or navigation decisions.

Local imports — `prepare.py`, `segment.py`, `src/predictor.py`.
Direct test imports — `tests/test_image_audit.py`.

- L16–18 `ranks(values)`
- L21–28 `span(mask)` — Median longest contiguous visible run in the lower middle of the frame.
- L31–32 `preview(name, rgb, scores)`
- L35–59 `mobile(model)`
- L62–82 `seoul(model)`

### [learn.py](../learn.py)

Train, select on validation, then evaluate once on a separate video split.

Local imports — `prepare.py`, `src/segmentation.py`.
Direct test imports — `tests/test_learning.py`.

Command arguments in source order

- L112 `mode` · `choices=('baseline', 'train', 'test')`
- L113 `--epochs` · `type=int, default=15`
- L114 `--scratch` · `action='store_true'`

- L20–24 `load(split, device)`
- L27–29 `counts(pred, target)`
- L32–39 `metrics(data)`
- L43–55 `evaluate(net, sample, prior=None)`
- L58–59 `save(name, result)`
- L62–107 `fit(train, val, epochs, device, pretrained)`
- L110–139 `main()`

### [live.py](../live.py)

Live fixed-camera review. No frames are written to disk.

Local imports — `calibrate.py`, `map_ground.py`, `replay.py`, `src/benchmark.py`, `src/live_guard.py`, `src/phone_link.py`, `src/predictor.py`.
Imported by — `secure_live.py`.
Direct test imports — `tests/test_live.py`, `tests/test_security.py`.

Command arguments in source order

- L395 `--phone-host` — Laptop private IPv4 address for a paired display
- L396 `--phone-port` · `type=int, default=8443`
- L397 `--phone-cert` · `type=Path`
- L398 `--folder` · `type=Path`
- L399 `--headless` · `action='store_true'`
- L400 `--camera` · `type=int`
- L401 `--setup` · `type=Path`
- L402 `--change-only` · `action='store_true', default=None` — Veto only newly lost AI support
- L403 `--model` · `type=Path`
- L404 `--empty` · `type=Path`
- L405 `--ground` · `type=float, nargs=2`
- L406 `--seconds` · `type=float, default=0`
- L407 `--simulate` · `action='store_true'` — Use a paced synthetic camera
- L408 `--benchmark` · `action='store_true'` — Measure 60 seconds after warmup
- L409 `--private` · `action='store_true'` — Hide diagnostic camera image
- L411 `'--' + key` · `type=float`

- L26–29 `class Sample`
  - Fields `number: int`, `at: float`, `rgb: np.ndarray`
- L32–68 `class Camera` — One producer, one replaceable slot. Never queue old camera images.
  - L34–39 `Camera.__init__(self, index, size)`
  - L41–64 `Camera.capture(self)`
  - L66–68 `Camera.close(self)`
- L71–72 `stale(sample, at)`
- L75–98 `class SimulatedCamera` — Paced input with a textured, stationary background for timing checks.
  - L77–98 `SimulatedCamera.capture(self)`
- L101–127 `class Alignment` — Require distributed matching landmarks before trusting the fixed reference.
  - L103–105 `Alignment.__init__(self, ref)`
  - L107–127 `Alignment.check(self, frame)`
- L130–154 `class Session`
  - L131–135 `Session.__init__(self, setup, ref, settings)`
    - L132 raises `ValueError` when `setup.image_size != ref.shape[1::-1]`
  - L137–154 `Session.process(self, sample, timings=None, *, status_only=False, outcome=None)`
- L157–160 `diagnostic(ref, settings)`
- L163–173 `class Recovery` — Retry a temporarily obscured view only against the original reference.
  - L165–166 `Recovery.__init__(self)`
  - L168–173 `Recovery.check(self, reason)`
- L176–181 `panel(message, image=None)`
- L184–188 `load_predictor(path)`
- L191–192 `predict_support(rgb)`
- L195–209 `class LivePredictor` — Keep PyTorch on the main thread of a dedicated inference process.
  - L197–203 `LivePredictor.__init__(self, path)`
  - L205–206 `LivePredictor.support(self, rgb)`
  - L208–209 `LivePredictor.close(self)`
- L212–219 `run(args)`
- L222–390 `display(args, guard, data, phone)`
- L393–430 `main()`

### [map_ground.py](../map_ground.py)

Map and visualise fixed-camera route assessments.

Local imports — `calibrate.py`, `src/gap_estimation.py`, `src/obstacle_detection.py`, `src/occupancy_grid.py`, `src/path_assessment.py`, `src/predictor.py`, `src/visualization.py`.
Imported by — `ai_review.py`, `compare.py`, `live.py`, `profile_vision.py`, `replay.py`, `secure_live.py`, `walkthrough.py`.
Direct test imports — `tests/test_ai_support.py`, `tests/test_mapping.py`, `tests/test_replay.py`, `tests/test_scene_clearance.py`, `tests/test_visualization.py`.

Command arguments in source order

- L174 `--demo` · `action='store_true'`
- L175 `--limits` · `action='store_true'` — Simulate 85, 90 and 95 cm openings
- L177 `'--' + key` · `type=Path`
- L178 `--change-only` · `action='store_true'` — Veto only newly lost AI support
- L179 `--model` · `type=Path` — Optional AI support for a fixed camera pair
- L180 `--cell` · `type=float, default=5`
- L181 `--width` · `type=float, default=70` — Chair width in cm
- L182 `--margin` · `type=float, default=10` — Extra cm on each side
- L183 `--extra-error` · `type=float, default=0` — Additional whole-width error in cm beyond grid uncertainty

- L26–51 `fixture(scene)` — Independent perspective drawing. Box contact is 100 cm from the entrance.
- L54–59 `move_box(edge, reference, shift)` — Translate just the synthetic box, leaving the original path edges intact.
- L62–81 `assess_map(grid, cell, width, margin, extra_error=0)` — Preserve the map orientation and export route points in ground centimetres.
  - L64 raises `ValueError` when `not np.isfinite(extra_error) or extra_error < 0`
- L84–92 `class FrameAnalysis`
  - Fields `grid: np.ndarray`, `detail: np.ndarray`, `rows: list`, `row: dict`, `decision: dict`, `camera: Image.Image`, `overhead: Image.Image`, `preview: Image.Image`
- L95–122 `analyse_frame(frame, ref, setup, name, cell, visible=None, pathway=None, *, width=70, margin=10, extra_error=0, timings=None, predictor=None, change_only=False) -> FrameAnalysis`
- L125–150 `run(frame, ref, setup, folder, name, cell, visible=None, pathway=None, *, width=70, margin=10, extra_error=0, summary=None, predictor=None,…)`
- L153–169 `example(folder, width=70, margin=10, extra_error=0, *, scenes=SCENES)`
- L172–241 `main()`

### [measure.py](../measure.py)

Mark a reference rectangle and a gap on a local PNG or the demo scene.

Local imports — `src/ground_measurement.py`.

- L13–88 `main() -> None`

### [observe.py](../observe.py)

Evaluate temporal masks on real frames and registered pairs on static simulations.

Local imports — `prepare.py`, `src/experiment.py`, `src/observations.py`, `src/predictor.py`.

- L12–36 `mobile()`
- L39–53 `simulation()`

### [outdoor_compare.py](../outdoor_compare.py)

Frame-level visual restriction labels, not physical passage decisions.

Local imports — `outdoor_masks.py`, `src/openings.py`, `stress_routes.py`.
Imported by — `study_access.py`.
Direct test imports — `tests/test_outdoor_compare.py`.

- L16–29 `connected(band)` — Largest integer pixel radius with 4-connected top-bottom support.
- L32–41 `features(mask, z)`
- L44–51 `sample(split)`
- L54–61 `confusion(rows, method, threshold)`
- L64–74 `select(rows, method)`
- L77–83 `auc(rows, method)` — Proportion of clear/constrained pairs ordered correctly, half credit for ties.
- L86–106 `run()`

### [outdoor_data.py](../outdoor_data.py)

Retrieve the official ETH3D two-view training files to the ignored dataset tree.

Local imports — `cache_depth.py`, `outdoor_frames.py`, `stereo_data.py`.
Imported by — `outdoor_depth.py`, `outdoor_frames.py`, `outdoor_masks.py`, `outdoor_width.py`.

- L14–33 `fetch(name)`
  - L27 raises `ValueError` when `published.exists() and digest != json.loads(published.read_text())['sha256'][name]`
- L36–40 `acquire()`
- L43–48 `scenes()`
  - L46 raises `ValueError` when `len(selected) != 17`
- L51–69 `load(folder)`
  - L62 raises `ValueError` when `any((a is None or a.shape != shape for a in (left, right, mask, disp))) or not np.isfinite([b, f, offset]).all() or min(f, b) <= 0 or (offset…`
  - L66 raises `ValueError` when `not valid.any()`
- L72–99 `verify()`
  - L91 raises `ValueError` when `check_manifest() != original['members_sha256']`

### [outdoor_depth.py](../outdoor_depth.py)

M16.2. Compare single-image and stereo depth on the same reference pixels.

Local imports — `outdoor_data.py`, `src/walksafe/depth.py`.
Direct test imports — `tests/test_outdoor_depth.py`.

- L10–16 `stereo(left, right, bf)`
- L19–22 `errors(ref, estimate, mask)`
- L25–31 `compare(ref, mono, pair)`
- L34–40 `summarize(rows)`

### [outdoor_frames.py](../outdoor_frames.py)

Read only predeclared outdoor scenes. Cache predictions without class targets.

Local imports — `outdoor_data.py`, `prepare.py`, `src/predictor.py`, `src/walksafe/depth.py`, `src/walksafe/models.py`.
Imported by — `outdoor_data.py`, `outdoor_masks.py`.

- L15–24 `mobile(split)`
  - L22 raises `ValueError` when `len(rows) != len(meta) or len(rows) != {'val': 99, 'test': 143}[split]`
- L27–57 `cache()`

### [outdoor_masks.py](../outdoor_masks.py)

Measure floor and boundary agreement. Keep Mobile and Seoul evidence separate.

Local imports — `outdoor_data.py`, `outdoor_frames.py`, `src/boundary.py`, `src/outdoor.py`.
Imported by — `outdoor_compare.py`, `outdoor_openings.py`, `study_access.py`.

- L13–24 `frames(split)`
- L27–39 `evaluate(split)`

### [outdoor_openings.py](../outdoor_openings.py)

Evaluate visible boundaries in pixels and show inferred spans locally.

Local imports — `cache_depth.py`, `outdoor_masks.py`, `prepare.py`, `src/openings.py`, `src/predictor.py`.

Command arguments in source order

- L78 `--photo`

- L12–45 `compare(split)`
- L48–73 `preview(photo)`
  - L55 raises `ValueError` when `rgb is None`
  - L68 raises `OSError` when `not cv2.imwrite(str(OUT / 'openings.png'), image)`

### [outdoor_report.py](../outdoor_report.py)

Generate the outdoor comparison from aggregate JSON. Standard library only.

Direct test imports — `tests/test_outdoor_compare.py`.

Command arguments in source order

- L82 `--published` · `action='store_true'`

- L11–77 `render(folder)`

### [outdoor_width.py](../outdoor_width.py)

M16.5. Width error on Seoul with the unchanged M14 split and missing-data policy.

Local imports — `cache_depth.py`, `outdoor_data.py`, `seoul_benchmark.py`, `src/openings.py`, `src/outdoor.py`, `width_calibration.py`, `width_report.py`.
Direct test imports — `tests/test_outdoor_width.py`.

- L19–29 `observations()`
- L32–48 `evaluate(data)`

### [phone_kit.py](../phone_kit.py)

Export a profile-specific Android receiver containing public information only.

Local imports — `src/live_guard.py`, `src/security.py`.
Direct test imports — `tests/test_phone.py`.

Command arguments in source order

- L29 `--folder` · `type=Path, default=Path.home() / '.pathway-simulation'`
- L30 `--output` · `type=Path, default=Path('results/pathway.pyz')`

- L10–24 `build(folder, output)`
  - L13 raises `ValueError` when `not profile['simulate'] and (not {'setup', 'empty'} <= approved['files'].keys())`
- L27–34 `main()`

### [photo_gaps.py](../photo_gaps.py)

Local photo picker and CLI for the WalkSafe depth baseline.

Local imports — `src/photo_analysis.py`, `src/walksafe/models.py`.

Command arguments in source order

- L127 `photos` · `type=Path, nargs='*'`

- L19–54 `process(path: Path)`
- L57–122 `window()`

### [photo_section.py](../photo_section.py)

Inspect a single visible section. Do not infer a pass or a route.

Local imports — `cache_depth.py`, `prepare.py`, `src/predictor.py`, `src/section.py`.

Command arguments in source order

- L16 `photo`


### [prepare.py](../prepare.py)

Build aligned RGB, walkable-area and obstacle-box region targets.

Imported by — `ai_review.py`, `boundary_study.py`, `cache_depth.py`, `image_audit.py`, `learn.py`, `observe.py`, `outdoor_frames.py`, `outdoor_openings.py`, `photo_section.py`, `segment.py`, `seoul_benchmark.py`, `study_access.py`, `width_calibration.py`.
Direct test imports — `tests/test_prepare.py`.

- L18–39 `rasterize(image, annotations)`
  - L37 raises `ValueError` when `not masks[0].any()`
- L42–49 `convert(item)`
  - L46 raises `ValueError` when `bgr is None or bgr.shape[:2] != (image['height'], image['width'])`
- L52–92 `build()`
  - L56 raises `ValueError` when `len(rows) != 994 or len({r['image'] for r in rows}) != len(rows)`

### [profile_vision.py](../profile_vision.py)

Time vision kernels and check output equivalence against an earlier run.

Local imports — `map_ground.py`, `src/obstacle_detection.py`, `study_access.py`.
Direct test imports — `tests/test_vision_profile.py`.

Command arguments in source order

- L76 `--baseline` · `action='store_true'`

- L19–26 `mobile_pairs()`
- L29–49 `measure(fn, inputs, repeats)`
- L52–57 `check(report, baseline)`
  - L53 raises `ValueError` when `set(report) != set(baseline)`
- L60–71 `run()`

### [reference_length.py](../reference_length.py)

Estimate a distance using an identified reference object. Research use only.

Local imports — `src/segment_scale.py`, `src/walksafe/depth.py`.

Command arguments in source order

- L14 `photo` · `type=Path`
- L15 `--reference` · `type=int, required=True, nargs=4`
- L16 `--metres` · `type=float, required=True`
- L17 `--target` · `type=int, required=True, nargs=4`

- L12–33 `main()`

### [replay.py](../replay.py)

Offline route assessment for fixed-camera recordings at a nominal constant rate.

Local imports — `calibrate.py`, `map_ground.py`, `src/predictor.py`, `src/visualization.py`.
Imported by — `ai_review.py`, `live.py`, `segment.py`, `walkthrough.py`.
Direct test imports — `tests/test_replay.py`.

Command arguments in source order

- L173 `--demo` · `action='store_true'`
- L174 `--video` · `type=Path`
- L175 `--open` · `action='store_true'` — Open the finished review on Windows
- L176 `--change-only` · `action='store_true'` — Veto only newly lost AI support
- L177 `--model` · `type=Path`
- L178 `--empty` · `type=Path`
- L179 `--setup` · `type=Path`
- L181 `'--' + key` · `type=float, default=default` — Centimetres

- L21–25 `writer(path, codec, fps, size)`
  - L23 raises `OSError` when `not stream.isOpened()`
- L28–46 `simulate(folder)` — Record a moving box, recovery and a covered lens. Drop slot 5 on replay.
- L49–60 `unavailable(label, cause, reason)`
- L63–100 `frames(cap, fps, drops)` — Yield timeline slots, inserting blanks for gaps in the source timestamps.
- L103–116 `evaluate(frame, fault, ref, setup, label, **settings)`
- L119–167 `replay(video, ref, setup, folder, *, cell=5, width=70, margin=10, extra_error=0, drops=(), predictor=None, change_only=False)`
  - L120 raises `ValueError` when `ref.shape != (*setup.image_size[::-1], 3)`
- L170–205 `main()`

### [replay_experiment.py](../replay_experiment.py)

Build a standalone paired viewer from the public M12 results.

Local imports — `score_experiment.py`, `src/experiment.py`, `src/path_assessment.py`.
Direct test imports — `tests/test_replay_experiment.py`.

- L15–38 `pairs()`

### [report_evidence.py](../report_evidence.py)

Create a shareable M13 Markdown comparison from aggregate measurements only.

Imported by — `run_evidence.py`.
Direct test imports — `tests/test_report_evidence.py`.

- L8–9 `fraction(n, total)`
- L12–94 `render(root)`

### [route_demo.py](../route_demo.py)

Edit a measured example pathway and inspect clearance from top to bottom.

Local imports — `src/occupancy_grid.py`, `src/path_assessment.py`.
Direct test imports — `tests/test_routes.py`.

- L18–32 `layout(name)`
- L35–117 `class Demo`
  - L36–82 `Demo.__init__(self, root)`
  - L84–88 `Demo.paint(self, event)`
  - L90–92 `Demo.reset(self, event=None)`
  - L94–117 `Demo.draw(self, *_)`

### [run_evidence.py](../run_evidence.py)

Reproduce the offline M13 comparison. Raw data and checkpoints remain local.

Local imports — `report_evidence.py`.

Command arguments in source order

- L14 `--published` · `action='store_true'` — Rebuild the report from committed aggregates without models or images.

- L12–29 `main()`

### [run_width.py](../run_width.py)

Run the offline width study or reproduce its report from published numbers.

Local imports — `width_report.py`.

Command arguments in source order

- L12 `--published` · `action='store_true'`


### [scale_decisions.py](../scale_decisions.py)

M15.6 · Width thresholds for assumed mounting heights. No route inference.

Local imports — `camera_audit.py`, `height_study.py`, `seoul_benchmark.py`, `width_report.py`.
Direct test imports — `tests/test_scale_decisions.py`.

- L12–32 `evaluate(rows)`
- L35–44 `run()`
  - L40 raises `ValueError` when `len(rows) != 514`

### [scale_report.py](../scale_report.py)

Reproduce the M15 summary from aggregate results.

Direct test imports — `tests/test_scale_decisions.py`.

Command arguments in source order

- L63 `--published` · `action='store_true'`

- L11–58 `render(folder)`

### [score_experiment.py](../score_experiment.py)

Score the complete, paired M12 run without rerunning inference.

Local imports — `src/experiment.py`, `src/scoring.py`.
Imported by — `replay_experiment.py`.
Direct test imports — `tests/test_experiment_scores.py`.

- L14–19 `paired(rows, baseline)`
- L22–58 `report(rows)`
  - L24 raises `ValueError` when `len(rows) != len(expected) or any((any((str(value) != r[key] for key, value in data.items())) for r, (data, _) in zip(rows, expected)))`

### [secure_live.py](../secure_live.py)

Pair devices, verify logs or run the compact authenticated status display.

Local imports — `calibrate.py`, `live.py`, `map_ground.py`, `src/audit.py`, `src/channel.py`, `src/live_guard.py`, `src/predictor.py`, `src/security.py`.
Direct test imports — `tests/test_security.py`.

Command arguments in source order

- L151 `action` · `choices=['pair', 'run', 'verify']`
- L152 `--folder` · `type=Path`
- L153 `--simulate` · `action='store_true'`
- L154 `--headless` · `action='store_true'`
- L155 `--seconds` · `type=float, default=0`
- L156 `--camera` · `type=int`
- L157 `--cell` · `type=float`
- L158 `--extra-error` · `type=float`
- L159 `--change-only` · `action='store_true'`
- L160 `--width` · `type=float`
- L161 `--margin` · `type=float`
- L163 `'--' + name` · `type=Path`

- L26–72 `producer(sock, folder, paths, seconds)`
- L75–111 `monitor(wire, receiver, audit, headless)`
- L114–146 `run(folder, paths, seconds, headless)`
  - L144 raises `RuntimeError` when `worker.exitcode and (headless or not count)`
- L149–202 `main()`

### [segment.py](../segment.py)

Visualise learned image evidence without asserting metric clearance.

Local imports — `calibrate.py`, `prepare.py`, `replay.py`, `src/predictor.py`.
Imported by — `ai_review.py`, `boundary_study.py`, `cache_depth.py`, `image_audit.py`.
Direct test imports — `tests/test_acquire.py`, `tests/test_segment.py`.

Command arguments in source order

- L100 `--pick` · `action='store_true'` — Choose a local image or video
- L101 `--seoul` · `type=int` — Verified local Seoul row, starting at 1
- L102 `--image` · `type=Path`
- L103 `--video` · `type=Path`
- L104 `--model` · `type=Path, default=DATA / 'model' / 'best.pt'`

- L19–32 `overlay(rgb, scores)`
- L35–47 `seoul_frame(index, root=DATA / 'seoul')` — Read one verified archive member. The measured width never enters inference.
  - L40 raises `ValueError` when `not 1 <= index <= len(rows)`
- L50–94 `process(predictor, folder, image=None, video=None, seoul=None)`

### [seoul_benchmark.py](../seoul_benchmark.py)

M13.4. Fit only on archive 1. Preserve unavailable predictions and residuals.

Local imports — `cache_depth.py`, `prepare.py`, `src/evidence.py`, `src/section.py`.
Imported by — `height_study.py`, `outdoor_width.py`, `scale_decisions.py`, `width_audit.py`, `width_comparison.py`.
Direct test imports — `tests/test_seoul_benchmark.py`.

- L16–21 `errors(residuals)`
- L24–36 `evaluate(rows, baseline, factors)`
- L39–58 `benchmark(records)`
- L61–81 `read_records()`
  - L65 raises `ValueError` when `Counter((r['archive'] for r in pairs)) != expected or len({r['filename'] for r in pairs}) != 514`
  - L79 raises `ValueError` when `len(versions) != 1`

### [stereo_data.py](../stereo_data.py)

M15.4. Local Middlebury 2014 training subset, full resolution perfect pairs.

Imported by — `distance_study.py`, `outdoor_data.py`.
Direct test imports — `tests/test_stereo_data.py`.

- L17–27 `read_pfm(path)`
- L30–42 `load(scene)`
  - L38 raises `ValueError` when `any((img is None or img.shape[:2] != shape for img in (left, right))) or disp.shape != shape or k.shape != (3, 3) or (not np.isfinite(k).all())…`
- L45–73 `fetch(scene)`

### [stress_routes.py](../stress_routes.py)

Repeated matched decisions with controlled measurement perturbations.

Local imports — `src/evidence.py`, `src/experiment.py`, `src/occupancy_grid.py`.
Imported by — `outdoor_compare.py`, `study_access.py`, `width_report.py`.
Direct test imports — `tests/test_stress_routes.py`.

- L19–30 `classify(grid, width, residual, second=None)`
- L33–50 `noisy()`
- L53–65 `original()`
- L68–77 `score(rows)`
- L80–86 `export(name, rows)`

### [study_access.py](../study_access.py)

M17 offline visual classification. Keep image-level data outside Git.

Local imports — `outdoor_compare.py`, `outdoor_masks.py`, `prepare.py`, `stress_routes.py`.
Imported by — `profile_vision.py`.
Direct test imports — `tests/test_access.py`.

Command arguments in source order

- L364 `action` · `choices=actions, nargs='?'`
- L365 `--photo`

- L19–23 `save(name, value)`
- L26–40 `outdoor(rows)`
- L43–48 `metadata()`
  - L46 raises `ValueError` when `[len(groups[s]) for s in SPLITS] != [571, 99, 143]`
- L51–56 `decode(row)`
  - L54 raises `ValueError` when `frame is None or frame.shape[:2] != (int(row['height']), int(row['width']))`
- L59–61 `images(rows)`
- L64–73 `profile(rows)`
- L76–94 `audit()`
- L100–103 `unit(x)`
  - L101 raises `ValueError` when `x.ndim != 2 or not np.isfinite(x).all()`
- L106–127 `descriptors(rgb, device=None)`
  - L109 raises `ValueError` when `rgb.dtype != np.uint8 or rgb.shape[1:] != (H, W, 3) or (not len(rgb))`
- L130–136 `fingerprint(rows)`
- L139–154 `extract()`
- L157–161 `load_features(rows, split)`
- L164–173 `ridge(x, y)` — Balanced squared loss with unit ridge penalty and an unpenalised intercept.
  - L166 raises `ValueError` when `not set(y.tolist()) == {0, 1} or not np.isfinite(x).all()`
- L176–182 `held_out(x, y, groups)`
- L185–194 `metrics(y, calls)`
  - L186 raises `ValueError` when `not len(y) or not np.isin(y, [0, 1]).all() or y.shape != calls.shape`
- L197–210 `choose(y, scores)`
  - L198 raises `ValueError` when `not np.isfinite(scores).all() or set(y.tolist()) != {0, 1}`
- L213–214 `classify(scores, threshold)`
- L217–218 `labels(rows)`
- L221–235 `fit()`
- L238–243 `rank_auc(y, scores)`
- L246–255 `breakdown(rows, scores, threshold)`
- L258–269 `locked_model()`
- L272–293 `evaluate()`
- L296–298 `scene_family(row)`
- L301–320 `sensitivity()`
- L323–337 `predict(path)`
  - L333 raises `ValueError` when `not np.isfinite(score).all()`
- L340–357 `reproduce()` — Fail closed on different published counts or changed route behaviour.

### [validate_scale.py](../validate_scale.py)

M5.2. Compare six independent tape measurements with a calibrated view.

Local imports — `src/calibration.py`.
Direct test imports — `tests/test_scale_check.py`.

- L18–33 `check_span(setup, rows, a, b, actual)` — Coordinates are pixels on the full-resolution overhead image.
  - L20 raises `ValueError` when `len(rows) >= 6 or not isfinite(actual) or actual <= 0 or (a == b)`
  - L27 raises `ValueError` when `any(({a, b} == {(r['x1'], r['y1']), (r['x2'], r['y2'])} for r in rows))`
- L36–51 `save_results(path, setup, rows, image)`
  - L37 raises `ValueError` when `len(rows) != 6`
- L54–150 `main()`

### [walkthrough.py](../walkthrough.py)

Produce a synthetic, camera-free presentation of the development checks.

Local imports — `compare.py`, `map_ground.py`, `replay.py`, `src/visualization.py`.
Direct test imports — `tests/test_prototype.py`.

Command arguments in source order

- L119 `--width` · `type=float, default=70`
- L120 `--margin` · `type=float, default=10`
- L121 `--review` · `action='store_true'`

- L17–28 `title_page(title, subtitle, rows)`
- L31–51 `staggered(settings)`
- L54–70 `evidence_pages()`
- L73–114 `produce(folder, width=70, margin=10, *, review=False)`

### [width_audit.py](../width_audit.py)

M14.1 · Validate M13 cache identity and inspect archive 1 independently.

Local imports — `cache_depth.py`, `seoul_benchmark.py`.
Imported by — `boundary_study.py`, `height_study.py`, `width_calibration.py`, `width_features.py`.

- L14–26 `audit(records)`

### [width_calibration.py](../width_calibration.py)

M14.4. Calibrate only on archive 1, separating fit and interval rows.

Local imports — `cache_depth.py`, `prepare.py`, `width_audit.py`, `width_features.py`.
Imported by — `height_study.py`, `outdoor_width.py`, `width_comparison.py`, `width_report.py`.
Direct test imports — `tests/test_width_calibration.py`.

- L13–17 `positive(text)`
  - L15 raises `ValueError` when `not isfinite(value) or value <= 0`
- L20–38 `records()`
  - L21 raises `ValueError` when `check_manifest() != json.loads((OUT / 'boundary.json').read_text())['members_sha256']`
  - L27 raises `ValueError` when `len(features) != 514`
- L41–45 `predict(row, model)`
- L48–67 `fit(rows)`

### [width_comparison.py](../width_comparison.py)

Report all estimates, the common subset and the specified head-to-head comparison.

Local imports — `seoul_benchmark.py`, `width_calibration.py`.
Imported by — `width_report.py`.
Direct test imports — `tests/test_width_comparison.py`.

- L9–12 `predictions(rows, models)`
- L15–28 `score(rows, names)`
- L31–44 `evaluate()`
  - L34 raises `ValueError` when `len(rows) != 344`

### [width_features.py](../width_features.py)

M14.3. Produce width estimates without opening the field width column for scoring.

Local imports — `cache_depth.py`, `src/ground_plane.py`, `src/section.py`, `width_audit.py`.
Imported by — `width_calibration.py`.

- L16–23 `features(index, signature)`

### [width_report.py](../width_report.py)

Recheck survey thresholds and route regression separately, render from aggregates.

Local imports — `stress_routes.py`, `width_calibration.py`, `width_comparison.py`.
Imported by — `outdoor_width.py`, `run_width.py`, `scale_decisions.py`.
Direct test imports — `tests/test_width_report.py`.

- L10–17 `decision(value, radius, threshold)`
- L20–29 `check(rows, name, radius, threshold)`
- L32–42 `run()`
- L45–90 `render(root)`

## 26 Regression test finder

Use the active project environment described in chapter 07. The identifiers below are source definitions. Discovery can count inherited tests or conditional skips differently.
Examples of assertions are selected from source to locate expectations. They do not replace setup, mocks, subtests or a full run. Review test fixtures before execution.

### [tests/test_access.py](../tests/test_access.py)

Focused run — `python -m unittest -v tests.test_access`

Imports under test — `study_access.py`.

- L13–15 `AccessTests.test_video_must_stay_together`
  - L14 `self.assertRaises(ValueError)`
- L17–21 `AccessTests.test_exclude_indoor_and_count_mixed`
  - L21 `self.assertEqual((result['frames'], result['mixed_videos']), (2, 1))`
- L23–26 `AccessTests.test_bad_label_and_duplicate`
  - L25 `self.assertRaises(ValueError)`
- L28–32 `AccessTests.test_unit`
  - L30 `np.testing.assert_allclose(values, [[0.6, 0.8], [0, 0]])`
  - L31 `self.assertRaises(ValueError)`
- L34–40 `AccessTests.test_held_out_video_excludes_own_labels`
  - L40 `np.testing.assert_allclose(before[:2], held_out(x, y, group)[:2])`
- L42–47 `AccessTests.test_budget_and_abstention_free_fallback`
  - L44 `self.assertIsNone(choose(y, np.array([0.4, 0.5, 0.8, 0.7])))`
  - L47 `self.assertIsNone(metrics(y[:2], np.array([True, False]))['balanced_accuracy'])`
- L49–52 `AccessTests.test_auc_and_single_class`
  - L51 `self.assertEqual(rank_auc(y, np.array([0.2, 0.2, 0.3])), 0.75)`
  - L52 `self.assertIsNone(rank_auc(y[1:], np.ones(2)))`
- L54–59 `AccessTests.test_breakdown_preserves_denominators`
  - L57 `self.assertEqual(result['false_clear'], 1)`
  - L59 `self.assertEqual(sum((d['n'] for d in result['videos'])), 2)`
- L61–63 `AccessTests.test_scene_variants_share_outer_fold`
  - L63 `self.assertEqual(scene_family({'scene': 'outdoor_' + a}), scene_family({'scene': 'outdoor_' + b}))`
- L65–78 `AccessTests.test_prediction_cannot_claim_physical_fit`
  - L77 `self.assertEqual(result['visual_label'], 'clear')`
  - L78 `self.assertIn('No physical', result['scope'])`

### [tests/test_acquire.py](../tests/test_acquire.py)

Focused run — `python -m unittest -v tests.test_acquire`

Imports under test — `acquire.py`, `segment.py`.

- L18–41 `SeoulTests.test_reconcile_extensions_and_reject_duplicates`
  - L34 `self.assertEqual(seoul_frame(1, folder).shape, (60, 80, 3))`
  - L40 `self.assertRaises(ValueError)`

### [tests/test_ai_support.py](../tests/test_ai_support.py)

Focused run — `python -m unittest -v tests.test_ai_support`

Imports under test — `map_ground.py`, `src/occupancy_grid.py`.

- L10–23 `SupportTests.test_rejecting_all_floor_clears_route_and_keeps_contacts`
  - L19 `self.assertEqual(base.decision['status'], 'passable')`
  - L23 `self.assertFalse((fused.grid == FREE).any())`
- L25–35 `SupportTests.test_ai_cannot_reveal_unseen_floor`
  - L34 `self.assertTrue((fused.grid == UNKNOWN).any())`
  - L35 `np.testing.assert_array_equal(base.grid, fused.grid)`
- L37–48 `SupportTests.test_only_new_loss_can_veto_geometry`
  - L45 `self.assertEqual(veto.decision['status'], 'uncertain')`
  - L48 `self.assertEqual(empty.decision['ai_mode'], 'change')`

### [tests/test_benchmark.py](../tests/test_benchmark.py)

Focused run — `python -m unittest -v tests.test_benchmark`

Imports under test — `src/benchmark.py`.

- L7–10 `BenchmarkTests.test_insufficient_samples`
  - L9 `self.assertIsNone(report['delay_ms'])`
  - L10 `self.assertFalse(report['target_met'])`
- L12–21 `BenchmarkTests.test_duration_rate_and_delay`
  - L16 `self.assertTrue(summarize(rows, 60)['target_met'])`
  - L21 `self.assertFalse(summarize([dict(sample, delay_ms=1000)] * 120, 60)['target_met'])`

### [tests/test_boundary.py](../tests/test_boundary.py)

Focused run — `python -m unittest -v tests.test_boundary`

Imports under test — `src/boundary.py`.

- L7–14 `BoundaryTests.test_local_only`
  - L11 `self.assertTrue(result[11:19, 11:29].all())`
  - L14 `self.assertEqual(metrics(counts(mask, mask * 0))['boundary_f1'], 0)`
- L16–18 `BoundaryTests.test_no_floor`
  - L18 `self.assertFalse(refine(np.zeros((30, 40, 3), np.uint8), blank).any())`

### [tests/test_calibration.py](../tests/test_calibration.py)

Focused run — `python -m unittest -v tests.test_calibration`

Imports under test — `calibrate.py`, `src/calibration.py`, `src/perspective_transform.py`.

- L28–33 `CalibrationTests.test_five_independent_ground_markers`
  - L30 `self.assertEqual(view.shape, (301, 201, 3))`
  - L33 `self.assertLessEqual(errors.max(), 1.0)`
- L35–39 `CalibrationTests.test_orientation`
  - L38 `np.testing.assert_allclose(mapped[0], [[0, 300], [200, 300], [200, 0], [0, 0]], atol=1e-06)`
- L41–49 `CalibrationTests.test_independent_oblique_projection`
  - L49 `np.testing.assert_allclose(actual[0], CHECKS, atol=0.001)`
- L51–54 `CalibrationTests.test_scale`
  - L53 `self.assertEqual(view.shape[:2], (151, 101))`
  - L54 `np.testing.assert_array_equal(view, overhead(self.frame, self.setup)[::2, ::2])`
- L56–68 `CalibrationTests.test_saved_view_and_changed_resolution`
  - L61 `self.assertEqual(restored, self.setup)`
  - L67 `self.assertRaises(ValueError)`
- L70–77 `CalibrationTests.test_invalid_geometry`
  - L74 `self.assertRaises(ValueError)`
  - L76 `self.assertRaises(ValueError)`
- L79–86 `CalibrationTests.test_invalid_parameters`
  - L83 `self.assertRaises(ValueError)`
  - L85 `self.assertRaises(ValueError)`

### [tests/test_compare.py](../tests/test_compare.py)

Focused run — `python -m unittest -v tests.test_compare`

Imports under test — `compare.py`, `src/scoring.py`.

- L10–16 `ComparisonTests.test_equal_sums_different_connected_answers`
  - L14 `self.assertEqual(result['summed'], 'passable')`
  - L16 `self.assertEqual(result['connected'], expected)`
- L18–26 `ComparisonTests.test_both_share_unknown_and_margin_policy`
  - L24 `self.assertEqual(result[method], expected)`
  - L26 `self.assertEqual(compare(None)['connected'], 'unassessable')`
- L28–35 `ComparisonTests.test_denominators_and_missing_pairs`
  - L33 `self.assertEqual(scores(rows, 'connected'), ['1/2 (50.0%)', 'unavailable', '0/2 (0.0%)', '1/2 (50.0%)', '1/2 (50.0%)'])`
  - L35 `self.assertEqual(gaps(rows), ([('one', 70, -2)], 1))`

### [tests/test_coverage_study.py](../tests/test_coverage_study.py)

Focused run — `python -m unittest -v tests.test_coverage_study`

Imports under test — `coverage_study.py`, `src/path_assessment.py`.

- L9–14 `CoverageTests.test_merge`
  - L12 `np.testing.assert_array_equal(combine(first, second), [[0, 1, 0, 2]])`
  - L13 `self.assertRaises(ValueError)`
- L16–22 `CoverageTests.test_reveal`
  - L19 `self.assertEqual(len(changed), 8)`
  - L22 `self.assertEqual(row['second_view'], row['truth'])`
- L24–29 `CoverageTests.test_underestimated_error_can_falsely_clear`
  - L28 `self.assertEqual(assess(observed, 2, 70, 5, error_cm=5).status, 'uncertain')`
  - L29 `self.assertEqual(assess(observed, 2, 70, 5, error_cm=2).status, 'passable')`

### [tests/test_depth_gaps.py](../tests/test_depth_gaps.py)

Focused run — `python -m unittest -v tests.test_depth_gaps`

Imports under test — `depth_gaps.py`.

- L11–14 `DepthTests.test_separate_openings`
  - L13 `self.assertEqual([g['width_m'] for g in estimate(edge[1])], [1.2])`
  - L14 `self.assertEqual([g['width_m'] for g in estimate(centre[1])], [0.6, 0.6])`
- L16–18 `DepthTests.test_ambiguous`
  - L17 `self.assertRaisesRegex(ValueError, 'Full-frame')`
- L20–24 `DepthTests.test_invalid`
  - L23 `self.assertRaises(ValueError)`

### [tests/test_desktop.py](../tests/test_desktop.py)

Focused run — `python -m unittest -v tests.test_desktop`

Imports under test — `desktop.py`.

- L7–12 `DesktopTests.test_live_commands`
  - L8 `self.assertEqual(command('simulate', True)[-2:], ['simulate', '--benchmark'])`
  - L11 `self.assertRaises(ValueError)`
- L14–26 `DesktopTests.test_profile_and_phone_are_explicit`
  - L16 `self.assertRaises(ValueError)`
  - L25 `self.assertRaises(ValueError)`

### [tests/test_distance_study.py](../tests/test_distance_study.py)

Focused run — `python -m unittest -v tests.test_distance_study`

Imports under test — `distance_study.py`.

- L8–12 `DistanceTests.test_metric_units`
  - L10 `self.assertEqual(result[0], 1.0)`
  - L12 `self.assertEqual(grid(1920, 2820).shape, (54, 2, 2))`
- L14–19 `DistanceTests.test_matched`
  - L17 `self.assertEqual(report['matched'], 1)`
  - L19 `self.assertEqual(report['learned']['available'], 2)`

### [tests/test_evidence.py](../tests/test_evidence.py)

Focused run — `python -m unittest -v tests.test_evidence`

Imports under test — `src/evidence.py`, `src/section.py`.

- L10–17 `EvidenceTests.test_floor_and_cell`
  - L11 `self.assertEqual(allowance(cell_cm=1), 5)`
  - L16 `self.assertRaises(ValueError)`
- L19–25 `EvidenceTests.test_more_error_withholds`
  - L22 `self.assertEqual(route_check(g, 70, 2).status, 'passable')`
  - L24 `self.assertRaises(ValueError)`
- L27–37 `EvidenceTests.test_photo_radius`
  - L30 `self.assertGreater(scale_m(weak), scale_m(good))`
  - L36 `self.assertRaises(ValueError)`

### [tests/test_experiment.py](../tests/test_experiment.py)

Focused run — `python -m unittest -v tests.test_experiment`

Imports under test — `src/experiment.py`.

- L7–13 `ExperimentTests.test_design`
  - L9 `self.assertEqual(len({r['id'] for r, _ in data}), 160)`
  - L13 `self.assertTrue(all((np.array_equal(g, hidden[0]) for g in hidden)))`
- L15–22 `ExperimentTests.test_horizon`
  - L18 `self.assertEqual(local(grid, 70), 'passable')`
  - L22 `self.assertEqual(local(grid, 70), 'blocked')`
- L24–32 `ExperimentTests.test_thresholds`
  - L30 `self.assertEqual(method(grid, 70), expected)`
  - L32 `self.assertEqual(connected(grid, 70), 'uncertain')`
- L34–39 `ExperimentTests.test_ai_never_clears`
  - L39 `np.testing.assert_array_equal(supported(grid, Mask()), [[2, 1, 2]])`

### [tests/test_experiment_scores.py](../tests/test_experiment_scores.py)

Focused run — `python -m unittest -v tests.test_experiment_scores`

Imports under test — `score_experiment.py`.

- L9–12 `ScoreTests.test_withheld`
  - L12 `self.assertEqual(paired(rows, 'local'), [2, 2, 1, 1, 0, 1])`
- L14–20 `ScoreTests.test_archived`
  - L18 `self.assertEqual(report(rows), (root / 'scores.md').read_text(encoding='utf8'))`
  - L19 `self.assertRaises(ValueError)`

### [tests/test_ground_measurement.py](../tests/test_ground_measurement.py)

Focused run — `python -m unittest -v tests.test_ground_measurement`

Imports under test — `src/ground_measurement.py`.

- L12–15 `GroundTests.test_demo`
  - L14 `self.assertAlmostEqual(dist(a, b), 120)`
  - L15 `self.assertAlmostEqual(a[1], 150)`
- L17–26 `GroundTests.test_oblique_camera`
  - L25 `self.assertAlmostEqual(x, u * 150)`
  - L26 `self.assertAlmostEqual(y, v * 500)`
- L28–34 `GroundTests.test_invalid_inputs`
  - L33 `self.assertRaises(ValueError)`

### [tests/test_ground_plane.py](../tests/test_ground_plane.py)

Focused run — `python -m unittest -v tests.test_ground_plane`

Imports under test — `src/ground_plane.py`.

- L7–14 `PlaneTests.test_known_ground`
  - L14 `self.assertAlmostEqual(plane_width(z, mask, 200), 0.5 / (0.25 + 40.5 / 200), places=3)`
- L16–21 `PlaneTests.test_invalid_or_sparse`
  - L18 `self.assertIsNone(plane_width(z, z * 0, 200))`
  - L20 `self.assertRaises(ValueError)`

### [tests/test_image_audit.py](../tests/test_image_audit.py)

Focused run — `python -m unittest -v tests.test_image_audit`

Imports under test — `image_audit.py`.

- L7–8 `AuditTests.test_tied_ranks`
  - L8 `np.testing.assert_allclose(ranks([4, 2, 1, 2]), [4, 2.5, 1, 2.5])`
- L10–14 `AuditTests.test_runs`
  - L13 `self.assertAlmostEqual(span(floor), 0.4)`
  - L14 `self.assertEqual(span(~np.ones_like(floor)), 0)`

### [tests/test_learning.py](../tests/test_learning.py)

Focused run — `python -m unittest -v tests.test_learning`

Imports under test — `learn.py`.

- L11–17 `LearningTests.test_empty_prediction_denominators`
  - L15 `self.assertIsNone(result['free_space']['precision'])`
  - L17 `self.assertIsNone(result['box_region']['iou'])`
- L19–26 `LearningTests.test_overlap_metrics`
  - L24 `self.assertAlmostEqual(result['free_space']['iou'], 1 / 3, places=5)`
  - L26 `self.assertEqual(result['box_region']['iou'], 1)`

### [tests/test_live.py](../tests/test_live.py)

Focused run — `python -m unittest -v tests.test_live`

Imports under test — `live.py`.

- L14–24 `LiveTests.test_pause_and_recheck`
  - L20 `self.assertIsNone(reason)`
  - L24 `self.assertIsNone(page)`
- L26–27 `LiveTests.test_unreliable_background`
  - L27 `self.assertTrue(Alignment(self.ref * 0).check(self.ref))`
- L29–33 `LiveTests.test_recovery_requires_three_consecutive_matches`
  - L32 `self.assertTrue(guard.check(issue))`
  - L33 `self.assertFalse(guard.check(None))`
- L35–46 `LiveTests.test_synthetic_stream_is_stationary`
  - L43 `self.assertIsNotNone(camera.latest)`
  - L44 `self.assertIsNone(Alignment(camera.reference).check(camera.latest.rgb))`
- L48–52 `LiveTests.test_timeout`
  - L49 `self.assertTrue(stale(None, 1))`
  - L52 `self.assertTrue(stale(sample, 11))`
- L55–68 `LiveTests.test_duplicate_frames_do_not_refresh_time`
  - L61 `self.assertEqual(camera.latest.number, 1)`
  - L68 `cap.release.assert_called_once()`

### [tests/test_mapping.py](../tests/test_mapping.py)

Focused run — `python -m unittest -v tests.test_mapping`

Imports under test — `map_ground.py`, `src/gap_estimation.py`, `src/obstacle_detection.py`, `src/occupancy_grid.py`.

- L22–27 `MappingTests.test_empty_and_moderate_exposure`
  - L24 `self.assertTrue((scene('Empty') == FREE).all())`
  - L27 `self.assertTrue((ground_map(dim, ref, setup)[0] == FREE).all())`
- L29–37 `MappingTests.test_edge_contact_and_occlusion`
  - L32 `self.assertEqual(grid.shape, (300 // cell, 180 // cell))`
  - L37 `self.assertTrue((grid[:row] == FREE).all())`
- L39–46 `MappingTests.test_centre_resolution`
  - L43 `self.assertEqual(len(row['widths_cm']), 2)`
  - L46 `self.assertEqual(row['total_cm'], 120 if cell == 1 else 115)`
- L48–52 `MappingTests.test_hidden_and_brightness_only`
  - L51 `self.assertEqual(g[20, 18], UNKNOWN)`
  - L52 `self.assertFalse((g == BLOCKED).any())`
- L54–61 `MappingTests.test_coloured_shadow`
  - L60 `self.assertFalse((g == BLOCKED).any())`
  - L61 `self.assertEqual(g[20, 18], UNKNOWN)`
- L63–70 `MappingTests.test_masks_and_precedence`
  - L67 `self.assertEqual(g[10, 1], UNKNOWN)`
  - L70 `self.assertEqual(g[10, -1], FREE)`
- L72–78 `MappingTests.test_free_runs`
  - L73 `self.assertEqual(gap_widths_cm([0, 0, 2, 0, 1, 0, 0], 5), [10, 5, 10])`
  - L77 `self.assertRaises(ValueError)`
- L80–88 `MappingTests.test_bad_inputs`
  - L83 `self.assertRaises(ValueError)`
  - L87 `self.assertRaises(ValueError)`
- L90–98 `MappingTests.test_exports`
  - L96 `self.assertEqual(len(report['sections']), 60)`
  - L98 `self.assertTrue((dest / 'comparison.png').exists())`

### [tests/test_metric_camera.py](../tests/test_metric_camera.py)

Focused run — `python -m unittest -v tests.test_metric_camera`

Imports under test — `src/metric_camera.py`.

- L10–17 `CameraTests.test_height_and_tilt`
  - L16 `np.testing.assert_allclose(ground_points(uv, self.k, n, 1.5), points)`
  - L17 `np.testing.assert_allclose(ground_points(uv, self.k, n, 1.8), 1.2 * points)`
- L19–22 `CameraTests.test_horizon`
  - L21 `self.assertRaises(ValueError)`

### [tests/test_observations.py](../tests/test_observations.py)

Focused run — `python -m unittest -v tests.test_observations`

Imports under test — `src/observations.py`.

- L8–15 `ObservationTests.test_static_only`
  - L11 `self.assertRaises(ValueError)`
  - L14 `self.assertRaises(ValueError)`
- L17–21 `ObservationTests.test_temporal_veto`
  - L20 `self.assertFalse(agreement(frame, frame, mask, ~mask).any())`
  - L21 `self.assertFalse(agreement(frame, frame, ~mask, mask).any())`

### [tests/test_openings.py](../tests/test_openings.py)

Focused run — `python -m unittest -v tests.test_openings`

Imports under test — `src/openings.py`.

- L8–16 `OpeningTests.test_separate`
  - L13 `self.assertEqual([s.pixels for s in result[0]], [60, 50])`
  - L16 `self.assertIsNone(visible_width(result, interior=True))`
- L18–23 `OpeningTests.test_insufficient`
  - L21 `self.assertIsNone(visible_width(openings(mask, np.ones_like(mask, float), 50)))`
  - L23 `self.assertIsNone(visible_width(openings(mask, np.zeros_like(mask, float), 50)))`

### [tests/test_outdoor_compare.py](../tests/test_outdoor_compare.py)

Focused run — `python -m unittest -v tests.test_outdoor_compare`

Imports under test — `outdoor_compare.py`, `outdoor_report.py`.

- L7–12 `ComparisonTests.test_disconnected`
  - L11 `self.assertEqual(connected(band), 0.0)`
  - L12 `self.assertGreater(connected(~np.zeros_like(band)), 0.0)`
- L14–19 `ComparisonTests.test_split`
  - L18 `self.assertEqual(values['total'], 0.8)`
  - L19 `self.assertEqual(values['depth'], 0.4)`
- L21–29 `ComparisonTests.test_tie`
  - L23 `self.assertEqual(auc(rows, 'x'), 0.5)`
  - L28 `self.assertRaises(ValueError)`
- L31–34 `ComparisonTests.test_report`
  - L34 `self.assertEqual(render(directory), (directory / 'report.md').read_text(encoding='utf8'))`

### [tests/test_outdoor_depth.py](../tests/test_outdoor_depth.py)

Focused run — `python -m unittest -v tests.test_outdoor_depth`

Imports under test — `outdoor_depth.py`.

- L7–15 `DepthTests.test_common_pixels`
  - L11 `self.assertEqual(stats['reference'], 4)`
  - L15 `self.assertEqual(stats['stereo']['n'], 2)`
- L17–19 `DepthTests.test_no_reference`
  - L19 `self.assertIsNone(summarize([compare(a, a, a)])['mono']['mae_m'])`

### [tests/test_outdoor_masks.py](../tests/test_outdoor_masks.py)

Focused run — `python -m unittest -v tests.test_outdoor_masks`

Imports under test — `src/outdoor.py`.

- L8–16 `FusionTests.test_jump`
  - L14 `self.assertFalse(result[:, 5:7].any())`
  - L16 `self.assertTrue(result[:, 7:].all())`
- L18–25 `FusionTests.test_invalid`
  - L23 `self.assertFalse(fuse(mask, z)[1:4, 1:4].any())`
  - L24 `self.assertRaises(ValueError)`

### [tests/test_outdoor_width.py](../tests/test_outdoor_width.py)

Focused run — `python -m unittest -v tests.test_outdoor_width`

Imports under test — `outdoor_width.py`.

- L6–15 `WidthTests.test_matched_and_separate`
  - L11 `self.assertEqual(result['common'], 1)`
  - L15 `self.assertEqual(evaluate(rows)['raw']['radius_m'], 0.5)`

### [tests/test_phone.py](../tests/test_phone.py)

Focused run — `python -m unittest -v tests.test_phone`

Imports under test — `phone_kit.py`, `src/live_guard.py`, `src/phone.py`, `src/phone_link.py`, `src/security.py`.

- L42–56 `PhoneTests.test_tls_delivery_and_withdrawal`
  - L46 `self.assertTrue(simulated)`
  - L56 `self.assertEqual(seen[-1], 'unavailable')`
- L58–65 `PhoneTests.test_unpaired_phone_gets_no_guidance`
  - L61 `self.assertRaises(OSError)`
- L67–82 `PhoneTests.test_expiry_session_and_replay`
  - L71 `self.assertEqual(view.accept(packet, 'a', 0, 0.05), 'passable')`
  - L81 `self.assertRaises(ValueError)`
- L84–92 `PhoneTests.test_near_expiry_cannot_flash_back_on_screen`
  - L87 `self.assertEqual(view.accept(self.link.response('a', 1), 'a', 0, 0.01), 'passable')`
  - L92 `self.assertEqual(view.accept(self.link.response('d', 4), 'd', 0, 0.01), 'passable')`
- L94–105 `PhoneTests.test_signature_profile_and_binding`
  - L97 `self.assertRaises(ValueError)`

### [tests/test_photo_analysis.py](../tests/test_photo_analysis.py)

Focused run — `python -m unittest -v tests.test_photo_analysis`

Imports under test — `src/photo_analysis.py`.

- L11–17 `PhotoTests.test_uses_visible_edges_not_background`
  - L15 `self.assertEqual((result['x1'], result['x2']), (110, 290))`
  - L17 `self.assertFalse(result['uncertain'])`
- L19–22 `PhotoTests.test_frame_edge_is_not_an_obstacle`
  - L22 `self.assertEqual(openings(depth, 300), [])`
- L24–28 `PhotoTests.test_staggered_edges`
  - L28 `self.assertTrue(openings(depth, 300)[0]['uncertain'])`
- L30–32 `PhotoTests.test_invalid_focal`
  - L31 `self.assertRaises(ValueError)`
- L34–36 `PhotoTests.test_smooth_road_is_not_an_opening`
  - L36 `self.assertEqual(openings(road, 300), [])`
- L38–41 `PhotoTests.test_one_band_is_not_enough`
  - L41 `self.assertEqual(openings(depth, 300), [])`

### [tests/test_prepare.py](../tests/test_prepare.py)

Focused run — `python -m unittest -v tests.test_prepare`

Imports under test — `prepare.py`.

- L7–16 `AnnotationTests.test_masks_preserve_overlap_and_orientation`
  - L11 `self.assertEqual(floor.shape, (H, W))`
  - L16 `self.assertEqual(boxes[H // 2, 0], 0)`
- L18–20 `AnnotationTests.test_missing_mask`
  - L19 `self.assertRaises(ValueError)`

### [tests/test_prototype.py](../tests/test_prototype.py)

Focused run — `python -m unittest -v tests.test_prototype`

Imports under test — `compare.py`, `walkthrough.py`.

- L20–31 `PrototypeTests.test_local_references`
  - L27 `self.assertTrue(target.is_file(), (doc.name, url))`
  - L31 `self.assertIn(fragment, anchors, url)`
- L33–54 `PrototypeTests.test_reproduce_observations`
  - L39 `self.assertEqual((out / name).read_text(encoding='utf8'), (published / name).read_text(encoding='utf8'))`
  - L54 `self.assertEqual(image.size, (780, 570))`
- L56–67 `PrototypeTests.test_extended_walkthrough`
  - L61 `self.assertEqual(cap.get(cv2.CAP_PROP_FPS), 4)`
  - L65 `self.assertTrue(cap.read()[0])`
- L69–81 `PrototypeTests.test_walkthrough`
  - L74 `self.assertEqual(cap.get(cv2.CAP_PROP_FPS), 4)`
  - L79 `self.assertFalse(cap.read()[0])`

### [tests/test_replay.py](../tests/test_replay.py)

Focused run — `python -m unittest -v tests.test_replay`

Imports under test — `map_ground.py`, `replay.py`.

- L17–19 `ReplayTests.test_box_does_not_move_ground`
  - L19 `np.testing.assert_array_equal(move_box(edge, ref, 90), fixture('Centre box')[0])`
- L21–56 `ReplayTests.test_recording_round_trip`
  - L30 `self.assertEqual([(int(r['slot']), r['cause']) for r in events], [(0, 'clearance'), (5, 'dropped_frame'), (6, 'clearance'), (11,…`
  - L54 `self.assertFalse(cap.read()[0])`
- L58–71 `ReplayTests.test_decoder_gaps_and_early_end`
  - L64 `self.assertEqual([item[-1] for item in slots], [None, None, 'timestamp_gap', None, 'stale_timestamp', 'decode_failure'])`
  - L71 `self.assertFalse(decision['route_xy_cm'])`
- L73–80 `ReplayTests.test_invalid_camera_view`
  - L78 `self.assertEqual(decision['cause'], cause)`
  - L80 `self.assertFalse(decision['route_camera_px'])`

### [tests/test_replay_experiment.py](../tests/test_replay_experiment.py)

Focused run — `python -m unittest -v tests.test_replay_experiment`

Imports under test — `replay_experiment.py`.

- L7–18 `ReplayTests.test_pairs_and_routes`
  - L9 `self.assertEqual(len(data), 80)`
  - L18 `self.assertEqual((wall['connected'], central['connected']), ('passable', 'blocked'))`

### [tests/test_report_evidence.py](../tests/test_report_evidence.py)

Focused run — `python -m unittest -v tests.test_report_evidence`

Imports under test — `report_evidence.py`.

- L8–10 `ReportTests.test_published`
  - L10 `self.assertEqual(render(folder), (folder / 'comparison.md').read_text(encoding='utf8'))`

### [tests/test_review.py](../tests/test_review.py)

Focused run — `python -m unittest -v tests.test_review`

Imports under test — `check_review.py`.

- L13–17 `ReviewTests.test_duration`
  - L15 `self.assertTrue(duration_ok(seconds))`
  - L17 `self.assertFalse(duration_ok(seconds))`
- L19–23 `ReviewTests.test_links`
- L25–36 `ReviewTests.test_short_clip`
  - L36 `self.assertAlmostEqual(video_duration(path), 2)`
- L39–51 `ReviewTests.test_link_must_be_on_cover`
  - L51 `self.assertEqual(check_pdf(path), (12, index == 0))`

### [tests/test_routes.py](../tests/test_routes.py)

Focused run — `python -m unittest -v tests.test_routes`

Imports under test — `route_demo.py`, `src/occupancy_grid.py`, `src/path_assessment.py`.

- L13–21 `RouteTests.test_same_total_different_routes`
  - L16 `self.assertEqual(edge.total_free_cm, centre.total_free_cm)`
  - L21 `self.assertFalse(centre.route)`
- L23–26 `RouteTests.test_margin_and_exact_fit`
  - L25 `self.assertEqual(assess(grid, 10, 100, 10).status, 'passable')`
  - L26 `self.assertEqual(assess(grid, 10, 100, 11).status, 'blocked')`
- L28–31 `RouteTests.test_staggered`
  - L30 `self.assertEqual(result.total_free_cm, 100)`
  - L31 `self.assertEqual(result.status, 'blocked')`
- L33–36 `RouteTests.test_unknown_only_changes_decision_if_relevant`
  - L36 `self.assertEqual(assess(grid, 10, width).status, answer)`
- L38–45 `RouteTests.test_detour`
  - L43 `self.assertEqual((path[0][0], path[-1][0]), (0, 32))`
  - L45 `self.assertEqual(abs(i - r) + abs(j - c), 0.5)`
- L47–49 `RouteTests.test_wall_and_diagonal_contact`
  - L49 `self.assertIsNone(find_route(grid, 10, 1))`
- L51–53 `RouteTests.test_mask_precedence`
  - L53 `self.assertEqual(grid.tolist(), [[0, 2, 1, 1]])`
- L55–59 `RouteTests.test_invalid`
  - L58 `self.assertRaises(ValueError)`

### [tests/test_scale_check.py](../tests/test_scale_check.py)

Focused run — `python -m unittest -v tests.test_scale_check`

Imports under test — `calibrate.py`, `validate_scale.py`.

- L12–23 `ScaleTests.test_six_spans_and_report`
  - L17 `self.assertTrue(rows[0]['within_target'])`
  - L23 `self.assertEqual(len((out / 'spans.csv').read_text().splitlines()), 7)`
- L25–33 `ScaleTests.test_invalid_checks`
  - L30 `self.assertRaises(ValueError)`
  - L32 `self.assertRaises(ValueError)`

### [tests/test_scale_decisions.py](../tests/test_scale_decisions.py)

Focused run — `python -m unittest -v tests.test_scale_decisions`

Imports under test — `scale_decisions.py`, `scale_report.py`.

- L6–15 `ScaleDecisionTests.test_holdout`
  - L11 `self.assertEqual(result['radius_m'], 0.5)`
  - L15 `self.assertEqual(evaluate(rows)['1.5']['radius_m'], 0.5)`
- L17–20 `ScaleDecisionTests.test_published`
  - L20 `self.assertEqual(render(folder), (folder / 'report.md').read_text(encoding='utf8'))`

### [tests/test_scene_clearance.py](../tests/test_scene_clearance.py)

Focused run — `python -m unittest -v tests.test_scene_clearance`

Imports under test — `map_ground.py`, `src/path_assessment.py`, `src/visualization.py`.

- L19–68 `SceneClearanceTests.test_all_simulated_exports`
  - L25 `self.assertTrue(example(root).is_file())`
  - L68 `self.assertLess(data['widest_confirmed_cm'], 90)`
- L70–81 `SceneClearanceTests.test_left_and_right_off_centre`
  - L76 `self.assertEqual(result['status'], 'passable')`
  - L81 `self.assertAlmostEqual(x, expected_x, delta=scale)`
- L83–90 `SceneClearanceTests.test_reuse_grid_after_changing_dimensions`
  - L86 `self.assertEqual(assess_map(grid, 5, 100, 10)['status'], 'uncertain')`
  - L89 `self.assertRaises(ValueError)`
- L92–113 `SceneClearanceTests.test_near_limit_exports`
  - L101 `self.assertEqual(data['status'], fine[i] if cell == 1 else 'uncertain')`
  - L113 `self.assertNotIn(ImageColor.getrgb(colour), colours)`
- L115–121 `SceneClearanceTests.test_error_is_separate_from_margin`
  - L117 `self.assertEqual(assess_map(grid, 1, 70, 10)['status'], 'passable')`
  - L121 `self.assertFalse(d['route_xy_cm'])`
- L123–133 `SceneClearanceTests.test_limits_and_exact_manual_grids`
  - L125 `self.assertEqual(assess(grid, 5, 90).status, 'passable')`
  - L132 `self.assertRaises(ValueError)`
- L135–144 `SceneClearanceTests.test_hidden_ground_combined_with_error`
  - L141 `self.assertEqual(result.cause, cause)`
  - L144 `self.assertEqual(assess(np.ones_like(grid), 5, 1, error_cm=5).status, 'blocked')`

### [tests/test_section.py](../tests/test_section.py)

Focused run — `python -m unittest -v tests.test_section`

Imports under test — `src/section.py`.

- L13–18 `SectionTests.test_gaps_do_not_add`
  - L16 `self.assertAlmostEqual(value.width_m, 1.6)`
  - L18 `self.assertFalse(value.touches_edge)`
- L20–25 `SectionTests.test_edge_and_outlier`
  - L24 `self.assertTrue(value.touches_edge)`
  - L25 `self.assertAlmostEqual(value.width_m, 2.0)`
- L27–32 `SectionTests.test_missing`
  - L29 `self.assertIsNone(section(self.z, self.mask, 100))`
  - L31 `self.assertRaises(ValueError)`

### [tests/test_security.py](../tests/test_security.py)

Focused run — `python -m unittest -v tests.test_security`

Imports under test — `live.py`, `main.py`, `secure_live.py`, `src/audit.py`, `src/channel.py`, `src/live_guard.py`, `src/security.py`.

- L20–29 `SecurityTests.test_snapshot`
  - L24 `self.assertEqual(data[name], name.encode())`
  - L28 `self.assertRaises(ValueError)`
- L31–37 `SecurityTests.test_changed_profile`
  - L36 `self.assertRaises(ValueError)`
- L39–57 `SecurityTests.test_signed_route`
  - L48 `self.assertEqual(receiver.accept(packet(), 10.1), 'passable')`
  - L57 `self.assertEqual(receiver.accept(packet(2), 10.3), 'passable')`
- L59–74 `SecurityTests.test_mutual_tls`
  - L71 `self.assertEqual(conn.version(), 'TLSv1.3')`
  - L74 `self.assertEqual(client.recv(2), b'ok')`
- L76–95 `SecurityTests.test_audit_integrity`
  - L85 `self.assertEqual(verify(), 2)`
  - L94 `self.assertRaises(ValueError)`
- L97–106 `SecurityTests.test_simulated_camera_to_display`
  - L104 `self.assertGreater(count, 0)`
  - L106 `self.assertGreaterEqual(check(folder / 'events', head, public(folder, 'audit')), count + 1)`
- L108–124 `SecurityTests.test_silent_camera_withdraws_status`
  - L122 `self.assertEqual(monitor(wire, receiver, audit, True), 1)`
  - L124 `self.assertEqual([c.args[0] for c in audit.append.call_args_list], ['passable', 'unavailable'])`
- L126–151 `SecurityTests.test_preview_bound_to_signed_message`
  - L144 `self.assertRaises(ValueError)`
  - L150 `self.assertRaises(ValueError)`
- L153–166 `SecurityTests.test_standard_viewer_requires_approved_inputs`
  - L163 `self.assertRaises(SystemExit)`
  - L166 `simulation.assert_not_called()`
- L168–183 `SecurityTests.test_default_and_simulation_use_guard`
  - L174 `self.assertEqual(Path(launch.call_args.args[0][1]).name, 'live.py')`
  - L183 `self.assertEqual(records[-1], 'closed')`

### [tests/test_segment.py](../tests/test_segment.py)

Focused run — `python -m unittest -v tests.test_segment`

Imports under test — `segment.py`.

- L12–26 `SegmentTests.test_uncalibrated_output`
  - L23 `self.assertIsNone(summary['metric_clearance'])`
  - L26 `self.assertEqual(overlay.size, (320, 560))`

### [tests/test_segment_scale.py](../tests/test_segment_scale.py)

Focused run — `python -m unittest -v tests.test_segment_scale`

Imports under test — `src/segment_scale.py`.

- L8–17 `SegmentTests.test_distinct_ranges`
  - L15 `self.assertAlmostEqual(scaled(raw[1], raw[0], 0.1), 0.4)`
  - L17 `self.assertTrue(np.isnan(lengths(pairs, z, np.eye(3))[1]))`
- L19–23 `SegmentTests.test_errors`
  - L20 `self.assertRaises(ValueError)`
  - L22 `self.assertRaises(ValueError)`

### [tests/test_seoul_benchmark.py](../tests/test_seoul_benchmark.py)

Focused run — `python -m unittest -v tests.test_seoul_benchmark`

Imports under test — `cache_depth.py`, `seoul_benchmark.py`, `src/section.py`.

- L12–24 `BenchmarkTests.test_count_missing_and_split`
  - L17 `self.assertEqual(first['fit'], second['fit'])`
  - L24 `self.assertEqual(first['diagnostics']['interior']['n'], 1)`
- L26–29 `BenchmarkTests.test_signed_error`
  - L27 `self.assertEqual(errors([-1, 1])['bias_m'], 0)`
  - L29 `self.assertIsNone(errors([]))`
- L31–41 `BenchmarkTests.test_reordered_cache`
  - L40 `self.assertRaises(ValueError)`

### [tests/test_stereo_data.py](../tests/test_stereo_data.py)

Focused run — `python -m unittest -v tests.test_stereo_data`

Imports under test — `stereo_data.py`.

- L11–20 `StereoTests.test_middlebury_convention`
  - L17 `np.testing.assert_array_equal(read_pfm(p), [[1, 2], [3, 4]])`
  - L19 `self.assertRaises(ValueError)`

### [tests/test_stress_routes.py](../tests/test_stress_routes.py)

Focused run — `python -m unittest -v tests.test_stress_routes`

Imports under test — `stress_routes.py`.

- L11–17 `StressTests.test_nominal_and_invalid_bounds`
  - L12 `self.assertEqual(len(self.rows), 352)`
  - L17 `self.assertGreater(score(self.rows)['combined']['false_clear'], 0)`
- L19–23 `StressTests.test_no_reveal_without_view`
  - L22 `self.assertEqual(row['original'], row['reveal'])`
  - L23 `self.assertEqual(row['adaptive'], row['combined'])`

### [tests/test_vision_profile.py](../tests/test_vision_profile.py)

Focused run — `python -m unittest -v tests.test_vision_profile`

Imports under test — `profile_vision.py`, `src/obstacle_detection.py`, `src/path_assessment.py`.

- L9–15 `ProfileTests.test_output_check_ignores_speed_only`
  - L14 `self.assertRaises(ValueError)`
- L17–20 `ProfileTests.test_unstable_result_fails`
  - L19 `self.assertRaises(ValueError)`
- L22–34 `ProfileTests.test_path_and_tie_order_against_exhaustive_bfs`
  - L33 `self.assertEqual(_widest(d), expected)`
  - L34 `self.assertEqual(_widest(d, route=False), ([], expected[1]))`
- L36–50 `ProfileTests.test_colour_thresholds_match_reference`
  - L48 `np.testing.assert_equal(strong, (diff >= 42) & (np.ptp(delta, axis=2) >= 36) & (tint >= 0.18) & ~dark)`
  - L50 `np.testing.assert_equal(ambiguous, (diff >= 24) / dark)`

### [tests/test_visualization.py](../tests/test_visualization.py)

Focused run — `python -m unittest -v tests.test_visualization`

Imports under test — `map_ground.py`, `src/obstacle_detection.py`, `src/visualization.py`.

- L14–18 `OverlayTests.test_known_ground_coordinates`
  - L18 `np.testing.assert_allclose(projected, [[140, 440], [410, 80], [365, 260]], atol=1e-06)`
- L20–27 `OverlayTests.test_mirrored_camera`
  - L27 `self.assertEqual(marked.getpixel((x, 260)), ImageColor.getrgb(MARKER))`
- L29–42 `OverlayTests.test_direction_change_and_no_stale_route`
  - L37 `self.assertEqual(view.getpixel((90, 100)), ImageColor.getrgb(ROUTE))`
  - L42 `self.assertIsNone(source.getbbox())`

### [tests/test_width_calibration.py](../tests/test_width_calibration.py)

Focused run — `python -m unittest -v tests.test_width_calibration`

Imports under test — `width_calibration.py`.

- L7–18 `ScaleTests.test_independent_subsets`
  - L12 `self.assertEqual(fit(rows), original)`
  - L18 `self.assertIsNone(predict({'plane': None}, model))`
- L20–23 `ScaleTests.test_bad_width`
  - L22 `self.assertRaises(ValueError)`

### [tests/test_width_comparison.py](../tests/test_width_comparison.py)

Focused run — `python -m unittest -v tests.test_width_comparison`

Imports under test — `width_comparison.py`.

- L7–15 `ComparisonTests.test_different_denominators`
  - L11 `self.assertEqual(result['common_n'], 1)`
  - L15 `self.assertEqual(result['worse'], 1)`
- L17–20 `ComparisonTests.test_holdout_only`
  - L20 `self.assertEqual([r['index'] for r in predictions(rows, models)], [2, 3])`

### [tests/test_width_report.py](../tests/test_width_report.py)

Focused run — `python -m unittest -v tests.test_width_report`

Imports under test — `width_report.py`.

- L8–14 `DecisionTests.test_boundaries`
  - L9 `self.assertEqual(decision(1.5, 0.5, 1.0), 'uncertain')`
  - L14 `self.assertEqual((r['false_above'], r['false_below'], r['missing']), (1, 1, 1))`
- L16–18 `DecisionTests.test_published_report`
  - L18 `self.assertEqual(render(root), (root / 'report.md').read_text(encoding='utf8'))`

## 27 Public evidence catalogue

Only tracked summary files are indexed here. Array sizes describe serialised records, which can differ from independent examples. Follow the linked file to check units and denominators.

### [docs/ai/change-review.json](ai/change-review.json)

- `single` — 6 keys · `frames, device, epoch, metric_clearance, first_ms, median_after_first_ms`
- `sequence` — 6 keys · `frames, device, epoch, metric_clearance, first_ms, median_after_first_ms`
- `paired` — 8 entries · first record `change_only, change_only_cm, scene, original, summed, fused, original_cm, fused_cm`

### [docs/ai/history.json](ai/history.json)

- `root` — 15 entries · first record `epoch, seconds, validation, mean_iou`

### [docs/ai/review.json](ai/review.json)

- `single` — 6 keys · `frames, device, epoch, metric_clearance, first_ms, median_after_first_ms`
- `sequence` — 6 keys · `frames, device, epoch, metric_clearance, first_ms, median_after_first_ms`
- `paired` — 8 entries · first record `scene, original, summed, fused, original_cm, fused_cm`

### [docs/ai/test.json](ai/test.json)

- `position_prior` — 3 keys · `images, pixels, videos`
- `epoch` — int
- `model` — 3 keys · `images, pixels, videos`

### [docs/ai/training.json](ai/training.json)

- `seed` — int
- `epochs` — int
- `batch_size` — int
- `pretrained` — bool
- `torch` — str
- `cuda` — str
- `gpu` — str
- `input_hw` — 2 entries
- `selection` — str

### [docs/development/observations.csv](development/observations.csv)

10 rows excluding header. Columns in order — `scene_id`, `group`, `grid`, `reference`, `measured_gap_cm`, `predicted_gap_cm`, `connected`, `summed`, `reason`, `required_cm`, `error_cm`, `connected_cm`, `summed_cm`, `connected_low`, `connected_high`, `summed_low`, `summed_high`

### [docs/m12/cases.csv](m12/cases.csv)

160 rows excluding header. Columns in order — `id`, `family`, `offset_cm`, `width_cm`, `flip`, `variant`, `hidden`, `reference`, `local`, `local_error`, `local_ms`, `summed`, `summed_error`, `summed_ms`, `connected`, `connected_error`, `connected_ms`, `ai`, `ai_error`, `ai_ms`

### [docs/m12/environment.json](m12/environment.json)

- `cpu` — str
- `os` — str
- `python` — str
- `numpy` — str
- `opencv` — str
- `grid` — str
- `scale_cm` — int
- `torch` — str
- `epoch` — int
- `device` — str
- `checkpoint_sha256` — str

### [docs/m12/image-metrics.json](m12/image-metrics.json)

- `device` — str
- `epoch` — int
- `mobile` — 4 keys · `images, floor, box_region, floor_excluding_boxes`
- `seoul` — 6 keys · `images, min_m, max_m, under_90_cm, zero_span, spearman`

### [docs/m13/observation.json](m13/observation.json)

- `mobile` — 6 keys · `images, videos, pairs, device, single, agreement`
- `simulation` — 2 keys · `single, pair`

### [docs/m13/seoul.json](m13/seoul.json)

- `fit` — 5 keys · `calibration, available, median_m, fixed_radius_m, adaptive_multiplier`
- `evaluation` — 8 keys · `total, available, missing, baseline_all, baseline_matched, direct, fixed, adaptive`
- `diagnostics` — 3 keys · `missing, edge, interior`
- `archive_2` — 8 keys · `total, available, missing, baseline_all, baseline_matched, direct, fixed, adaptive`
- `archive_3` — 8 keys · `total, available, missing, baseline_all, baseline_matched, direct, fixed, adaptive`
- `members_sha256` — str
- `model_signature` — str

### [docs/m13/stress.json](m13/stress.json)

- `paired` — 5 keys · `all, limit, obscured, split, staggered`
- `noise` — 4 keys · `all, degraded, misreported, standard`

### [docs/m14/audit.json](m14/audit.json)

- `total` — int
- `missing` — int
- `over_1m` — int
- `top20_edge` — int
- `top20_under` — int
- `worst_m` — float
- `edge` — 5 keys · `n, mae_m, rmse_m, bias_m, within_3cm`
- `interior` — 5 keys · `n, mae_m, rmse_m, bias_m, within_3cm`

### [docs/m14/available.json](m14/available.json)

- `raw` — int
- `guided` — int
- `plane` — int

### [docs/m14/boundary.json](m14/boundary.json)

- `members_sha256` — str
- `mobile` — 4 keys · `device, frames, raw, guided`
- `seoul` — int
- `changed_images` — int
- `changed_pixels` — int

### [docs/m14/comparison.json](m14/comparison.json)

- `combined` — 9 keys · `total, common_n, paired_n, improved, worse, equal, available, common, paired`
- `2` — 9 keys · `total, common_n, paired_n, improved, worse, equal, available, common, paired`
- `3` — 9 keys · `total, common_n, paired_n, improved, worse, equal, available, common, paired`

### [docs/m14/decisions.json](m14/decisions.json)

- `80` — 7 keys · `median, raw, raw_scaled, guided, guided_scaled, plane, plane_scaled`
- `90` — 7 keys · `median, raw, raw_scaled, guided, guided_scaled, plane, plane_scaled`
- `route_regression` — 2 keys · `paired, noise`

### [docs/m14/models.json](m14/models.json)

- `median` — 5 keys · `source, constant, fit_n, radius_m, interval_n`
- `raw` — 5 keys · `source, factor, fit_n, radius_m, interval_n`
- `raw_scaled` — 5 keys · `source, factor, fit_n, radius_m, interval_n`
- `guided` — 5 keys · `source, factor, fit_n, radius_m, interval_n`
- `guided_scaled` — 5 keys · `source, factor, fit_n, radius_m, interval_n`
- `plane` — 5 keys · `source, factor, fit_n, radius_m, interval_n`
- `plane_scaled` — 5 keys · `source, factor, fit_n, radius_m, interval_n`

### [docs/m15/decisions.json](m15/decisions.json)

- `M14_plane` — 4 keys · `calibration_n, radius_m, metrics, thresholds`
- `1.2` — 4 keys · `calibration_n, radius_m, metrics, thresholds`
- `1.5` — 4 keys · `calibration_n, radius_m, metrics, thresholds`
- `1.8` — 4 keys · `calibration_n, radius_m, metrics, thresholds`

### [docs/m15/distances.json](m15/distances.json)

- `device` — str
- `Adirondack` — 7 keys · `valid, matched, learned, intrinsics, anchor, both, stereo`
- `Jadeplant` — 7 keys · `valid, matched, learned, intrinsics, anchor, both, stereo`
- `Motorcycle` — 7 keys · `valid, matched, learned, intrinsics, anchor, both, stereo`
- `Piano` — 7 keys · `valid, matched, learned, intrinsics, anchor, both, stereo`
- `Pipes` — 7 keys · `valid, matched, learned, intrinsics, anchor, both, stereo`
- `Playroom` — 7 keys · `valid, matched, learned, intrinsics, anchor, both, stereo`
- `Playtable` — 7 keys · `valid, matched, learned, intrinsics, anchor, both, stereo`
- `Recycle` — 7 keys · `valid, matched, learned, intrinsics, anchor, both, stereo`
- `Shelves` — 7 keys · `valid, matched, learned, intrinsics, anchor, both, stereo`
- `Vintage` — 7 keys · `valid, matched, learned, intrinsics, anchor, both, stereo`
- `pooled` — 7 keys · `valid, matched, learned, intrinsics, anchor, both, stereo`

### [docs/m15/height.json](m15/height.json)

- `M14_plane` — 5 keys · `n, mae_m, rmse_m, bias_m, within_3cm`
- `1.2` — 5 keys · `n, mae_m, rmse_m, bias_m, within_3cm`
- `1.5` — 5 keys · `n, mae_m, rmse_m, bias_m, within_3cm`
- `1.8` — 5 keys · `n, mae_m, rmse_m, bias_m, within_3cm`

### [docs/m15/metadata.json](m15/metadata.json)

- `mobile` — 6 keys · `images, orientation, focal_mm, equivalent_35mm, camera_model, focal_plane_x_resolution`
- `seoul` — 6 keys · `images, orientation, focal_mm, equivalent_35mm, camera_model, focal_plane_x_resolution`

### [docs/m15/stereo.json](m15/stereo.json)

- `Adirondack` — 3 keys · `shape, finite, sha256`
- `Jadeplant` — 3 keys · `shape, finite, sha256`
- `Motorcycle` — 3 keys · `shape, finite, sha256`
- `Piano` — 3 keys · `shape, finite, sha256`
- `Pipes` — 3 keys · `shape, finite, sha256`
- `Playroom` — 3 keys · `shape, finite, sha256`
- `Playtable` — 3 keys · `shape, finite, sha256`
- `Recycle` — 3 keys · `shape, finite, sha256`
- `Shelves` — 3 keys · `shape, finite, sha256`
- `Vintage` — 3 keys · `shape, finite, sha256`

### [docs/m16/data.json](m16/data.json)

- `eth3d` — 17 keys · `electro_1l, electro_1s, electro_2l, electro_2s, electro_3l, electro_3s, facade_1s, forest_1s, forest_2s, playground_1l, playground_1s,…`
- `sha256` — 2 keys · `two_view_training.7z, two_view_training_gt.7z`
- `mobile` — 2 keys · `val, test`
- `seoul` — int

### [docs/m16/depth.json](m16/depth.json)

- `device` — str
- `pooled` — 5 keys · `reference, mono, stereo, mono_matched, stereo_matched`
- `scenes` — 17 keys · `electro_1l, electro_1s, electro_2l, electro_2s, electro_3l, electro_3s, facade_1s, forest_1s, forest_2s, playground_1l, playground_1s,…`

### [docs/m16/diagnostic.json](m16/diagnostic.json)

- `n` — int
- `clear` — int
- `constrained` — int
- `correct_clear` — int
- `correct_constrained` — int
- `false_clear` — int
- `false_constrained` — int
- `accuracy` — float
- `balanced_accuracy` — float

### [docs/m16/masks.json](m16/masks.json)

- `val` — 4 keys · `frames, withheld_pixels, raw, fused`
- `test` — 4 keys · `frames, withheld_pixels, raw, fused`

### [docs/m16/openings.json](m16/openings.json)

- `val` — 2 keys · `raw, fused`
- `test` — 2 keys · `raw, fused`

### [docs/m16/visual.json](m16/visual.json)

- `total` — 5 keys · `threshold, test_auc, validation, test, scenes`
- `contiguous` — 5 keys · `threshold, test_auc, validation, test, scenes`
- `depth` — 5 keys · `threshold, test_auc, validation, test, scenes`
- `connected` — 5 keys · `threshold, test_auc, validation, test, scenes`

### [docs/m16/width.json](m16/width.json)

- `evaluation` — int
- `common` — int
- `raw` — 5 keys · `available, matched, calibration, radius_m, decisions`
- `fused` — 5 keys · `available, matched, calibration, radius_m, decisions`
- `interior` — 5 keys · `available, matched, calibration, radius_m, decisions`

### [docs/m17/audit.json](m17/audit.json)

- `splits` — 3 keys · `train, val, test`
- `unique_rgb` — int
- `shared_videos` — int
- `shared_rgb` — int
- `mismatched_prepared` — int

### [docs/m17/evaluation.json](m17/evaluation.json)

- `val` — 3 keys · `m16, hog, resnet`
- `test` — 3 keys · `m16, hog, resnet`

### [docs/m17/features.json](m17/features.json)

- `device` — str
- `train` — 2 keys · `shape, repeat_max`
- `val` — 2 keys · `shape, repeat_max`
- `test` — 2 keys · `shape, repeat_max`

### [docs/m17/reproduction.json](m17/reproduction.json)

- `counts_reproduced` — bool
- `route_layouts` — 2 keys · `paired, noise`
- `integration` — str

### [docs/m17/selection.json](m17/selection.json)

- `selected` — str
- `training` — 2 keys · `hog, resnet`

### [docs/m17/sensitivity.json](m17/sensitivity.json)

- `hog` — 2 keys · `pooled, families`
- `resnet` — 2 keys · `pooled, families`

### [docs/m18/baseline.json](m18/baseline.json)

- `outdoor_changes` — 5 keys · `inputs, runs, median_ms, p95_ms, sha256`
- `simulated_mapping` — 5 keys · `inputs, runs, median_ms, p95_ms, sha256`
- `simulated_route` — 5 keys · `inputs, runs, median_ms, p95_ms, sha256`

### [docs/m18/comparison.json](m18/comparison.json)

- `outdoor_changes` — 5 keys · `inputs, runs, median_ms, p95_ms, sha256`
- `simulated_mapping` — 5 keys · `inputs, runs, median_ms, p95_ms, sha256`
- `simulated_route` — 5 keys · `inputs, runs, median_ms, p95_ms, sha256`

### [docs/m18/viewer.json](m18/viewer.json)

- `seconds` — int
- `displayed` — int
- `assessments_per_second` — float
- `queue_ms` — 2 keys · `median, p95`
- `alignment_ms` — 2 keys · `median, p95`
- `mapping_ms` — 2 keys · `median, p95`
- `route_ms` — 2 keys · `median, p95`
- `render_ms` — 2 keys · `median, p95`
- `delay_ms` — 2 keys · `median, p95`
- `target_met` — bool
- `startup_s` — float
- `settings` — 8 keys · `width, margin, cell, extra_error, ai_epoch, simulated, pauses, final_pause`
- `diagnostic` — bool
- `expired_before_display` — int

### [docs/m7-1-simulated.csv](m7-1-simulated.csv)

10 rows excluding header. Columns in order — `scene`, `cm_per_cell`, `width_cm`, `margin_per_side_cm`, `required_cm`, `status`, `widest_confirmed_cm`, `min_row_total_cm`

### [docs/m7-3-simulated.csv](m7-3-simulated.csv)

16 rows excluding header. Columns in order — `scene`, `cm_per_cell`, `width_cm`, `margin_per_side_cm`, `required_cm`, `status`, `widest_confirmed_cm`, `min_row_total_cm`, `grid_error_cm`, `extra_error_cm`, `error_cm`, `lower_cm`, `upper_cm`, `cause`

### [docs/m8-1-transitions.csv](m8-1-transitions.csv)

9 rows excluding header. Columns in order — `slot`, `time_s`, `source_index`, `source_ms`, `processing_ms`, `status`, `cause`, `reason`, `widest_confirmed_cm`, `lower_cm`, `upper_cm`, `required_cm`, `route_shown`

### [docs/trial-manifest.csv](trial-manifest.csv)

18 rows excluding header. Columns in order — `scene_id`, `group`, `session`, `revision`, `camera`, `resolution`, `setup`, `empty`, `current`, `grid`, `width_cm`, `margin_cm`, `cell_cm`, `extra_error_cm`, `reference`, `visible`, `section_cm`, `measured_gap_cm`, `predicted_gap_cm`, `reason`

## 28 Reading directory

Use the linked topic file for current operational details. Some milestone documents are historical reports and intentionally retain the outcomes of older versions.

- [.github/ISSUE_TEMPLATE/bug.md](../.github/ISSUE_TEMPLATE/bug.md) —
- [.github/ISSUE_TEMPLATE/task.md](../.github/ISSUE_TEMPLATE/task.md) —
- [.github/pull_request_template.md](../.github/pull_request_template.md) —
- [CODE_OF_CONDUCT.md](../CODE_OF_CONDUCT.md) — Code of conduct
- [CONTRIBUTING.md](../CONTRIBUTING.md) — Contributing to Pathway Accessibility
- [README.md](../README.md) — Real-Time Pathway Accessibility Assessment Using Monocular Vision-Based Gap Estimation and Obstacle Analysis
- [docs/android.md](android.md) — Android display / M19.6
- [docs/base-paper.md](base-paper.md) — M12.1 · Base paper selection
- [docs/benchmark.md](benchmark.md) — M8.3 · 60-second timing results
- [docs/datasets.md](datasets.md) — M11 · Dataset and AI development
- [docs/development-report.md](development-report.md) — Does one continuous wheelchair-width route fit?
- [docs/development/comparison.md](development/comparison.md) — Development simulations · 10 scenes
- [docs/experiment.md](experiment.md) — M12.4 · Frozen experiment protocol, version 1
- [docs/field-check.md](field-check.md) — M5.2 · Check the scale with one camera setup
- [docs/literature-review.md](literature-review.md) — M12.2 · Computer Vision for wheelchair passage assessment
- [docs/m12/README.md](m12/README.md) — M12.5 · Matched trials
- [docs/m12/coverage.md](m12/coverage.md) — Exploratory coverage study
- [docs/m12/image-audit.md](m12/image-audit.md) — Real-image audit · frozen M11 model
- [docs/m12/review.md](m12/review.md) — Review-1 · Presentation and recording guide
- [docs/m12/scores.md](m12/scores.md) — M12.6 · Simulated clearance decisions
- [docs/m12/submission.md](m12/submission.md) — M12.8 · Private recording and submission checklist
- [docs/m13/README.md](m13/README.md) — M13 · Evidence and uncertainty
- [docs/m13/comparison.md](m13/comparison.md) — M13 · What changes when a second observation is available?
- [docs/m14/README.md](m14/README.md) — M14 · Sidewalk width estimation
- [docs/m14/report.md](m14/report.md) — M14 · Seoul width results
- [docs/m15/README.md](m15/README.md) — M15 · Camera geometry and scale
- [docs/m15/report.md](m15/report.md) — M15 · Camera geometry and measurement accuracy
- [docs/m16/README.md](m16/README.md) — M16 · Outdoor depth and accessibility benchmarks
- [docs/m16/report.md](m16/report.md) — M16 · Outdoor results
- [docs/m17/README.md](m17/README.md) — M17 / Outdoor visual classification
- [docs/m18/README.md](m18/README.md) — M18 / Vision pipeline performance
- [docs/m20/README.md](m20/README.md) — Desktop launcher
- [docs/m21/README.md](m21/README.md) — Classroom review
- [docs/methodology.md](methodology.md) — Proposed methodology
- [docs/research-gap.md](research-gap.md) — M12.3 · Can a wheelchair fit through the whole visible passage?
- [docs/roadmap.md](roadmap.md) — Pathway accessibility · Project planner
- [docs/security-options.md](security-options.md) — Security options for wheelchair route assessment
- [docs/trial-protocol.md](trial-protocol.md) — Trial protocol · draft for field use

## 29 Development history through integration

Search the subject, then inspect that revision with `git show --stat <revision>`. Later commits can supersede earlier claims. This is the history reachable from the integrated snapshot, oldest first.

- `90f110c` Scaffold monocular pathway assessment and document the evaluation plan
- `58636ec` Measure marked ground gaps from a calibrated rectangle in a PNG
- `2722ae5` Integrate WalkSafe gap detector as a metric depth baseline with synthetic checks
- `7bf98ea` Integrate WalkSafe Depth Pro with a local photo picker and paired gap boundaries
- `b25d632` Run Depth Pro in half precision on CUDA and show device and photo timings
- `f667810` Explain wheelchair use case, WalkSafe contributions and remaining validation
- `ec778e2` Check wheelchair clearance across editable ground layouts and flag uncertain routes
- `3d434bf` Plan wheelchair assessment from camera calibration through evaluation and submission
- `ceccba5` Calibrate a fixed ground rectangle and generate repeatable scaled overhead views (M5.1)
- `3924b2d` Prepare M5.2 field checks with a six-span measurement tool and shared guide
- `0a901f2` Map likely contacts and unknown ground from fixed-camera pairs and measure free spans (M6)
- `888ab34` Connect measured ground grids to wheelchair route assessment and verify simulated scenes (M7.1)
- `630168d` M7.2: Project route and bottleneck onto camera and overhead views
- `a6a36f4` M7.3: Flag borderline route widths and report provisional uncertainty
- `c1442da` M8.1: Replay calibrated recordings and clear routes on missing or hidden frames
- `b12a3aa` M8.2: Run fixed-camera assessments with fresh-frame and alignment checks
- `cf0a48a` M8.3: Benchmark fresh displays and check recovery against fixed landmarks
- `475d2b5` M9.1: Draft scoring rules and reserve 18 independent field trials
- `c232371` M9.2: Compare connected paths and summed clearance on identical maps
- `1de2f84` M9.3: Score paired observations and illustrate development failures
- `cd3bd6c` M10.1: Launch the integrated prototype from a clean core install
- `ed212f0` M10.2: Generate an offline walkthrough and keep simulated ground fixed
- `022729d` M10.3: Document development evidence and unresolved field validation
- `b525f28` M10.4: Verify development fixtures, local references and offline video
- `e47234e` Plan M11 dataset acquisition, segmentation and route integration
- `7fb4b2a` M11.1: Add resumable public dataset downloads and integrity checks
- `84004d5` M11.1: Verify all 1,011 mobile files and record Seoul transfer status
- `95fd850` M11.2: Prepare and audit video-disjoint training masks
- `1fd2386` M11.3: Set the position baseline and ResNet-18 segmentation protocol
- `59eee62` M11.4: Record RTX 4060 training run and validation-selected checkpoint
- `8ab457e` M11.5: Publish held-out pixel and per-video scores
- `acc7be7` M11.6: Add optional AI visibility checks to calibrated frames, replay and live mode
- `a4ba0fa` M11.7: Run image and sampled video inference without claiming metric clearance
- `371ff20` M11.8: Compare frozen AI and geometry on the same simulated frames
- `b6c8035` M11.8: Compare newly lost floor evidence against a fixed reference
- `6fd588e` M11.7: Launch local AI image or video review from Windows
- `d4ecde3` M11.1: Match Seoul JPEG exports to unique source IDs and check dimensions
- `8db3ba8` M11.1: Confirm all 514 Seoul images and close the dataset verification checklist
- `1f89aeb` M11.7: Read verified Seoul examples directly from the three local archives
- `f70eeda` docs(team): Publish contribution, credit and conduct standards
- `3c088c4` docs(team): Sync contributor standards with the integrated prototype
- `a4fa02a` docs(M12.1): Select monocular wheelchair study and map Review-1 requirements
- `5f64e2d` docs(M12.2): review nine recent studies on wheelchair navigation and accessibility
- `e7406c3` docs(M12.3): define the wheelchair clearance research gap and evaluation methodology
- `32a7c69` docs(M12.4): Freeze 160 paired scenarios, reference labels and scoring rules
- `4b1e243` feat(M12.5): Run matched clearance comparisons and GPU segmentation stress test
- `aa9ce1a` docs(M12.6): Report paired errors, coverage and latency across 160 simulated cases
- `c0a5f48` docs(M12.7): Prepare the 12-slide technical draft and timed presenter script
- `b1178b5` feat(M12.8): Check recording duration and PDF cover link offline
- `bfd74c8` feat(M10.2): Replay all 80 pairs of simulated clearance decisions offline
- `76b29e1` feat(M11): evaluate frozen predictions across 657 real photographs
- `23b891f` test(M12): measure second-view coverage and guard against underestimated error
- `49c5f06` docs(M13): Plan six offline evidence and coverage experiments
- `10c68ee` feat(M13.1): Test registered static views and temporal masks on four videos
- `dcbd9cf` feat(M13.2): Combine visible floor runs with Depth Pro and focal length
- `f5453e2` feat(M13.3): Scale uncertainty with observation quality and retain grid safeguards
- `0ee63fb` feat(M13.4): Benchmark 514 Seoul images with separate calibration and matched baselines
- `a043ec5` test(M13.5): Stress-test static reveals and incorrect error bounds across 512 simulations
- `de5edce` feat(M13.6): Publish matched M13 comparisons and reproduce the report with 105 tests passing
- `f0affff` docs(M14): Define width benchmark, calibration split and decision rules
- `fffca41` feat(M14.1): Reproduce M13 results and audit the largest Seoul width errors
- `41b3797` feat(M14.2): Evaluate image-guided boundaries on Mobile and refine 514 Seoul masks
- `19be6a7` feat(M14.3): Fit robust ground planes and intersect camera rays for width estimates
- `c94f53a` feat(M14.4): Separate scale fitting from empirical width uncertainty calibration
- `263fb1b` feat(M14.5): Compare seven width estimators on 344 evaluation photographs
- `7226936` feat(M14.6): Publish width accuracy and coverage results with 115 tests passing
- `e5ac672` docs(M15): Plan camera geometry, reference scaling and matched depth comparisons
- `760954a` feat(M15.1): Audit camera tags in 1508 Mobile and Seoul images
- `c80047f` feat(M15.2): Test height and orientation sensitivity on Seoul ground planes
- `2f0dfb8` feat(M15.3): Add known-segment scaling and test separate endpoints on Piano
- `1e917a4` feat(M15.4): Download and verify ten calibrated Middlebury stereo scenes
- `4a631b0` feat(M15.5): Compare five calibrated and learned methods on 251 matched point pairs
- `24642df` feat(M15.6): Report camera scale and coverage limits with 124 tests passing
- `4e90175` docs(M16): Define six outdoor experiments and independent scoring splits
- `ed8db21` feat(M16.1): Verify 17 outdoor ETH3D pairs, 242 Mobile frames and 514 Seoul records
- `a72d935` feat(M16.2): Compare outdoor depth on 2399553 matched reference pixels
- `9f879db` feat(M16.3): Evaluate depth-supported floor segmentation on 242 outdoor frames
- `61abed1` feat(M16.4): Measure outdoor openings and flag clipped boundaries
- `c621614` feat(M16.5): Compare matched sidewalk widths and decision coverage on Seoul
- `305f977` feat(M16.6): Report outdoor classification failures and verify 512 route regressions
- `2265a69` docs(planner): Outline M17 through M21 and compare security modules
- `4c58ffd` docs(m19): Plan authenticated guidance, artifact verification and audit logs
- `3d8cbf5` feat(m19.1): Verify signed profile and exact input bytes
- `9455d35` feat(m19.2): Pair camera and display over mutual TLS and validate signed decisions
- `253a229` feat(m19.3): Chain minimal display events and verify signed checkpoints
- `701f84a` feat(m19.4): Integrate secure camera and display with simulated and trained model runs
- `f8132a6` feat(m19.5): Require signed previews and audit verification in the live viewer and default demo
- `1d4d663` feat(m19.6): Send signed live status to a paired Android display over mutual TLS
- `a22c948` fix(m19.6): Prevent near-expiry guidance flicker and record Android Wi-Fi tests
- `be38423` feat(m17.1): Audit real outdoor frames and lock the visual comparison protocol
- `d376829` feat(m17.2): Extract and verify frozen image descriptors
- `bce2e7a` feat(m17.3): Fit balanced visual classifiers with video grouping
- `1f09d3e` feat(m17.4): Compare locked classifiers with the reconstructed M16 baseline
- `da4217e` feat(m17.5): Check scene transfer and support offline visual labels
- `46a6a14` feat(m17.6): Reproduce the comparison and verify route regressions
- `4ea3cbd` feat(m18.1): Record output hashes and vision performance before optimisation
- `33e1817` feat(m18.2): Accelerate mask reductions and reconstruct only the widest route
- `72525cb` feat(m18.3): Validate authenticated performance and route equivalence
- `5cf5133` feat(m20.1): Launch authenticated camera sessions and audit checks from desktop
- `d13202e` feat(m20.2): Connect signed camera profiles, Android display and offline tools
- `2c47f06` feat(m20.3): Document clean installation and classroom package verification
- `e624021` feat(m21.1): Refresh the classroom walkthrough with measured outdoor and security results
- `0ddd76f` feat(m21.2): Record release checks for the isolated classroom build
- `0656e44` docs(planner): Correct M21 session dates
- `ed71554` Merge completed vision, security and desktop work into main

## 30 End of snapshot

Return to [the next session](roadmap.md#next-session) for live priorities. The physical validation hold remains in force until the owner changes it. Keep subsequent evidence dated and separate from this baseline.
