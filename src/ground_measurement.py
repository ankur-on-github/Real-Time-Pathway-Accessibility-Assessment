"""Manual measurements on a level rectangular patch in a fixed camera image."""

from math import dist, isfinite

Point = tuple[float, float]


def ground_point(corners: list[Point], size_cm: Point, point: Point) -> Point:
    """Map a pixel to a measured rectangle, starting at the far left, clockwise."""
    if len(corners) != 4 or not all(isfinite(v) and v > 0 for v in size_cm):
        raise ValueError("Enter positive dimensions and mark four corners.")
    if not all(isfinite(v) for p in [*corners, point] for v in p):
        raise ValueError("Use finite coordinates.")

    def cross(a: Point, b: Point, c: Point) -> float:
        return (b[0]-a[0])*(c[1]-a[1]) - (b[1]-a[1])*(c[0]-a[0])

    # Image y increases downwards. Reject crossed or almost flat quadrilaterals.
    edges = list(zip(corners, corners[1:] + corners[:1]))
    scale = max(dist(a, b) for a, b in edges)
    if any(cross(a, b, corners[(i+2) % 4]) <= 1e-5 * scale**2
           for i, (a, b) in enumerate(edges)):
        raise ValueError("Mark a clear rectangle clockwise from the far left.")
    if any(cross(a, b, point) < -1e-9 * scale**2 for a, b in edges):
        raise ValueError("Both endpoints must lie inside the reference rectangle.")

    # Opposite edge line equations vanish at u=0 and u=1 respectively.
    # Normalise their ratio on the diagonal intersection (u=v=1/2).
    a, b, c, d = corners
    t = cross(b, d, a) / (cross(b, d, a) - cross(b, d, c))
    centre = (a[0] + t*(c[0]-a[0]), a[1] + t*(c[1]-a[1]))

    def fraction(first: tuple[Point, Point], last: tuple[Point, Point]) -> float:
        low = cross(*first, point) / cross(*first, centre)
        high = cross(*last, point) / cross(*last, centre)
        return low / (low + high)

    return (size_cm[0] * fraction((d, a), (b, c)),
            size_cm[1] * fraction((a, b), (c, d)))
