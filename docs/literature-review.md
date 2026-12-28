# M12.2 · Computer Vision for wheelchair passage assessment

[Project planner](roadmap.md) · [Study of the base paper](base-paper.md)

**Review-1 scope, 28 December 2026.** The base study [1] uses a camera to guide a wheelchair around obstacles. The nine additional papers below examine what a camera can detect, how routes can be evaluated and why users may need different clearance settings. All ten appeared in 2023–2026, within five years of review. Count each published work once, including when a preprint exists.

For the three literature slides, use the short titles below and retain the citation numbers. The final column separates reported findings from our interpretation of what remains to test. The references give the full titles.

## 1 · Wheelchair navigation and route assessment

| No. | Authors & year | Title / source | Method / approach | Findings & research gap |
|---|---|---|---|---|
| 1 [2] | Sevastopoulos et al. (2023) | Safe visual wheelchair navigation · Technologies | Compared neural networks on indoor wheelchair images with multiple landmark labels. | A vision transformer performed best for recognition. An open-path label alone gives no clearance in centimetres. |
| 2 [3] | Cui et al. (2025) | Outdoor wheelchair navigation · Actuators | Combined 3D lidar, positioning and motion sensors in a layered cost map. | The wheelchair planned outdoor routes. How much of that assessment is possible with a single calibrated camera? |
| 3 [4] | Martínez-Chao et al. (2023) | Building accessibility · Sensors | Combined optical surveys and inertial measurements to map indoor barriers. | Identified suitable routes in a surveyed building. A live view must also account for changes since the survey. |

## 2 · What can imagery tell us about the path?

| No. | Authors & year | Title / source | Method / approach | Findings & research gap |
|---|---|---|---|---|
| 4 [5] | Morra et al. (2024) | Smartphone sidewalk mapping · Phil. Trans. R. Soc. A | Processed crowdsourced phone video to map pavement, obstacles and width. | Width estimation already exists. Test whether successive openings connect along a usable route. |
| 5 [6] | Liu et al. (2024) | Sidewalk accessibility benchmarks · ASSETS | Classified 33 accessibility conditions in cropped street images. | Some labels were reliable, but extra noisy data could hurt performance. Test how missed obstacles affect route decisions. |
| 6 [7] | Xia et al. (2024) | Infrastructure inventory · J. Imaging | Tested zero-shot segmentation on lidar-derived views and satellite imagery. | Segmentation supported infrastructure inventory. A sidewalk mask can still contain a narrow bottleneck. |

## 3 · Uncertainty and user requirements

| No. | Authors & year | Title / source | Method / approach | Findings & research gap |
|---|---|---|---|---|
| 7 [8] | Sheng et al. (2026 issue, online 2025) | Curb segmentation · Assistive Technology | Evaluated foundation models on curb images for visual assistance. | Curb detection and speed posed problems. Test missed hazards and processing delays separately in our setting. |
| 8 [9] | Li et al. (2025) | Accessibility for whom? · CHI | Asked 190 people from five mobility groups to assess 52 barrier images. | Confidence differed across groups. Vary wheelchair width and margin, and distinguish physical fit from personal comfort. |
| 9 [10] | Naghdizadegan Jahromi et al. (2025) | Sidewalk accessibility for wheelchair users · Heliyon | Used fuzzy weighting to account for distance and wheelchair user capabilities. | Segment length affected accessibility scores. A local clearance decision cannot establish comfort over a whole trip. |

## Gaps to investigate in M12.3

The controller in [1] reacts to obstacles without explicitly planning a route. Work [3] already covers planning with multiple sensors, and [5] already estimates width from phone imagery. Our narrower question concerns the connection between successive gaps. Two openings may each be wide enough but offset so far that a wheelchair cannot travel between them within the available space.

**Candidate question.** Given the same camera view and wheelchair dimensions, does checking a continuous route reduce false clearances compared with a local obstacle check and a summed-width rule? How often does the method withhold a decision, and how long does it take?

