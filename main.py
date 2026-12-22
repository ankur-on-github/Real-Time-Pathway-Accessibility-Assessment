"""Check that the starter package loads without opening a camera."""

from config.settings import EXAMPLE_CLEARANCE_CM
from src import (
    calibration,
    gap_estimation,
    obstacle_detection,
    occupancy_grid,
    path_assessment,
    perspective_transform,
    visualization,
)


def main() -> None:
    """Report planned stages and the example clearance."""
    stages = (
        calibration, perspective_transform, obstacle_detection, occupancy_grid,
        gap_estimation, path_assessment, visualization,
    )
    print("Pathway accessibility starter")
    print("Planned stages:", " -> ".join(stage.__name__ for stage in stages))
    print(f"Example clearance: {EXAMPLE_CLEARANCE_CM:g} cm")
    print("Starter check passed. No video was processed.")


if __name__ == "__main__":
    main()
