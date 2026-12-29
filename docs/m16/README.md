# M16 · Outdoor depth and accessibility benchmarks

[Planner](../roadmap.md) · [Previous geometry results](../m15/report.md)

## Protocol fixed before inference

Keep M5.2 pending and all changes offline. Use complementary real datasets because no single source here labels a calibrated wheelchair route. Reuse of Mobile and Seoul makes this exploratory.

1. Verify the publicly labelled outdoor ETH3D low-resolution two-view scenes, Mobile Path Passability outdoor validation and test frames, and the frozen Seoul image evidence. Keep data outside Git.
2. Compare Depth Pro and OpenCV stereo against valid outdoor reference depth. Use the common valid pixels for paired errors and report availability separately. Include the full supported region for each method. Report absolute and relative errors by scene.
3. Compare the frozen M11 floor mask outside obstacle regions with a depth-supported version. Veto unsupported depths and sharp local jumps. Never infer additional free space. Score Mobile IoU and boundary agreement.
4. Locate contiguous free spans and flanking boundaries, including disconnected openings. Estimate their visible widths using camera rays. Report pixel errors against annotated floor runs separately from metric estimates. Use M13 Seoul cached depths and masks as a second evaluation.
5. Evaluate Seoul estimates against the survey with M14 archive separation. Calibrate empirical error radii on every third archive 1 member. Keep missing estimates and count 80 and 90 cm decisions. Score on archives 2–3 only.
6. On Mobile compare total visible floor, contiguous and depth-supported openings, and connected-path evidence. Select each threshold by balanced accuracy on outdoor validation only, favouring fewer incorrect clear calls on ties. Evaluate on all outdoor test frames, including subgroup counts. Treat the publisher's clear/constrained labels as a visual task, never proof of physical fit. Recheck earlier simulated routes separately.

Preserve failures and missing predictions. Do not merge denominators across tasks. No change to the operational margins or camera settings.

## M16.1 · Acquisition and verification

Run `python outdoor_data.py` after the M13 cache and prepared Mobile split. Requires 7-Zip on PATH or its standard Windows installation. The [ETH3D training downloads](https://www.eth3d.net/datasets) supply rectified grayscale stereo imagery, calibration and reference disparity. We selected the outdoor electro, facade, forest, playground and terrace groups, excluding delivery area and terrains. The 17 pairs include multiple views of the same places. Count only finite positive disparity plus offset with non-occlusion mask 255. Depth in metres equals baseline in metres times focal length in pixels divided by disparity plus offset.

[Verification](data.json) records archive checksums, dimensions, 3,030,958 reference pixels and 99 validation and 143 test Mobile images from disjoint videos. [Existing sources](../datasets.md) include Mobile and Seoul. The 514 Seoul caches match M13 image order and model signature. Local data remain ignored.

## M16.2 · Pixel depth

Run `python outdoor_depth.py` with the project Depth Pro environment. The WalkSafe adaptation takes only the left image, duplicated into three channels. OpenCV semi-global matching takes the rectified pair with a 128-pixel search and five-pixel blocks. The selected pairs have zero disparity offset. Reject missing or nonpositive predictions. Calculate absolute relative error as mean absolute error divided by the corresponding reference depth at each pixel before averaging.

[Per-scene and pooled results](depth.json) use pixels as weights, not independent statistical trials. Depth Pro returned 3,030,958 depths with 1.820 m MAE. Stereo returned 2,399,553 (79.2%). On those same pixels MAE was 1.842 m for monocular and 0.638 m for stereo. Absolute relative errors were 35.47% and 8.42%. Stereo RMSE was still 2.839 m. These measure distance along the camera axis, not opening width. The benchmark includes outdoor structures and vegetation, not exclusively paths.

## M16.3 · Fusion with the floor mask

Run `python outdoor_frames.py` then `python outdoor_masks.py`. The RTX 4060 Laptop GPU produced Depth Pro estimates for 242 original outdoor photos and M11 floor and box predictions at 160 × 288. A pixel stays eligible only if the original mask supports it, the surrounding 3 × 3 depth neighbourhood is finite and positive, and its maximum is at most 1.25 times its minimum. The rule can withhold but never add ground. Model signatures are checked against M13.

[Mask results](masks.json) show 546 withheld test pixels. Compared with the manual floor polygons excluding box regions, IoU went from 93.43% to 93.45% and boundary F1 within two pixels from 61.75% to 61.98%. These are small differences on repeated video frames. No inference of improved real-world safety follows.

## M16.4 · Visible opening boundaries

Run `python outdoor_openings.py` or add `--photo "image.jpg"` for a local preview in results/m16/openings.png. Red points mark detected endpoints. Orange runs touch a frame edge and cyan runs have both ends in view. Each of 11 rows at 60–80% image height keeps distinct spans at least five pixels wide. The metric estimate uses the longest span, median positive depth and focal length as in M13. Require six usable rows. A boundary can be a mask edge, image edge or predicted obstacle region. It need not be a physical wall.

[Results](openings.json) cover 1,573 test rows at 160 × 288. The filtered estimate missed 18 reference openings and predicted 24 extra. Mean endpoint error was 2.90 pixels on 1,494 matched rows. Mean width error including missed and extra spans was 5.33 pixels. A frame edge clipped 886 selected spans. This is an image-space evaluation.

## M16.5 · Width errors and uncertainty

Run `python outdoor_width.py`. Use the 514 Seoul records, treating every third archive 1 row as interval calibration and archives 2 and 3 as evaluation. Each rule uses its own available absolute errors with the 90% rank from M14. The stricter interior rule excludes rows where the widest opening touches the image edge. Missing estimates remain in coverage denominators.

[Results](width.json) on the 230 common photographs gave MAE of 85.63 cm for the original rule, 85.64 cm with depth filtering and 87.91 cm when clipped spans were also excluded. At 90 cm those methods resolved 45, 43 and 20 width comparisons respectively out of all 344 photographs. The field labels do not specify which row the surveyor measured. No reference width fell below 90 cm. The apparent reduction in error on the smaller interior subset alone does not establish an improvement.

## M16.6 · Visual decisions and regression

[Report](report.md) · [Visual scores by scene](visual.json) · [Manual-mask diagnostic](diagnostic.json)

Between 60% and 80% image height, the first three scores use the minimum across rows of total free pixels, longest contiguous floor run, or longest run after the depth veto. The fourth uses the largest radius admitting a four-connected path through the filtered band. Normalise by image width. These are perspective-dependent visual features. No metric scale or wheelchair dimensions enter the Mobile classifier.

Select a threshold for each score on 99 outdoor validation frames, maximising balanced accuracy and resolving ties by fewer incorrect clear calls then higher threshold. The 10 clear validation examples came from one scene type. On 143 outdoor test frames all methods gave 42.1% balanced accuracy. In a follow-up using the manual masks at the unchanged contiguous threshold, all 29 clear frames were still missed. The width rule alone does not capture the human concept of a constrained path. Do not enable these methods in live navigation.

The 160 paired and 352 stress layouts reproduced the four M13 methods’ aggregate counts. These are regression checks of the existing ground-grid algorithm, not validation of the new image methods. All 135 software tests passed. M5.2 remains deferred.

### Reproduce from the project root

- `python main.py outdoor-study --published` rebuilds the report from Git aggregates with standard Python.
- `python main.py outdoor-study` runs the benchmark with M13–M14 data, the prepared Mobile split, frozen weights, project depth and AI dependencies, requests and 7-Zip. Predictions stay under results/m16.
- `python main.py openings --photo "image.jpg"` saves the research overlay. It does not issue a wheelchair route decision.
