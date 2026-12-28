# Real-image audit · frozen M11 model

[Data sources and preparation](../datasets.md) · [Raw counts](image-metrics.json)

Run `python image_audit.py` with the M11 checkpoint and local archives. The RTX 4060 Laptop GPU processed 143 official Mobile test photographs and all 514 Seoul photographs. No retraining. These reuse existing datasets, including previously evaluated frames. Overlays and row-level Seoul results remain in results/image-audit locally. Teal denotes predicted floor outside boxes and orange indicates obstacle regions.

On Mobile, compare thresholded scores at 160 × 288 against aligned polygon and bounding-box targets. Pooled pixel IoU was 93.44% for floor and 87.69% for obstacle boxes. Boxes include background. The evaluation measures mask overlap only. Full-resolution previews use interpolated scores.

For Seoul, take the longest contiguous predicted floor run excluding boxes in each row from 60% to 80% of image height. Divide by frame width and take the median. Compare the resulting fraction with field width using Spearman correlation with average ranks for ties. Include 102 zero-span images. The correlation of 0.130 indicates a weak relationship. Viewpoint, cropping and scene differences can affect this proxy. It cannot provide centimetres.

The measured widths span 0.92–10.15 m, so there are no below-threshold width examples for 80 or 90 cm. Neither dataset provides full calibrated entrance-to-exit labels for this comparison. No real-world route false-clear rate can be inferred.
