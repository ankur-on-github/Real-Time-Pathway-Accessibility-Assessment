# Pathway accessibility · Project planner

**Real-Time Pathway Accessibility Assessment Using Monocular Vision-Based Gap Estimation and Obstacle Analysis**

Computer Vision · VIT Chennai · Project report

Ankur Yadav and Rishav Kumar · Status checked 29 December 2026 · Research branch `research/m12-vision-review`

> **BCSE306L Review-1** · [Computer Vision research plan](#m12--computer-vision-research) · [Base paper](base-paper.md) · [Literature review](literature-review.md) · [Research gap and methodology](research-gap.md). M5.2 and field validation remain pending.

[Milestones](#milestones) · [Already working](#already-working) · [Next session](#next-session) · [Remaining work](#remaining-work) · [Field tests](#field-tests) · [Submission](#submission) · [Session log](#session-log)

## What the finished project will do

A fixed camera watches a short, level path. After one calibration, the operator enters a wheelchair's width and the extra space needed on each side. The prototype answers **“Does one continuous route of that width connect the entrance and exit?”** It updates the answer when an obstacle moves.

For the demonstration, a 70 cm chair with 10 cm on either side needs 90 cm. These are adjustable example dimensions. On a 180 cm path, place a 60 cm box against one edge, then move it to the centre. The amount of free space stays the same. The first layout leaves a 120 cm opening. The second leaves two 60 cm openings. The experiment tests whether checking connectivity catches mistakes made by simply adding the openings.

| What the operator sees | What it means |
| --- | --- |
| **Passable** with a route and its tightest point | The observed ground supports the requested width under the model. |
| **Blocked** with the limiting area highlighted | Even counting unknown ground as open would leave no route of the requested width. |
| **Uncertain** with a reason | Hidden ground, stale frames, unreliable calibration or measurement error could change the answer. Suppress any previous green route. |

The final screen should pair the camera image with an overhead map. Show the required width, estimated widest connected width, individual gaps, obstacles, unseen ground and when the assessment last updated. Save a report per trial so a result can be reproduced.

**Scope.** The first version uses a circular footprint, an open entrance and exit, and a level surface. It estimates geometric clearance. Chair length, turning radius, slopes, kerbs, overhead obstacles and moving-person prediction are outside this experiment. Test with marked layouts and templates. Do not use the output to direct someone through a real hazard. Bikes and other vehicle profiles belong in a later version with appropriate motion models.

## Milestones

The sequence below is the working order. The session ranges are estimates for the remaining work, with no assumed submission date. Revisit them after the first measured scene.

| ID | Outcome | Status | Needs | Suggested effort |
| --- | --- | --- | --- | --- |
| M1 | Proposal and project foundation | Done | — | Complete |
| M2 | Manual ground measurements | Done on examples | M1 | Complete |
| M3 | Photo estimates and dataset review | Prototype done | M1 | Complete |
| M4 | Wheelchair route search | Done on simulated maps | M1 | Complete |
| M5 | Scaled overhead view from the camera | M5.1 done · M5.2 deferred | M2 | 2–3 sessions |
| M6 | Map obstacles and unseen ground | Implemented on synthetic scenes | M5.1 | 2–3 sessions |
| M7 | Complete a route check from one real scene | M7.1–M7.3 simulated, field validation pending | M4, M6 | 2–3 sessions |
| M8 | Update the result on video and live input | Benchmark recorded, fixed-view retest needed | M7 | 2–3 sessions |
| M9 | Compare methods on independently measured trials | Development checks only | M7, M8 | 2–4 sessions |
| M10 | Reproducible release, demonstration and report | Prototype checked, field results pending | M9 | 2–3 sessions |
| M11 | [Dataset and AI development](#m11--dataset-and-ai-development) | Development evaluation complete | M7, M8 | Complete |
| M12 | Computer Vision research and BCSE306L Review-1 | M12.1–M12.7 drafted, M12.8 in progress | M7–M11 | In progress |
| M13 | [Evidence and uncertainty](m13/README.md) | Research runs complete, field checks pending | M11, M12 | Evaluated |
| M14 | [Width estimation](m14/README.md) | Research runs complete, field checks pending | M11, M12 | Evaluated |
| M15 | [Camera geometry and scale](m15/README.md) | Research runs complete, field checks pending | M11, M12 | Evaluated |
| M16 | [Outdoor benchmarking](m16/README.md) | Experiments complete, field checks pending | M11, M12 | Evaluated |
| M17 | [Outdoor classification](m17/README.md) | Evaluated offline, scene transfer failed | M16 | Evaluated |
| M18 | [Vision performance](m18/README.md) | Verified on simulation | M17 | Complete |
| M19 | [Authenticated decisions](android.md) | Android tested with simulated input | M8 | Complete |
| M20 | [Desktop and local deployment](m20/README.md) | Clean Windows run tested | M18, M19 | Complete |
| M21 | [Classroom review](m21/README.md) | Software checked, field and submission tasks pending | M20 | In progress |

**First integrated prototype** comes at M7. **Final project** includes the live experiment, the comparison with summed free space and the report. If time is short, preserve the measured trials and report. Use a recorded demonstration if necessary and describe any missing live capability honestly.

## Proposed release plan

These v1.0 headings are provisional. Approach A is selected for M19. See the [security options](security-options.md). M19 verification is mandatory for the live viewer and simulation. Coordinate contributions through the [contribution guide](../CONTRIBUTING.md).

### M17 Accessibility classification improvements

[Outdoor study and protocol](m17/README.md)

- [x] **M17.1** Audit outdoor images, labels and video separation. Freeze the comparison protocol.
- [x] **M17.2** Extract frozen visual features from real outdoor frames and verify reproducibility.
- [x] **M17.3** Fit and select a classifier with training videos held out in turn.
- [x] **M17.4** Evaluate locked models against M16 and inspect errors by video.
- [x] **M17.5** Test sensitivity to new scenes and add offline image inference.
- [x] **M17.6** Reproduce the comparison, run route regressions and decide whether integration is justified.

### M18 Final algorithm integration and optimisation

- [x] **M18.1** Establish a repeatable timing and output comparison on simulated layouts and outdoor image pairs.
- [x] **M18.2** Optimise change detection and route search. Require equivalent masks and routes.
- [x] **M18.3** Run the authenticated viewer and regression suite. Keep M17 offline.

### M19 Cryptography and network security

Approach A covers options 1, 2 and 6. Keep raw footage local and exclude images, GPS and personal identifiers from decision messages and logs. Media encryption and anonymisation are outside this milestone.

- [x] **M19.1** Verify signed calibration, reference, model and wheelchair profile before use.
- [x] **M19.2** Authenticate live decisions over mutual TLS and reject stale or mismatched results.
- [x] **M19.3** Protect minimal audit events with a hash chain and separate signed checkpoints.
- [x] **M19.4** Connect secure mode to the existing camera pipeline and test the full flow in simulation.
- [x] **M19.5** Require verification for the full live viewer and default simulation. Bind each preview to its signed decision and expose audit verification in the launcher.
- [x] **M19.6** Implement the [Android display](android.md) with mutual TLS and signed status replies. Verify the packaged receiver on laptop loopback.
- [x] **M19.6 field check** [Physical Android Wi-Fi test](android.md#android-wi-fi-test) with simulated input. Verified pairing, reconnection, withdrawal on expiry and shutdown, and recovery.

Faculty submission tasks are deferred until requirements arrive.

### M20 Application interface and deployment

- [x] **M20.1** Provide one desktop entry point for the authenticated demo, camera and audit verification.
- [x] **M20.2** Connect approved camera profiles, Android display settings and offline tools.
- [x] **M20.3** Build and validate a local classroom distribution from tracked files only.

### M21 Testing, documentation and final presentation

- [x] **M21.1** Refresh the offline walkthrough and project report from verified evidence.
- [x] **M21.2** Check the complete software suite and the shareable classroom build.
- [ ] **M21.3** Add physical results and complete faculty-specific submissions when available.

## Already working

- [x] **M1.1** Defined the problem, single-camera approach, comparison method and evaluation questions in the proposal and [methodology](methodology.md).
- [x] **M1.2** Set up the [public repository](https://github.com/ankur-on-github/Real-Time-Pathway-Accessibility-Assessment), Python environment, collaboration workflow and tests. `main.py` checks imports only.
- [x] **M2.1** Built [manual measurement](../measure.py). Mark four rectangle corners and two ground points. The synthetic example returns 120 cm. Tests include an oblique camera and invalid geometry. Physical error is still unknown.
- [x] **M3.1** Adapted [WalkSafe](https://github.com/shahalam22/WalkSafe/tree/5c33a15e34af270545024089b1b73beee2c22cb1) and [Apple Depth Pro](https://huggingface.co/apple/DepthPro-hf) for local inference. Kept the original gap detector as a baseline. Added paired-edge checks, image selection, annotations and saved results in the [photo tool](../photo_gaps.py).
- [x] **M3.2** Timed two images on the RTX 4060 Laptop GPU. With the model loaded, the median of five runs was 1.01 s for the bus and 0.90 s for the street. The bus estimates were 19.4 cm and 146.3 cm, the latter uncertain. The street had no qualifying edge pair. Neither photo has a measured reference width. These timings apply only to the photo tool.
- [x] **M3.3** Reviewed public datasets and ran five sample frames. An uncertain 12 cm opening appeared in a scene labelled clear. This illustrates why the photo tool alone cannot decide passage. No custom training has taken place.
- [x] **M4.1** Built [grid conversion](../src/occupancy_grid.py), [route search](../src/path_assessment.py) and the [editable demo](../route_demo.py). They support side margins, unknown cells, widest connected width, a bottleneck and the summed-width comparison.
- [x] **M4.2** Verified all 20 automated tests at the planning checkpoint. The suite covers manual geometry, depth inputs, photo boundaries and simulated routes. Physical measurements and live operation still need validation.

**Repository checkpoint.** The planner, route demo and calibration work are now available on `feature/camera-calibration`. At the initial review, GitHub `main` held the initial scaffold at `90f110c`. The photo work was on `feature/photo-depth` at `f667810` in [PR #1](https://github.com/ankur-on-github/Real-Time-Pathway-Accessibility-Assessment/pull/1). The local `feature/wheelchair-clearance` branch includes that work plus M4 at `ec778e2`. Continue from the latest project work. A fresh checkout of that initial `main` will lack the demos.

## Calibration progress

### M5.1 · Turn four ground points into an overhead view

**Input.** Begin with a synthetic image of a known rectangle so development can start without a campus visit. Then use a clear photograph with four measured corners. Reuse the corner order in [the manual tool](../src/ground_measurement.py), starting at the far left and moving clockwise.

- [x] **M5.1a** Implement the camera-to-ground mapping in [calibration.py](../src/calibration.py). Reject crossed, repeated or nearly collinear points and invalid dimensions.
- [x] **M5.1b** Implement [perspective_transform.py](../src/perspective_transform.py). Generate a top-down image at a known centimetres-per-pixel scale. Explicitly label entrance, exit and left/right. Convert the image orientation to grid row zero at the entrance.
- [x] **M5.1c** Save the input dimensions, corner coordinates, orientation, scale and camera setup ID. Test that reopening the same setup reproduces the same view and that changed image dimensions invalidate it.

**M5.1 acceptance check passed.** Independent check points on a synthetic perspective image land within one output pixel of their known positions, the orientation is correct, invalid input tests pass and a labelled before/after pair can be inspected. Run `python calibrate.py --demo` to regenerate the labelled preview. Local example in `results/calibration-20261222-135149-754277/comparison.png`.

## Next session

Continue from research/m12-vision-review. M21.3 next. Await faculty submission requirements for M19. Review outdoor results before any deployment. Keep M5.2 deferred and M12.8 personal submission pending.

### M5.2 · Prove the scale in a real scene

**[Open the field guide](field-check.md)** · The six-span comparison tool is ready. Physical data is pending. Keep M5.2a–c open until evidence is recorded.

- [ ] **M5.2a** Choose a controlled, flat, unobstructed area. Fix one phone or webcam in place. Mark four corners, measure the rectangle, lock the resolution and zoom, and capture an empty reference. Record a short empty clip to check for drift.
- [ ] **M5.2b** Tape-measure independent spans at the near, middle and far ends. Use at least two spans at each depth. Keep these check points separate from the calibration corners.
- [ ] **M5.2c** Compare each physical length with the overhead measurement. Save the errors and images. A proposed pilot target is at most 5 cm absolute error on each of six spans. If it fails, investigate lens distortion, point placement, camera movement and uneven ground. Retest before trusting the scale.

This target is a project planning choice. Passing it tests geometry only. End-to-end uncertainty also includes obstacle location and grid resolution.

## Remaining work

### M6 · Map the ground

- [x] **M6.1** Compare the current frame to the empty reference in [obstacle_detection.py](../src/obstacle_detection.py). Begin with one stationary box. Separate lighting changes and shadows from physical obstacles. Estimate the contact area on the floor. Projecting the whole upright object would distort its footprint.
- [x] **M6.2** Mark the path boundary, occupied footprints and unseen ground. Convert aligned masks into the existing grid with free, blocked and unknown cells. Keep the centimetres-per-cell scale explicit. Show the masks beside the original photograph.
- [x] **M6.3** Implement [gap_estimation.py](../src/gap_estimation.py). Measure each consecutive run of free cells and its position. Keep separate values for the largest individual gap and the sum across that row. Test a finer grid to check whether the result changes.

**Synthetic checks passed.** The five layouts in `python map_ground.py --demo` cover empty, edge, centre, hidden patch and shadow. The box contact row starts 100 cm from the entrance at both scales. At 1 cm per cell the two central gap edges match the known 60 and 120 cm coordinates. At 5 cm per cell the left edge is 5 cm early and the right edge matches. The simulated shadow produced unknown cells and no blocked cells.

- [ ] **M6 field check after M5.2.** Repeat with a measured box and independently marked contact points under changing light. Record edge errors, missed obstacles and shadow effects.

**Finish when** an empty path, an edge obstacle, a central obstacle and a hidden patch each produce inspectable maps. Check visible edges against measured positions. Verify that a boundary is never counted as open and that occluded floor remains unknown. Record edge errors and the effect of shadows.

**Training decision.** Start with the fixed-camera comparison. If it repeatedly misses low obstacles or mistakes lighting changes for obstructions, compare a lightweight free-space model or depth-assisted masks on the same development scenes. Only adopt the extra model if it improves the route decisions and fits the processing budget. Keep the final test scenes untouched.

### M7 · Connect a real image to the route planner

- [x] **M7.1** Feed the measured grid into `assess(grid, cm_per_cell, width_cm, margin_cm)`. Verify units and axis order with a known off-centre example. Keep the manual grid editor and the uncalibrated photo tool available for diagnosis.
- [x] **M7.2** Implement the combined display in [visualization.py](../src/visualization.py). Draw the route and narrowest point on the map and project them back onto the photograph. Show the width required, width available, individual openings, status and reason. Save the map, overlay and machine-readable result together.
- [x] **M7.3** Add an uncertainty rule for marginal cases. Use development measurements and grid sensitivity to bound the error. If that interval crosses the requested clearance, return uncertain. Keep this error allowance separate from the user's side margin.

**Finish when** one workflow takes a calibrated still image through to a route decision without hand-drawing the grid. Replay the edge, centre, staggered and hidden examples. Changing the requested width must recalculate the decision without recalibrating the camera. Confirm that lost calibration suppresses any previous route.

### M8 · Move from a single image to a live camera

- [x] **M8.1** Replay a recorded sequence with an empty path, an obstacle entering, a blocked view and a reopening. Save frame times, status transitions and reasons. Check that a dropped frame or hidden camera cannot leave an old passable result on screen.
- [x] **M8.2** Connect the fixed camera to the same processing steps. Prefer the newest frame and keep the interface responsive. Pause assessment on camera movement or stale input. Provide recalibration and recovery controls.
- [x] **M8.3** Measure capture-to-display delay and completed assessments per second, including the slowest stages. A proposed demonstration target is at least two fresh assessments per second with 95% of delays below one second over a 60-second run. Benchmark the calibrated approach before running Depth Pro on every frame.

**Finish when** a recorded sequence and a live run show the expected changes and recover from interrupted input. Record hardware, resolution, update rate and delays. If the target is missed, report the actual rate and document what limits it.

### M9 · Evaluate and compare

- [ ] **M9.1** Agree on the trial set and scoring rules before final testing. Keep exploratory sessions separate. Freeze the code revision, camera settings, margin, grid scale and uncertainty rule.
- [ ] **M9.2** Run both methods on the same maps. The baseline compares the smallest row sum with the requested clearance. The proposed method checks whether one path connects both ends. Apply the same visibility policy to both and identify unassessable cases.
- [ ] **M9.3** Save raw observations and produce a comparison table, a width-error plot, one paired layout illustration and a failure analysis. Check whether the connected method reduces false clear decisions without simply returning uncertain more often.

**Finish when** every reported number can be reproduced from the recorded trials and another person can trace one correct and one difficult result from image to decision. A finding of no improvement is a valid outcome.

## M11 · Dataset and AI development

Keep M5.2 deferred. This phase evaluates image segmentation independently of metric accuracy. Keep raw images, annotations, private outputs and weights outside Git. Preserve source video splits. Select models on validation data and reserve the test set for the frozen model.

- [x] **M11.1** Download and verify Mobile Path Passability and check the matching Seoul images and measurements.
- [x] **M11.2** Convert annotations to aligned targets and audit splits and class coverage.
- [x] **M11.3** Select a segmentation model and evaluate a reproducible baseline.
- [x] **M11.4** Train on the GPU and save checkpoints with configuration and validation results.
- [x] **M11.5** Evaluate the selected checkpoint on held-out images with IoU, precision, recall and F1.
- [x] **M11.6** Integrate the segmentation output with the calibrated planner while preserving uncertainty.
- [x] **M11.7** Test image and video inference, including cases without calibration.
- [x] **M11.8** Compare methods on identical inputs and document limitations and next steps.

**Follow-up** · [Real-image audit](m12/image-audit.md) on 657 photos. Pixel labels and field widths cannot validate route decisions.

## M12 · Computer Vision research

**Working title** · Vision-Based Wheelchair Accessibility Assessment Using Semantic Segmentation and Continuous Clearance-Aware Path Planning

Use Computer Vision as the primary domain. The proposed contribution is a pre-traversal assessment for a specified footprint. Treat AI as optional evidence. Separate existing team implementation from the new course comparison. Confirm reuse and attribution expectations before submitting.

- [x] **M12.1** Select a recent, peer-reviewed journal paper. Inspect its first page, methodology, limitations and evaluation. See [selection and study notes](base-paper.md).
- [x] **M12.2** Review nine additional papers from 2023–2026. See the [three literature tables and IEEE references](literature-review.md). Recheck the five-year cutoff at submission.
- [x] **M12.3** [Research gap, proposed method, architecture and KPIs](research-gap.md). Compare false clears and coverage for a fixed camera across connected and disconnected openings. Prior work already covers planning and width estimation.
- [x] **M12.4** [Freeze 160 paired scenarios, reference labels and scoring rules](experiment.md).
- [x] **M12.5** [Run matched clearance comparisons and GPU segmentation stress test](m12/README.md).
- [x] **M12.6** [Report paired errors, coverage and latency across 160 simulated cases](m12/README.md).
- [x] **M12.7** [Prepare the 12-slide technical draft and timed presenter script](m12/review.md).
- [ ] **M12.8** [Offline checks and submission guide](m12/submission.md) ready. Record the 4–5 minute explanation with the presenter’s face clearly visible throughout. Verify sharing, insert the video link on slide 1, export the complete PDF, check the link and submit the PDF in Teams.

**Exploratory follow-up** · [Coverage and second views](m12/coverage.md). Keep the original 5 cm error setting until independent validation. M5.2 remains deferred.

### Review-1 compliance checklist

Follow the supplied nine-slide template in order. Use its allowed duplicates. The rubric awards 6 marks for the deck and 4 for the video.

1. Title, candidate name, registration number, slot, photo and video link. Written instructions specify Anyone with the link – Viewer. The template mentions edit access. Use Viewer unless the instructor clarifies otherwise.
2. Base paper title, journal and year with the actual first-page image including abstract.
3. Introduction, background, problem and objectives in 1–2 slides.
4. Literature review in 1–3 slides, 7–10 recent papers. Include number, authors/year, title/source, method, findings and research gap. End with the gaps.
5. Research gap and proposed method in 1–2 slides.
6. Architecture diagram with calibrated and optional learned components distinguished.
7. Integrated modules and algorithms still to implement. Include the faculty’s requested comparison and KPIs here or alongside the proposed method.
8. IEEE references with a matching citation for every entry.
9. Thank you.

## M13 · Evidence and uncertainty

[Protocol and results](m13/README.md). Experimental only. M5.2 stays pending.

- [x] **M13.1** Test multi-frame observations and alignment safeguards.
- [x] **M13.2** Fuse monocular depth with segmentation for image width estimates.
- [x] **M13.3** Apply evidence-dependent uncertainty and test conservative decisions.
- [x] **M13.4** Benchmark field width estimates on Seoul with separate calibration data.
- [x] **M13.5** Stress-test errors, occlusion and failed assumptions.
- [x] **M13.6** Compare methods and decide whether the evidence supports deployment.

## M14 · Width estimation

[Protocol and findings](m14/README.md). Keep M5.2 pending.

- [x] **M14.1** Audit large errors and missing predictions.
- [x] **M14.2** Refine boundaries and test on real images.
- [x] **M14.3** Recover ground planes from camera rays and depth.
- [x] **M14.4** Calibrate scale and estimate residual uncertainty separately.
- [x] **M14.5** Compare width methods on matched photographs.
- [x] **M14.6** Recheck coverage and decide whether to deploy.

## M15 · Camera geometry and scale

[Protocol and findings](m15/README.md). Keep M5.2 pending.

- [x] **M15.1** Audit camera metadata and calibration evidence.
- [x] **M15.2** Test camera height and orientation geometry.
- [x] **M15.3** Implement known-length reference scaling.
- [x] **M15.4** Verify real calibrated stereo and depth datasets.
- [x] **M15.5** Compare learned and geometric distances on matched points.
- [x] **M15.6** Reassess width errors, coverage and deployment limits.

## M16 · Outdoor benchmarking

[Protocol and findings](m16/README.md). M5.2 remains pending.

- [x] **M16.1** Acquire and verify outdoor stereo and pedestrian data.
- [x] **M16.2** Compare monocular and stereo depth outdoors.
- [x] **M16.3** Integrate depth with outdoor floor segmentation.
- [x] **M16.4** Measure contiguous openings and obstacle boundaries automatically.
- [x] **M16.5** Evaluate width error, uncertainty and missing predictions.
- [x] **M16.6** Compare end-to-end visual accessibility methods and route regressions.

## Field tests

**Proposed evaluation set.** Collect three independently arranged layouts in each of the six groups below, for 18 held-out scenes. Use additional scenes for development. Repeated frames of the same arrangement do not count as extra scenes. Keep the example dimensions for the demonstration and vary them in the trials.

| Group | What to arrange | What to check |
| --- | --- | --- |
| Clear path | No obstacle, different path widths | A missing obstacle pair must not automatically mean blocked. |
| Edge opening | One wide passage next to a box | Compare the width with a tape measurement. |
| Split opening | Same box centred, same total free width | Compare two narrow gaps against the single wide opening. |
| Staggered obstacles | Vary the separation along the path | Include both a viable detour and a disconnected arrangement. |
| Near the limit | Illustrative gaps of 85, 90 and 95 cm for a 90 cm request | Check exact fits and when measurement uncertainty changes the answer. |
| Hidden or changing view | Hide a critical patch, then reveal it | Check when uncertainty is necessary and when the answer recovers. |

**Independent reference.** Measure path boundaries, obstacle footprints and their offsets with a tape. Trace them on a scaled plan and check whether a matching circular template can travel the whole route. For hidden scenes, record the true layout before occlusion and separately record what the camera can see. Do not use the program's own output as the reference.

| Record for every trial | How to use it |
| --- | --- |
| Scene ID, capture session, layout, camera setup, grid size, code revision and file paths | Replay the result and prevent closely related frames appearing in different splits. |
| Requested width, side margin, physical gap, predicted gap, reference passage and visibility | Match the same opening and the same ground section. Flag missed detections separately. |
| Both decisions, estimated bottleneck, reason for uncertainty, delay and output files | Trace errors to calibration, obstacle mapping, route search or timing. |

**Report the following measures.**

- Mean absolute width error in centimetres over matched measurements, plus the matched count and the number missed.
- False clear rate for each method, calculated as blocked reference trials called passable divided by all blocked reference trials. Also report the reverse error on passable trials.
- Uncertain count and fraction over all trials, broken down by layout. Show counts alongside percentages and mark empty denominators as unavailable.
- Completed assessments per second, median and 95th-percentile delay, changes in status after an obstacle moves and failures on hidden ground. Separate startup from steady operation.

### Data available when needed

| Resource | Available now | Best use |
| --- | --- | --- |
| [Mobile Path Passability](https://huggingface.co/datasets/VasilchikovAV/Mobile_path_passability_dataset) | 994 images with labels, metadata and 30 separate source videos | Free-space masks and obstacle boxes. Preserve the source-video splits. A constrained label alone does not establish wheelchair clearance. |
| [Seoul Sidewalk Accessibility](https://zenodo.org/records/22908353) | Measurement CSV for 514 entries. All 514 JPEG exports decoded and matched. Smallest listed width is 92 cm. | Separate width experiments after checking camera geometry and section correspondence. No below-90 cm example in these records. |
| [GMRPD](https://github.com/HKUSTGZ-IADC/GMRPD) and [TrueSight](https://documents.uow.edu.au/~phung/TrueSight.html) | References only | Optional depth and scene recognition comparisons. Verify access terms before acquisition. |
| Campus experiment | Still to collect | Main evidence for gap accuracy and continuous passage. |

Keep raw photos, clips, weights and unredacted results outside tracked files. Link or cite data sources, check permission for any published examples and use anonymous scene IDs. The local comparison lives under `data/images/field-study/` and is excluded from Git.

## Submission

### M10 · Finish the demonstration and report

- [ ] **M10.1 · Software.** Integrate reviewed branches in dependency order. Test setup from a clean copy with documented dependencies. Provide one launch command, a calibration example, a small shareable replay, a test command and CPU/GPU notes. Record the release commit.
- [ ] **M10.2 · Demonstration.** [Offline paired simulation viewer](m12/README.md) ready. Show the empty scene, enter the width and margin, move the box from edge to centre, then show a staggered path and an occlusion. Point out where the summed-width answer differs. End with measured performance and one limitation. Keep an offline recording for backup.
- [ ] **M10.3 · Report.** Include problem and motivation, prior work, original contributions, architecture, calibration and grid design, experiment protocol, results, failures, limitations, conclusion, future work and references. Cite WalkSafe, Depth Pro and each dataset used. Keep permission records and university identifiers out of the public repository.
- [ ] **M10.4 · Final review.** Reproduce the tables, check captions and units, run the full test suite, verify links, confirm the demonstrated version matches the report and prepare the required submission files. Record remaining limitations before marking the project complete.

**Finish line.** A reviewer can run the prototype, inspect how it reached a decision, replay the same comparison and understand which claims the measurements support. No claim of safe independent navigation follows from the experiment.

## Session log

Either teammate can pick up a ready task. Use its ID in the issue or branch description, check the box only after its finish check passes, and update the milestone table and resume line. If blocked, record what is missing. Keep the next action small enough for one session.

| Date | Task | Evidence or blocker | Next action |
| --- | --- | --- | --- |
| 22 Dec 2026 | M1–M4 reviewed | Local baseline `ec778e2`. All 20 tests passed. No calibrated scene-to-route result yet. | M5.1a · Map four measured points using a synthetic fixture. |
| 22 Dec 2026 | M5.1a–c complete | 27 tests passed. Five independent synthetic marker centres, maximum error 0.173 px rounded up. Saved setup reproduced the same pixels. | M5.2a · Capture the fixed empty scene and measurements. |
| 22 Dec 2026 | M5.2 preparation | Six-span tool and guide added. 29 tests passed, simulated GUI run verified. No field measurements yet. | M5.2a · Fix the camera and capture the reference. |
| 22 Dec 2026 | M6.1–M6.3 software | 38 tests passed. M5.2 and M6 field checks remain pending. Run Open Ground Map.cmd to inspect five fixtures. | M7.1 · Feed simulated grids into the route checker. |
| 22 Dec 2026 | M7.1 · Simulations | [Ten map-to-route checks](m7-1-simulated.csv), mirrored geometry and margin changes verified. 41 tests passed. | M7.2 · Overlay confirmed routes and bottlenecks. M5.2 still pending. |
| 22 Dec 2026 | M7.2 · Simulations | [Camera and map overlays](m7-2-edge.png) checked across five layouts at two scales. All ten decisions and widths matched M7.1. 44 tests passed. | M7.3 · Handle borderline widths. M5.2 remains pending. |
| 22 Dec 2026 | M7.3 · Simulations | [16 checks](m7-3-simulated.csv) including nominal 85, 90 and 95 cm gaps. Provisional error of one cell with a 1 cm floor. 48 tests passed. | M8.1 · Recorded replay. M5.2 and field error estimates pending. |
| 22 Dec 2026 | M8.1 · Recorded replay | [40 frames, nine logged states](m8-1-transitions.csv) including a dropped frame, blockage, covered camera and recovery. Verified the encoded route on every frame. 51 tests passed. | M8.2 · Live camera. M5.2 remains pending. |
| 22 Dec 2026 | M8.2 | BisonCam diagnostic at 640 × 480 completed 46 assessments in seven seconds including startup. Movement and loss of input tested separately with fixtures. | M8.3 · Benchmark camera processing for 60 seconds. |
| 22 Dec 2026 | M8.3 | [Timing report](benchmark.md). Synthetic target passed. Webcam target missed after alignment loss. | M9.1 · Prepare the evaluation protocol and trial manifest. |
| 22 Dec 2026 | M9.1 draft | [Protocol](trial-protocol.md) and 18 anonymous trial IDs drafted. Field freeze pending. | M9.2 · Compare both methods on the same development grids. |
| 22 Dec 2026 | M9.2 development | Both methods evaluated on 10 development maps. Field trials still open. | M9.3 · Generate the comparison table, error plot and failure review. |
| 22 Dec 2026 | M9.3 development | [Simulated comparison](development/comparison.md) with raw observations, matched openings and failure examples. Field report pending. | M10.1 · Check the integrated prototype from a clean copy. |
| 22 Dec 2026 | M10.1 prototype | Windows clean install passed 62 tests, replay, calibration and comparison. Release review pending. | M10.2 · Build a reproducible offline walkthrough. |
| 22 Dec 2026 | M10.2 prototype | 35-second walkthrough generated. Verified the moving box preserves the path edges. | M10.3 · Write the development report and clearly separate field work. |
| 22 Dec 2026 | M10.3 draft | [Development report](development-report.md) documents provenance, methods, results and limitations. | M10.4 · Reproduce the development artifacts and check the prototype package. |
| 22 Dec 2026 | M10.4 prototype | Clean review passed 66 tests. Regenerated the synthetic observations and charts, decoded all 140 walkthrough frames and checked local links. | Retest with a stationary setup. M5.2 deferred. |
| 22 Dec 2026 | M11.1 | All mobile checksums verified. Seoul CSV and protocol verified, imagery pending. | M11.2 |
| 22 Dec 2026 | M11.2 | 994 frames decoded with separate free-space polygons and obstacle regions. 21/5/4 videos. | M11.3 |
| 22 Dec 2026 | M11.3 | Position prior validation IoU 0.6144 floor and 0.0000 box regions. | M11.4 |
| 22 Dec 2026 | M11.4 | Epoch 6 selected from 15. Validation mean IoU 83.60%. | M11.5 |
| 22 Dec 2026 | M11.5 | 143 test frames from four videos. Floor IoU 93.43%, obstacle-region IoU 87.69%. | M11.6 |
| 22 Dec 2026 | M11.6 | Support can only remove free cells. Verified 30 simulated live assessments in six seconds. | M11.7 |
| 22 Dec 2026 | M11.7 | Validation image and 29 decoded clip frames checked on CUDA. No metric result. | M11.8 |
| 22 Dec 2026 | M11.8 | Strict support withheld both clear scenes. Keep AI optional. | Field checks deferred |
| 22 Dec 2026 | M11.8 follow-up | [Change-only comparison](ai/change-review.json) retained both clear synthetic routes. All 73 tests passed. | Collect independent fixed-camera evidence later. |
| 22 Dec 2026 | M11.1 complete | Verified 1,011 mobile files and five Seoul files. Matched 514 decoded photos by unique stem and dimensions. All 75 tests passed. | M5.2 still deferred. |
| 22 Dec 2026 | M11.7 Seoul | Verified local archive inference for rows 1, 171 and 341 without using reference widths. | Metric field testing still deferred. |
| 28 Dec 2026 | M12.1 | [2026 wheelchair paper](base-paper.md) checked against Review-1 and the project. | M12.2 literature matrix |
| 28 Dec 2026 | M12.2 | [Nine supporting papers](literature-review.md) screened and grouped for Review-1. Ten distinct DOIs including the base. | M12.3 formal research gap |
| 28 Dec 2026 | M12.3 | [Review-1 methodology](research-gap.md) checked against the template and implemented decision rule. All 75 tests passed. Physical validation pending. | M12.4 matched experiment design |
| 28 Dec 2026 | M12.4 | [Freeze 160 paired scenarios, reference labels and scoring rules](experiment.md) | M12.5 |
| 28 Dec 2026 | M12.5 | [Run matched clearance comparisons and GPU segmentation stress test](m12/README.md) | M12.6 |
| 28 Dec 2026 | M12.6 | [Report paired errors, coverage and latency across 160 simulated cases](m12/README.md) | M12.7 |
| 28 Dec 2026 | M12.7 | [Prepare the 12-slide technical draft and timed presenter script](m12/review.md) | M12.8 |
| 28 Dec 2026 | M12.8 prep | [Offline checks](m12/submission.md) tested with synthetic inputs. All 85 tests passed. | Personal fields, recording and submission pending |
| 29 Dec 2026 | M13 | Plan six offline evidence and coverage experiments | M13.1 |
| 29 Dec 2026 | M13.1 | Test registered static views and temporal masks on four videos | M13.2 |
| 29 Dec 2026 | M13.2 | Combine visible floor runs with Depth Pro and focal length | M13.3 |
| 29 Dec 2026 | M13.3 | Scale uncertainty with observation quality and retain grid safeguards | M13.4 |
| 29 Dec 2026 | M13.4 | Benchmark 514 Seoul images with separate calibration and matched baselines | M13.5 |
| 29 Dec 2026 | M13.5 | Stress-test static reveals and incorrect error bounds across 512 simulations | M13.6 |
| 29 Dec 2026 | M13.6 | Publish matched M13 comparisons and reproduce the report with 105 tests passing | Field evidence pending |
| 29 Dec 2026 | M14 | Define width benchmark, calibration split and decision rules | M14.1 |
| 29 Dec 2026 | M14.1 | Reproduce M13 results and audit the largest Seoul width errors | M14.2 |
| 29 Dec 2026 | M14.2 | Evaluate image-guided boundaries on Mobile and refine 514 Seoul masks | M14.3 |
| 29 Dec 2026 | M14.3 | Fit robust ground planes and intersect camera rays for width estimates | M14.4 |
| 29 Dec 2026 | M14.4 | Separate scale fitting from empirical width uncertainty calibration | M14.5 |
| 29 Dec 2026 | M14.5 | Compare seven width estimators on 344 evaluation photographs | M14.6 |
| 29 Dec 2026 | M14.6 | Publish width accuracy and coverage results with 115 tests passing | Field evidence pending |
| 29 Dec 2026 | M15 | Plan camera geometry, reference scaling and matched depth comparisons | M15.1 |
| 29 Dec 2026 | M15.1 | Audit camera tags in 1508 Mobile and Seoul images | M15.2 |
| 29 Dec 2026 | M15.2 | Test height and orientation sensitivity on Seoul ground planes | M15.3 |
| 29 Dec 2026 | M15.3 | Add known-segment scaling and test separate endpoints on Piano | M15.4 |
| 29 Dec 2026 | M15.4 | Download and verify ten calibrated Middlebury stereo scenes | M15.5 |
| 29 Dec 2026 | M15.5 | Compare five calibrated and learned methods on 251 matched point pairs | M15.6 |
| 29 Dec 2026 | M15.6 | Report camera scale and coverage limits with 124 tests passing | Field evidence pending |
| 29 Dec 2026 | M16 | Define six outdoor experiments and independent scoring splits | M16.1 |
| 29 Dec 2026 | M16.1 | Verify 17 outdoor ETH3D pairs, 242 Mobile frames and 514 Seoul records | M16.2 |
| 29 Dec 2026 | M16.2 | Compare outdoor depth on 2399553 matched reference pixels | M16.3 |
| 29 Dec 2026 | M16.3 | Evaluate depth-supported floor segmentation on 242 outdoor frames | M16.4 |
| 29 Dec 2026 | M16.4 | Measure outdoor openings and flag clipped boundaries | M16.5 |
| 29 Dec 2026 | M16.5 | Compare matched sidewalk widths and decision coverage on Seoul | M16.6 |
| 29 Dec 2026 | M16.6 | Report outdoor classification failures and verify 512 route regressions | Field evidence pending |
| 29 Dec 2026 | Planning | Outline M17 through M21 and compare security options | Selection pending |
| 29 Dec 2026 | M19 | Select Approach A and plan options 1, 2 and 6 | M19.1 |
| 29 Dec 2026 | M19.1 | Verify signed profile and exact input bytes (tests passed) | M19.2 |
| 29 Dec 2026 | M19.2 | Pair camera and display over mutual TLS and validate signed decisions (tests passed) | M19.3 |
| 29 Dec 2026 | M19.3 | Chain minimal display events and verify signed checkpoints (tests passed) | M19.4 |
| 29 Dec 2026 | M19.4 | Integrate secure camera and display with simulated and trained model runs (tests passed) | Faculty requirements |
| 29 Dec 2026 | M19.5 | Require authenticated live previews and provide a [demo](../README.md#secure-live-mode) | Field validation deferred |
| 29 Dec 2026 | M19.6 | [Phone display](android.md) verified 89 replies for 80 synthetic assessments in 9 seconds on TCP loopback | Physical Android check pending |
| 29 Dec 2026 | M19.6 field check | [Four Android sessions](android.md#android-wi-fi-test), 526 verified replies. Fixed and retested near-expiry flicker. | M5.2 deferred |
| 29 Dec 2026 | M17.1 | 813 images checked across 24 videos. No cross-split duplicate images. | M17.2 |
| 29 Dec 2026 | M17.2 | 813 outdoor feature pairs checked on CUDA and CPU. | M17.3 |
| 29 Dec 2026 | M17.3 | ResNet selected on 17 training folds. Threshold frozen. | M17.4 |
| 29 Dec 2026 | M17.4 | 143 test frames. Balanced accuracy 64.6%, false clears 2/114. | M17.5 |
| 29 Dec 2026 | M17.5 | ResNet 49.0% pooled across held-out scene families. Keep offline. | M17.6 |
| 29 Dec 2026 | M17.6 | Reproduced all counts and 512 layout regressions. No live classifier override. | M18.1 |
| 29 Dec 2026 | M18.1 | Timed 24 real image pairs and 16 simulated grid cases. | M18.2 |
| 29 Dec 2026 | M18.2 | All output hashes matched. 150 randomised routes matched BFS. | M18.3 |
| 29 Dec 2026 | M18.3 | 648 displays in 60 seconds, 164 tests passed, 512 layouts matched. | M20.1 |
| 29 Dec 2026 | M20.1 | Exercised desktop controls and verified 1,220 events across eight sessions. | M20.2 |
| 29 Dec 2026 | M20.2 | Checked all five launcher views and phone restrictions. | M20.3 |
| 29 Dec 2026 | M20.3 | Clean install verified 35 assessments. 162 tests passed, four optional skips. | M21.1 |
| 29 Dec 2026 | M21.1 | Decoded 53-second presentation and retained shorter version. | M21.2 |
| 29 Dec 2026 | M21.2 | 167 tests passed. Clean archive and 212 video frames verified. | M21.3 |

Run `./.venv/Scripts/python.exe -m unittest discover -v` from the project root on Windows. For each new entry, record the date, task ID, commit or result path, test outcome, any blocker and the next action.
