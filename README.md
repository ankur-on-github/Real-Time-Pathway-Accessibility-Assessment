# Real-Time Pathway Accessibility Assessment Using Monocular Vision-Based Gap Estimation and Obstacle Analysis

**Computer Vision · VIT Chennai · Project Report**

Ankur Yadav and Rishav Kumar

**[Contributing](CONTRIBUTING.md) · [Code of conduct](CODE_OF_CONDUCT.md) · [Open an issue](https://github.com/ankur-on-github/Real-Time-Pathway-Accessibility-Assessment/issues/new/choose)**

## Overview

Can an object of a given width travel from one end of a pathway to the other? We plan to use a single fixed camera to estimate the widest continuous route, locate its narrowest point and show how the route changes as obstacles move.

**Current status** — The starter imports the planned modules and prints an example configuration. Camera capture, vision algorithms, route assessment, live visualisation and experiments are pending.

## Problem and motivation

A parked motorcycle can leave 120 cm of free space in two different arrangements.

| Position | Open gaps | Total free width | Can a 90 cm object clear this section? |
| --- | --- | --- | --- |
| Along the edge | 120 cm | 120 cm | Yes |
| In the centre | 60 cm on each side | 120 cm | No |

Even a sufficiently wide gap at every section may be inaccessible if successive gaps do not connect. A route assessment must account for where the openings are and whether an object can move between them.

## Objectives

- Measure each opening in centimetres and estimate the widest continuous passage.
- Check a requested clearance and identify the bottleneck along a feasible route.
- Compare route decisions with a baseline that sums free widths at each section.

## Proposed methodology and novelty

Four measured ground points will define a scaled overhead view of a level pathway. Comparing each frame with an empty reference will help locate obstacles. A grid will distinguish free, blocked and unseen ground.

For a 90 cm clearance, a route centre must stay at least 45 cm from obstacles and pathway edges. Breadth-first search will test connectivity after applying that margin. Repeating the search at different widths will estimate the widest passage.

The proposed contribution is to assess how obstacle placement changes **connected, usable width** over time. The display will flag uncertainty when visibility is insufficient. See the [methodology](docs/methodology.md) for assumptions and evaluation plans.

## Planned architecture

```mermaid
flowchart TD
    A[Measured ground points] --> B[Ground plane calibration]
    B --> C[Scaled overhead views]
    D[Camera frames and empty reference] --> C
    C --> E[Obstacle and visibility masks]
    E --> F[Occupancy grid]
    F --> G[Individual gaps and total width baseline]
    F --> H[Clearance margins and route search]
    I[Requested width] --> H
    H --> J[Route and bottleneck estimate]
    G --> K[Display and comparison]
    J --> K
```

## Technology and repository structure

Python provides the application and search logic. OpenCV and NumPy are planned for image processing and grid operations. Matplotlib can be added later for report figures if needed.

```text
main.py              Starter entry point
config/settings.py   Example clearance in centimetres
src/                 Calibration, perspective transform, obstacle detection,
                     occupancy grid, gap estimation, path assessment, visualisation
data/images/         Local still images
data/videos/         Local recordings
docs/                Methodology and development roadmap
notebooks/           Exploratory work
results/             Local generated outputs
tests/               Future automated tests
requirements.txt     Planned numerical and vision dependencies
CONTRIBUTING.md      Contribution and review standards
```

## Setup and starter run

Use Python 3.10 or newer. From PowerShell on Windows, run the following commands.

```powershell
git clone https://github.com/ankur-on-github/Real-Time-Pathway-Accessibility-Assessment.git
cd Real-Time-Pathway-Accessibility-Assessment
python -m venv .venv
.\.venv\Scripts\python.exe main.py
```

On macOS or Linux, use `python3 -m venv .venv` and `.venv/bin/python main.py` after cloning. The starter uses only the standard library. For later vision work, install the dependencies inside the environment with `.\.venv\Scripts\python.exe -m pip install -r requirements.txt` on Windows or `.venv/bin/python -m pip install -r requirements.txt` on macOS or Linux.

### Expected starter output

```text
Pathway accessibility starter
Planned stages: src.calibration -> src.perspective_transform -> src.obstacle_detection -> src.occupancy_grid -> src.gap_estimation -> src.path_assessment -> src.visualization
Example clearance: 90 cm
Starter check passed. No video was processed.
```

## Potential applications

Possible studies include campus walkways, warehouse aisles and vehicle access lanes. The proposed width model assumes a level surface and a circular footprint. Turning limits and overhead clearance would require additional modelling.

## Development roadmap

1. Agree on grid coordinates and collect reference measurements.
2. Develop the overhead view and synthetic route tests in parallel.
3. Integrate obstacle maps, route search and live overlays.
4. Compare both methods against measured layouts and prepare the report.

See the [milestones](docs/roadmap.md) for acceptance criteria.

## Team and contributions

Anyone can pick up a ready task. Check open issues and pull requests first, then share the task ID, scope and working branch. Credit collaborators for code, measurements, testing, analysis, documentation and review. See the [contribution guide](CONTRIBUTING.md) for the workflow and the [code of conduct](CODE_OF_CONDUCT.md) for community expectations.
