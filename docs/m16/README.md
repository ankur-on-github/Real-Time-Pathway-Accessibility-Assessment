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
