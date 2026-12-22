"""Draw a candidate route and accessibility status on the overhead view."""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from numpy import ndarray


def draw_assessment(
    view: ndarray, route: list[tuple[int, int]] | None, status: str
) -> ndarray:
    """Draw a candidate route and accessibility status on the overhead view."""
    # TODO: Overlay the route, bottleneck and uncertain areas on a copy.
    raise NotImplementedError("visualization is a planned stage.")
