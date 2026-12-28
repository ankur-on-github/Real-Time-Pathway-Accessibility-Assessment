# M12.1 · Base paper selection

**[1]** A. H. Abdul Hafez, “A Unified Deep Learning-Based Corridor Following with Image-Based Obstacle Avoidance for Autonomous Wheelchair Navigation,” *Mathematics*, vol. 14, no. 10, Art. no. 1698, May 2026, doi: [10.3390/math14101698](https://doi.org/10.3390/math14101698).

**Slide 2** · Published 15 May 2026. Use page 1 of the [open-access publisher PDF](https://mdpi-res.com/d_attachment/mathematics/mathematics-14-01698/article_deploy/mathematics-14-01698.pdf). The original page includes the journal, date, title, author, abstract and DOI. Retain the author and source credit. The page identifies the licence as CC BY.

## Selection decision

The paper studies monocular vision, wheelchair motion, corridors and obstacle avoidance in one system. Its discussion explicitly identifies the absence of a map and explicit path planning. That makes a connected-clearance check a concrete extension for the current project. It also provides a more direct comparison for obstacle encounters than city-scale sidewalk scoring. The [earlier Adamiak candidate](https://www.sciencedirect.com/science/article/pii/S0198971526001559) is assigned to March 2027. Exclude it from this December 2026 shortlist to avoid ambiguous dating.

## What the author did

A CNN maps corridor images to steering commands. A supervisor gives priority to an image-based visual servo controller when an obstacle enters the area of interest. That controller moves the tracked obstacle feature toward an image-space safety margin. The system then returns to corridor following. It uses an onboard camera and an embedded controller.

**Evidence** · Remark 8, pp. 31–32, reports 15 successful avoidance trials out of 15 across three obstacle types and two approach directions. Estimated closest distances were 0.3–0.5 m under a 1.5 m depth assumption. Recovery took 8–15 frames. These are specific experimental results for an active controller.

**Author-reported limits** · See p. 30 and §10.5. The system omits explicit mapping and path planning to reduce computation. Monocular depth ambiguity and the constant-depth assumption constrain interpretation. The paper calls for broader robustness evaluation. It already measures avoidance and estimates proximity, so do not claim it ignores obstacles or has no clearance evidence.

## Proposed extension and test

Before motion begins, can a specified circular footprint traverse the entire visible ground region? A local avoidance manoeuvre does not answer that question for multiple constrictions. Estimate the ground map using a fixed calibrated camera and empty reference. Label contact and unknown cells, compute a distance transform and search for a continuous route. Withhold a pass when visibility or width uncertainty could change the decision.

The setup changes from onboard control to fixed-camera assessment. The project does not drive a wheelchair. The disc omits turning radius, chair length and overhead hazards. Present this as a complementary decision stage. Do not compare 15/15 avoidance trials against segmentation IoU or simulated false-clear rates.

**Next experiment** · Adapt the paper’s local area-of-interest trigger to a declared static decision rule. Document the camera, geometry, threshold and temporal differences. Compare the adapted rule, row sum and connected search on identical inputs with independent labels. Use paired cases where total free width stays similar but the obstacle moves. Score false clears among blocked cases, false blocks among passable cases, decision coverage and processing delay. Include unknown cases and failures. Existing [simulation results](development/comparison.md) compare only two internal methods. No advantage over [1] has yet been demonstrated.
