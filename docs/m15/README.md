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
