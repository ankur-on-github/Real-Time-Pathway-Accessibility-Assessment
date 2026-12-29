# Does one continuous wheelchair-width route fit?

**Computer Vision · VIT Chennai · Development report**
Ankur Yadav and Rishav Kumar

## Finding

A 60 cm box at the centre of a 180 cm path leaves two 60 cm openings. Neither can carry the example 90 cm footprint. Summing disconnected openings can therefore give a false clear result. This project tests whether checking a continuous route avoids that mistake.

On ten development layouts, connected clearance avoided two false clears seen with summed width. It also returned two additional uncertain results. These deliberately constructed cases expose a difference in behaviour. They cannot establish accuracy on campus paths.

![Two maps showing the same box at the edge and in the centre](development/pair.png)

*Figure 1. Top is the entrance. The dark strip estimates contact and amber denotes unseen ground. With 5 cm cells, the centre scene has 110 cm minimum observed row total and a 55 cm widest observed route. These values differ from the ideal cross-section because the analysis considers the entire sampled path.*

## From the photo baseline to a fixed camera

The earlier photo experiment adapted depth inference from [WalkSafe](https://github.com/shahalam22/WalkSafe/tree/5c33a15e34af270545024089b1b73beee2c22cb1) using [Apple Depth Pro](https://huggingface.co/apple/DepthPro-hf/tree/de816c8ce7168afcb231f96d501d72b869d0beda). The original gap detector is retained for comparison. The project also pairs changes along several image strips to estimate visible openings. Neither an isolated opening nor an uncalibrated depth result establishes an entrance-to-exit path.

The fixed-camera contribution combines a measured ground rectangle, change detection, visibility-aware occupancy, clearance search, uncertainty checks and synchronised overlays. The calibrated route workflow uses CPU geometry. It does not require depth-model weights.

## Processing steps

1. Mark far left, far right, near right and near left corners of a level rectangle. Fit a homography from pixels to ground centimetres. The near left corner is the origin. The overhead map reverses the vertical camera direction.
2. Compare the current RGB frame with an empty reference from the same camera. Compensate for modest brightness shifts. Estimate contact at the near edge of each coloured change. Preserve ambiguous and hidden cells as unknown. Keep boundaries blocked.
3. On the same grid, compute the minimum across rows of the total visible free width. Separately compute a Euclidean distance transform on a half-cell lattice. Twice the nearest obstacle or side-boundary distance gives the diameter that fits at a centre. Binary search over diameters and four-neighbour breadth-first search find the widest connected passage. A disc approximates the wheelchair footprint.
4. Compare the requested width, 70 cm plus two 10 cm margins, against a range. Use observed free cells for the lower estimate and include unknown cells for the upper estimate. Apply the provisional 5 cm allowance once to each end. A range touching 90 cm yields uncertainty. Only a confirmed pass gets a route marker.
5. Project the route and a point of minimum clearance onto the camera image. For live input, replace pending frames with newer ones and suppress outdated results. Check background alignment against the empty reference. A camera movement alert requires rechecking or recalibration.

## Study design and results

The [protocol](trial-protocol.md) distinguishes development fixtures from the planned 18 field scenes. Eight simulated image pairs and two hand-built staggered grids use the same 5 cm resolution. Labels follow the constructed geometry. The hidden patch and shadow have physically empty simulated floors. The three near-limit scenes test nominal gaps of 85, 90 and 95 cm.

| Outcome | Summed width | Connected path |
| --- | ---: | ---: |
| False clear among three blocked layouts | 2/3 | 0/3 |
| False block among seven passable layouts | 0/7 | 0/7 |
| Uncertain among all layouts | 3/10 | 5/10 |
| Definite decisions | 7/10 | 5/10 |

The connected method blocked the split opening and the tight stagger. Both methods withheld decisions on all three marginal cases. On the two hidden layouts, the connected method could not establish passage from visible ground. Its lower false-clear count came with reduced coverage. See the [group tables](development/comparison.md) and [raw observations](development/observations.csv).

![Errors in six ideal sections](development/errors.svg)

*Figure 2. Estimated minus nominal opening width in centimetres for six matched, grid-aligned sections 100 cm from entry. Each error is zero by construction of these ideal test cases. This measures a selected section only. Physical width error remains unknown.*

## Motion and throughput

The [recorded replay](m8-1-transitions.csv) contains a moving box, one injected frame drop and a covered lens. Its 40 frames produced nine logged states including the initial display. The route disappeared during interruptions and returned after clear input. A separate test decoded the saved MP4 to check the route pixels.

The [60-second benchmark](benchmark.md) on an Intel Core i7-12650H met the provisional throughput and delay targets on a paced synthetic stream. It displayed 6.12 assessments per second with a 278 ms 95th percentile. Both 640 × 480 BisonCam diagnostics lost alignment. The first averaged 1.03 assessments per second and the second produced no fresh display after warm-up. These attempts do not demonstrate continuous real-world operation.

In the [M18 authenticated simulation](m18/README.md), the viewer showed 648 assessments in 60 seconds. The 95th percentile delay was 201 ms. The [Android test](android.md#android-wi-fi-test) verified 526 signed replies in four sessions with simulated input. Replies can repeat an assessment. These checks establish delivery and integrity only.

## Outdoor generalisation

The [M17 comparison](m17/README.md) used 813 real outdoor frames split by source video. Relative to the M16 width rule, the selected classifier increased test balanced accuracy from 42.1% to 64.6% and reduced false clears from 18 to 2 among 114 constrained frames. All 20 missed clear frames were in one video. A separate training-only analysis withholding whole scene families yielded 49.0% pooled balanced accuracy. The classifier stays offline.

## Limitations and next experiment

The model omits turning radius, chair length, slopes, kerbs and elevated obstructions. Low contrast can hide hazards. Shadows can remove valid space. Feature tracking depends on stationary, distributed landmarks. A frozen image with advancing timestamps may escape detection. This prototype is unsuitable for directing travel.

Complete the [independent scale checks](field-check.md), compare detected obstacle edges against marked contacts, and repeat the live test with a fixed mount. Freeze the error allowance using separate development data before collecting the 18 held-out layouts. Only then estimate field error and compare coverage. The present result supports testing connectivity further.

## Data provenance and reproduction

[Mobile Path Passability](https://huggingface.co/datasets/VasilchikovAV/Mobile_path_passability_dataset) supplied earlier exploratory samples. [Seoul Sidewalk Accessibility](https://zenodo.org/records/22908353) was reviewed for measured widths. The ten development layouts use locally generated fixtures. Mobile supplied the additional outdoor visual labels. The [planner](roadmap.md#data-available-when-needed) records other resources considered.

Use the [setup instructions](../README.md#setup-and-first-run). Run `python main.py compare` for the tables and plots, `python main.py demo` for the replay, and `python main.py walkthrough` for the offline presentation. Timing varies by machine.
