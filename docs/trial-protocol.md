# Trial protocol · draft for field use

## Scope and split

The public examples are software checks. They cannot be substituted for measured trials. Use separate sessions for development, physical validation and final evaluation. Keep every frame of one arrangement in its original split. Do not count video frames as independent trials.

Use three new arrangements per group, 18 test scenes in total. In each block, pair one edge and one split arrangement with the same path width and box footprint. Vary dimensions across blocks. Include a viable detour and a disconnected case among the staggered layouts. Use nominal openings below, at and above 90 cm in the near-limit group. For the hidden group, record the true footprint first and obscure it only for capture.

## Before collecting test data

Complete M5.2 and the M6 field checks separately. Freeze the Git revision, camera and fixed mount, resolution, lighting protocol, calibration file, empty reference, width, margins, cell size and a development-only error allowance. Record the planned 18 scene IDs before opening test images. Use the same capture and grid for both methods. If a parameter changes, start a new experiment and retain the old results. No held-out field run has been performed.

The software comparison uses a 70 cm chair, 10 cm per side, 5 cm cells, and a provisional ±5 cm interval. Revisit the error allowance with development measurements before freezing a field run. A verified reference comes from a separately measured plan and a 90 cm circular template. A continuous route with an exact fit counts as a reference pass. The automated interval may still return uncertain.

## Scoring

For both methods evaluate the observed width with unknown cells closed and the possible width with unknown cells open. Subtract the allowance from the former, add it to the latter, and keep disconnected widths at zero on the optimistic map. Require the lower estimate to exceed the request for a pass and the upper to fall short for a block. Otherwise return uncertain. Missing calibration or unreadable views are unassessable. Record the reason and retain those trials in the coverage count.

- False clear rate divides predicted passes on reference blocks by all reference blocks. False block rate reverses the labels. Include uncertainties in each applicable denominator.
- Report uncertain and unassessable counts separately over all trials and by group. Report the number of definite decisions. An empty denominator has no rate.
- For width error, match the same opening and ground section independently before measuring. Report mean absolute error over matched pairs and the number of missing pairs. Do not equate a summed free width to a physical gap.
- Report median and 95th-percentile display delay separately for the live benchmark. Separate startup. Retain failure examples and transition logs.
- Save anonymous IDs and relative paths locally. Publish only reviewed aggregate results and synthetic fixtures. Keep captures and personal identifiers out of Git.