- Use the same labelled scenes for all methods. Compare false clears among blocked scenes, false blocks among passable scenes, the proportion receiving a definite decision and 95th-percentile processing time. Report counts and separate uncertain outcomes so abstaining cannot masquerade as improvement.
- Treat the local check as an adaptation. Steering trials in [1], recogniser scores in [2] and segmentation results in [8] measure different tasks. None supplies a directly comparable route accuracy.
- Separate the effects of segmentation and geometry. Use simulation labels first. Keep measured width errors and real-world clearance claims pending M5.2. The review identifies a hypothesis, without establishing novelty or superiority.

## IEEE references

[1] A. H. Abdul Hafez, “A Unified Deep Learning-Based Corridor Following with Image-Based Obstacle Avoidance for Autonomous Wheelchair Navigation,” *Mathematics*, vol. 14, no. 10, Art. no. 1698, May 2026, doi: [10.3390/math14101698](https://doi.org/10.3390/math14101698).

[2] C. Sevastopoulos, M. Z. Zadeh, M. Theofanidis, S. Acharya, N. Patel, and F. Makedon, “Towards Safe Visual Navigation of a Wheelchair Using Landmark Detection,” *Technologies*, vol. 11, no. 3, Art. no. 64, 2023, doi: [10.3390/technologies11030064](https://doi.org/10.3390/technologies11030064).

[3] J. Cui, S. Yu, Y. Shang, Y. Dai, and W. Zhang, “Research on Outdoor Navigation of Intelligent Wheelchair Based on a Novel Layered Cost Map,” *Actuators*, vol. 14, no. 2, Art. no. 46, 2025, doi: [10.3390/act14020046](https://doi.org/10.3390/act14020046).

[4] T. E. Martínez-Chao, A. Menéndez-Díaz, S. García-Cortés, and P. D’Agostino, “Analysis of Building Accessibility Using Inertial and Optical Sensors,” *Sensors*, vol. 23, no. 12, Art. no. 5491, 2023, doi: [10.3390/s23125491](https://doi.org/10.3390/s23125491).

[5] D. Morra et al., “Mapping sidewalk accessibility with smartphone imagery and Visual AI: a participatory approach,” *Phil. Trans. R. Soc. A*, vol. 382, no. 2285, Art. no. 20240106, 2024, doi: [10.1098/rsta.2024.0106](https://doi.org/10.1098/rsta.2024.0106).

[6] X. Liu et al., “Towards Fine-Grained Sidewalk Accessibility Assessment with Deep Learning: Initial Benchmarks and an Open Dataset,” in *Proc. 26th Int. ACM SIGACCESS Conf. Computers and Accessibility (ASSETS)*, 2024, pp. 1–12, doi: [10.1145/3663548.3688531](https://doi.org/10.1145/3663548.3688531).

[7] J. Xia, G. Gong, J. Liu, Z. Zhu, and H. Tang, “Pedestrian-Accessible Infrastructure Inventory: Enabling and Assessing Zero-Shot Segmentation on Multi-Mode Geospatial Data for All Pedestrian Types,” *J. Imaging*, vol. 10, no. 3, Art. no. 52, 2024, doi: [10.3390/jimaging10030052](https://doi.org/10.3390/jimaging10030052).

[8] D. Sheng, G. Hamilton-Fletcher, M. Beheshti, C. Feng, and J.-R. Rizzo, “Can foundation models reliably identify spatial hazards? A case study on curb segmentation,” *Assistive Technology*, vol. 38, no. 4, pp. 309–317, 2026, doi: [10.1080/10400435.2025.2490632](https://doi.org/10.1080/10400435.2025.2490632).

[9] C. Li, R. Y. Pang, D. Labbé, Y. Eisenberg, M. Hosseini, and J. E. Froehlich, “Accessibility for Whom? Perceptions of Mobility Barriers Across Disability Groups and Implications for Designing Personalized Maps,” in *Proc. CHI Conf. Human Factors in Computing Systems*, 2025, pp. 1–19, doi: [10.1145/3706598.3713421](https://doi.org/10.1145/3706598.3713421).

[10] M. Naghdizadegan Jahromi, N. Neysani Samany, M. Argany, and M. A. Mostafavi, “Enhancing sidewalk accessibility assessment for wheelchair users: An adaptive weighting fuzzy-based approach,” *Heliyon*, vol. 11, no. 1, Art. no. e41101, 2025, doi: [10.1016/j.heliyon.2024.e41101](https://doi.org/10.1016/j.heliyon.2024.e41101).
