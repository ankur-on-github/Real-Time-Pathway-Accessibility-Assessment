# M12.3 · Can a wheelchair fit through the whole visible passage?

**BCSE306L Review-1 · Computer Vision** | [Planner](roadmap.md) · [Base study](base-paper.md) · [IEEE references and literature tables](literature-review.md)

## Introduction, problem and objectives · Template section 3

A camera can show a wide area of empty floor even when a wheelchair cannot cross it. Consider a 150 cm corridor with a 60 cm obstacle. Against one wall it leaves a 90 cm opening. Centred, it leaves two 45 cm gaps. The same 90 cm total leads to opposite decisions for an 80 cm circular footprint. These dimensions illustrate the problem and are not accessibility standards.

**Problem.** Before movement, determine whether a specified footprint can travel from the visible entrance to the exit through a short, level, stationary scene. Flag cases where the image cannot support a definite answer.

**Objectives**

1. Recover a scaled overhead map and distinguish visible free ground, obstacles and hidden ground.
2. Find a connected route, locate its narrowest point and account for uncertainty in estimated width.
3. Measure the trade-off between incorrect clearances, missed opportunities to pass, withheld decisions and processing time on identical scenes.

## Research gap · Template section 5, first slide

**What the base paper solves.** Abdul Hafez [1, §10.5 and Remark 8] uses a CNN for corridor steering and an image-based controller for local avoidance. The author deliberately omits explicit mapping and planning. The reported 15 successful manoeuvres in 15 trials concern active steering. They do not establish whether a specified footprint can cross several successive openings before motion starts.

**What remains open in this comparison.** Cui et al. [3] already plan routes using multiple sensors. Morra et al. [5] already estimate sidewalk width from phone imagery. Neither result quantifies how often a fixed monocular system mistakes disconnected free space for a usable passage when some ground is hidden. The contribution here is a controlled comparison of that decision under limited visibility. We make no priority claim for path planning, width estimation or obstacle recognition.

**Research question.** On the same independently labelled scenes, does checking connected clearance reduce false passable decisions relative to a local obstacle test and a summed-width test? What happens to false blocks, decision coverage and processing time?

**Hypothesis.** Connectivity should reject split or staggered gaps that defeat the summed-width test. A local test may miss a distant constriction or reject a usable detour. Withholding more decisions could also lower apparent error. Report both outcomes even if the hypothesis fails.

## Proposed methodology · Template section 5, second slide

| Evidence or limitation | Proposed response | Observable output |
|---|---|---|
| Local avoidance in [1] addresses the immediate obstacle | Search from the entrance to the exit across the full visible ground map | Route and bottleneck, or reason for failure |
| A depth assumption in [1] limits metric interpretation | Map four measured ground points to a level plane with a fixed camera and empty reference | Scaled ground grid with explicit calibration assumptions |
| Width alone [5] cannot describe how openings connect | Model a circular footprint with a configurable margin on each side | Widest connected diameter in cm |
| Visual hazards may be missed [8] | Preserve unknown ground and compare conservative and optimistic searches | Passable, blocked or uncertain, with a reason |

The fourth step addresses flagged ambiguity only. An obstacle wrongly classified as free can still cause an error.

## System design · Template section 6

```mermaid
flowchart TD
  A[Fixed RGB frame and empty reference] --> B[Align and estimate ground contact]
  C[Four measured point pairs] --> D[Ground-plane homography]
  B --> E[Scaled free, blocked and unknown grid]
  D --> E
  F[Optional segmentation] -. supporting evidence .-> E
  E --> G[Distance transform and connected search]
  H[Chair width, side margin and width error] --> G
  G --> I[Observed and possible route widths]
  I --> J[Decision, reason and bottleneck overlays]
  E --> K[Local and summed-width comparators]
  K --> L[Paired evaluation against independent labels]
  J --> L
```

### Decision rule for the presenter

Use the [implemented search](../src/path_assessment.py). Required diameter **D = chair width + 2 × side margin**. Compute clearance from obstacles and side boundaries with a Euclidean distance transform. A four-neighbour breadth-first search connects eligible centres between open gates. Binary search finds the widest feasible diameter at the grid resolution.

Run once with hidden ground excluded (observed diameter **O**) and again allowing it (possible diameter **P**). For total width error allowance **e**, use **L = max(0, O − e)** and **U = P + e** if a possible route exists, otherwise **U = 0**.

- **Passable** when L exceeds D, or L equals D with zero error allowance.
- **Blocked** when U is below D.
- **Uncertain** otherwise, including equality at the lower bound with positive error.

For example, O = 81 cm, P = 90 cm, e = 2 cm and D = 80 cm gives 79–92 cm. The system should withhold a decision. These are illustrative bounds under an assumed error allowance, not a statistical confidence interval. Record invalid inputs separately as unassessable.

## Implementation and comparative evaluation · Template section 7

**Existing team work.** Calibration, overhead mapping, occupancy estimation, connected search, width uncertainty and overlays are available. The [pilot](development/comparison.md) recorded 2/3 false clears for summed width versus 0/3 for connected search. Definite decisions fell from 7/10 to 5/10. Three blocked scenes are too few to establish superiority. The pilot excludes the local comparator.

**Course work to implement in M12.4–M12.6.** Freeze the local region, thresholds, input exclusions and reference labels before running new trials. Adapt only the area-of-interest concept from [1] to a static obstacle check. It cannot reproduce the moving controller. Compare it with the smallest row total of free widths and the connected search. Use identical scene inputs, footprint and margin. Hold perception fixed for the primary comparison. Repeat separately with optional segmentation to isolate its effect.

Use new paired scenes with wall versus central obstacles, aligned versus staggered openings, near-limit widths and partial occlusion. Establish physical fit from the complete simulated layout independently of the tested search. Keep hidden geometry out of the methods’ inputs. A second label records visibility. Preserve failed and uncertain cases.

| KPI | Calculation and interpretation |
|---|---|
| Primary · false-clear rate | Blocked scenes called passable / all truly blocked scenes |
| False-block rate | Passable scenes called blocked / all truly passable scenes |
| Coverage | Definite decisions / all labelled scenes. Break down by true class. |
| Withheld decisions | Report uncertain and unassessable counts separately over all labelled scenes. |
| Processing time | Report median and 95th percentile milliseconds per frame on the same hardware and resolution. |

Show counts with rates and mark empty denominators unavailable. Compare each baseline separately. A reduction in false clears with lower coverage is a trade-off. Also compare errors on scenes both methods decided. Keep segmentation IoU separate from route outcomes.

**Scope.** The camera is fixed, unlike the onboard camera in [1]. The disc omits chair length, turning constraints, slopes and overhead hazards. Results describe modelled clearance only. Independent real-world width MAE and RMSE await M5.2. No real-world safety or autonomous driving claim follows.

### Background check for M12.3

A further [2026 Sensors study](https://doi.org/10.3390/s26072172) uses a virtual robot on segmented 3D point clouds to measure pedestrian accessibility. This reinforces the limited scope of our claim. This screening note sits outside the nine-paper slide review. The presentation text above uses the numbered references from M12.2.
