# M15 · Camera geometry and scale

[Planner](../roadmap.md) · [Prior results](../m14/report.md)

## Evaluation rules fixed before scoring

- Audit camera information on Mobile and Seoul. Count metadata availability without publishing identifiers or locations. Keep M5.2 pending and leave live behaviour unchanged.
- Test known height and orientation analytically. For Seoul, use the existing learned ground orientation with a fixed 1.50 m assumed height and sensitivity checks at 1.20 and 1.80 m. These are assumptions, not recorded heights. Keep the same evaluation archives as M14. No threshold tuning.
- Implement a user-specified known segment for scale recovery. Verify on known geometry. For a separate real-image proxy use one reference segment derived from measured stereo disparity per scene. Keep its endpoints out of scoring. This is an assisted comparison.
- Use the ten public training scenes from [Middlebury 2014](https://vision.middlebury.edu/stereo/data/scenes2014/) with perfect rectification. Score available verified scenes and disclose failures. The older dataset serves as a geometry test, not a new paper in the course review.
- On a fixed grid of nonoverlapping horizontal point pairs, compare 3D distances using Depth Pro alone, reference intrinsics, a scale anchor, both and stereo matching. Use identical valid pairs for the primary comparison. Reference disparity is for scoring and the declared assisted anchor only. These are point distances, not labelled wheelchair routes.
- Reassess width availability, error and interval decisions on Seoul, calibrating radii on every third member of archive 1 as in M14. Keep archived data and predictions local. Treat all reused datasets as exploratory.

## M15.1 · Camera information

Run `python camera_audit.py`. The [metadata counts](metadata.json) cover 994 Mobile and 514 Seoul JPEG files. No nonempty orientation, focal length, 35 mm equivalent, camera model or focal-plane X resolution tags were found in the inspected EXIF directories. Neither dataset manifest supplies a measured camera height or camera-to-ground pose. Seoul's sidewalk slope is a property of the ground, not a camera angle. The M13 focal values are predictions.

No private EXIF values were exported. These results concern the distributed files only.

## M15.2 · Height and orientation

[Camera maths](../../src/metric_camera.py) projects a pixel ray onto the ground using the perpendicular camera height and a unit normal. Reject rays at or above the horizon. Analytic tests recover known 3D points with varying pitch and roll. They also confirm a 20% height change scales the same endpoints by 20%.

Run `python height_study.py` with the verified M13 and M14 caches. The fitted plane has equation β·X = 1, so its implied height is 1/‖β‖. Replace that height only, preserving the estimated orientation, rays and selected openings. On 267 available photographs from 344 evaluation rows, [mean absolute errors](height.json) were 94.19 cm for the previous plane and 92.21, 134.79 and 195.24 cm for 1.2, 1.5 and 1.8 m respectively. The primary 1.5 m assumption performed worse. The lowest error does not establish the true capture height.

## M15.3 · Scale from a known segment

Run `python reference_length.py datasets/middlebury2014/Piano/im0.png --reference 1200 700 1400 700 --metres 0.21215055 --target 1400 1300 1600 1300` after the stereo download. Coordinates are x then y in the upright full-size image. Choose two distinct visible endpoints of a measured rigid object and two separate target points. This tool requires manual coordinates. It does not assume a universal object size.

Back-project each endpoint with its own axial depth. Multiply the predicted target distance by the ratio of known to predicted reference length. This corrects a uniform scale factor only. The Piano example uses stereo data in place of a measured object. Its target was 0.852 m according to disparity, 0.846 m with Depth Pro and 0.742 m after adjustment. A single reference can make errors worse. This diagnostic example is separate from the fixed-grid benchmark. Analytic tests check different ranges, missing depths and overlapping endpoints.

## M15.4 · Real stereo data

Run `python stereo_data.py`. All ten public training scenes with perfect rectification from [Middlebury College, 2014](https://vision.middlebury.edu/stereo/data/scenes2014/) were downloaded into datasets/middlebury2014. Each supplies two images, intrinsics and baseline, and a reference disparity map. The 40 files total 345,064,759 bytes. [Local fingerprints and dimensions](stereo.json) document the retrieved version. Checks include decoding both views, comparing dimensions and verifying finite reference data. Hashes are local reproducibility records.

Read PFM bottom-up. Use the sign of the scale for byte order and ignore magnitude per [Middlebury’s convention](https://vision.middlebury.edu/stereo/submit3/upload-format.html). Tests cover both byte orders and a truncated file. Convert baseline from millimetres to metres and compute axial depth as baseline × focal length / (disparity + offset). Exclude invalid depths. The scenes test geometry and provide no wheelchair labels.

## M15.5 · Matched 3D measurements

Run `python distance_study.py` with the project depth dependencies. [Results by scene and pooled](distances.json). The RTX 4060 Laptop GPU runs the WalkSafe adaptation of Apple Depth Pro. The stereo comparator uses OpenCV semi-global block matching on quarter-resolution rectified pairs with 192 disparities and a five-pixel block. Convert predicted disparities to full-resolution units before triangulation. A wide search leaves some border pixels unsupported.

Each scene uses nine horizontal rows of six disjoint segments. Reserve the top row and use its first valid segment as a simulated known object. Score the other 48. Estimate distances between back-projected endpoints, which may lie at different depths. Reference intrinsics replace the predicted focal length and centred principal point, with axial depth adjusted by the focal-length ratio. The two assisted methods multiply all lengths by the reference ratio. Reference disparity never enters stereo matching or Depth Pro.

Of 480 candidate targets, 446 had reference data and 251 had predictions from all methods. Report pooled absolute errors on these 251 only. Selection can favour textured regions and excludes unavailable stereo results. The 10 scenes are not independent samples of sidewalk conditions. Local per-pair records stay in results/m15/distances.csv.

## M15.6 · Coverage and deployment

[Final comparison](report.md) · [Width decisions](decisions.json)

Use the [M14 split](../m14/README.md) and a 90% empirical absolute-error radius per height, fitted on the available rows of every third archive 1 member. Count a definite width decision only if the whole interval lies strictly above or below the required width. Missing estimates remain in the denominator. No evaluation width fell below either threshold.

Stereo reduced matched mean error but returned results on only 56.3% of reference pairs. It missed the 3 cm mean-error goal. The apparent increase in threshold decisions with assumed camera height does not establish improved reliability. Keep live settings unchanged. No M5.2 field work was attempted.

### Reproduce

- `python main.py scale-study --published` generates the comparison from Git aggregates without a GPU or models.
- `python main.py scale-study` runs the full offline evaluation with the project depth environment, requests, local Mobile and Seoul files, the M13 depth cache and M14 features and masks. Missing Middlebury files download on the first run. Outputs go to results/m15.
- `python main.py reference --help` describes the measured-object tool.
- `python -m unittest discover` runs the regression suite.
