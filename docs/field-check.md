# M5.2 · Check the scale with one camera setup

**Status** — The tool is ready. The physical trial is pending. The 5 cm limit below is a proposed project target for the ground transform only.

## What to capture

Use a fixed phone facing a flat, empty floor, a measuring tape and small removable tape marks. No wheelchair, model training or special camera is needed. Avoid people and keep the camera still. Do not change zoom, crop, orientation or resolution.

1. Mark a rectangle on the floor with its short side facing the camera. For example, use 120 × 240 cm if space allows. Measure the actual width and length and check that the diagonals match. All four corners must be visible.
2. Capture an empty reference photo and a short empty clip from that position. Check for camera movement. If video uses a different field of view, use frames from one continuous fixed recording instead.
3. Inside the rectangle, mark two separate segments in each third. Aim for one across the path and one along it. Use visible endpoints, away from the corners and third boundaries. Label the pairs N1, N2, M1, M2, F1, F2. Measure centre to centre with the tape and write the lengths down before checking the image.
4. Take one marked photo from the same position. Keep the empty reference for the later obstacle comparison. Save originals in the ignored data folders.

| Segment | Tape reading in cm | Where to click in the overhead view |
| --- | --- | --- |
| N1 and N2 | ___ and ___ | Top third, closest to the camera |
| M1 and M2 | ___ and ___ | Middle third |
| F1 and F2 | ___ and ___ | Bottom third, farthest from the camera |

## Run the check

1. Launch **Open Calibration.cmd**. Open the marked photo. Enter a unique setup ID, the measured rectangle dimensions in cm and a scale such as 1 cm per pixel. Click far left, far right, near right, near left. Generate the view.
2. Launch **Open Scale Check.cmd** and select the generated `results/calibration-…/setup.json`. The tool uses the matching `overhead.png`. Keep those files together.
3. Click both endpoints of N1 and enter its tape length. Repeat in the order above. Use **Undo** for mistakes. Use **Save report** after six entries.
4. Inspect the new `check-…` folder. It contains the marked preview, setup, six readings with pixel coordinates and errors in `spans.csv`, and a summary. Keep all trials including failures. The tool checks the region and length, but only the person taking the measurements can verify that these are independent physical references.

The proposed target requires **all six absolute errors to be at most 5 cm**. If any exceed it, check corner placement, camera movement, zoom and floor flatness. Record the issue and repeat on a fresh arrangement. Passing establishes scale for that setup only. It does not validate obstacle detection or wheelchair safety.

## Handoff

Share the six readings, the rectangle dimensions and the report with the team. Update the [planner](roadmap.md) with the setup ID, errors, drift check and outcome. Keep raw photos, personal information and large files out of Git. Dataset measurements can supplement this trial when their reference points and camera geometry are documented.
