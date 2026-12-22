"""Project confirmed ground routes into the camera and the assessed grid."""

from __future__ import annotations

INK = "#132f42"
ROUTE = "#00795f"
MARKER = "#ffbc33"
SECTION = "#8b406f"
COLOURS = [(211, 238, 229), (40, 64, 83), (240, 175, 101)]
PANEL_SIZE = (1120, 600)


def project_xy(points, matrix):
    """Transform ground (x, y) centimetres to subpixel display coordinates."""
    import numpy as np

    coords = np.asarray(points, dtype=float).reshape(-1, 2)
    projected = np.column_stack((coords, np.ones(len(coords)))) @ matrix.T
    if not np.isfinite(projected).all() or (abs(projected[:, 2]) < 1e-10).any():
        raise ValueError("Invalid route projection. Check calibration.")
    return (projected[:, :2] / projected[:, 2:]).tolist()


def draw_assessment(image, decision, matrix, section):
    """Draw only on a copy. A dashed line is a measurement, not a route."""
    from math import dist
    from PIL import ImageDraw

    view = image.copy()
    pen = ImageDraw.Draw(view)
    unit = max(1, round(min(view.size)/220))
    a, b = project_xy(section, matrix)
    count = max(1, int(dist(a, b)/(7*unit)))
    for i in range(count):
        ends = [tuple(s+(t-s)*k/count for s,t in zip(a,b)) for k in (i, i+.58)]
        pen.line(ends, SECTION, unit)
    if decision["status"] != "passable":
        return view
    route = decision["route_xy_cm"]
    tight = decision["bottleneck_xy_cm"]
    if not route or tight not in route:
        raise ValueError("A passable route must include its bottleneck.")
    points = [tuple(p) for p in project_xy(route, matrix)]
    pen.line(points, "white", 6*unit, joint="curve")
    pen.line(points, ROUTE, 4*unit, joint="curve")
    x,y = project_xy([tight], matrix)[0]
    for radius, colour in [(7, "white"), (6, INK), (4, MARKER)]:
        r = radius * unit
        pen.ellipse((x-r, y-r, x+r, y+r), fill=colour)
    return view


def render(frame, grid, setup, row, decision):
    """Return full camera overlay, overhead overlay and a summary for review."""
    import numpy as np
    from PIL import Image, ImageDraw, ImageFont, ImageOps

    cell = decision["cm_per_cell"]
    h, w = grid.shape
    width_cm, length_cm = w*cell, h*cell
    y = (row["row"]+.5)*cell
    section = [(0, y), (width_cm, y)]
    inverse = np.linalg.inv(setup.matrix)
    camera = draw_assessment(Image.fromarray(frame), decision, inverse, section)

    # Scale the grid's physical bounds, not the camera image or its crop.
    factor = 720/max(w,h)
    size = (max(2,round(w*factor)), max(2,round(h*factor)))
    raw = Image.fromarray(np.asarray(COLOURS, np.uint8)[grid])
    base = raw.resize(size, Image.Resampling.NEAREST)
    to_map = np.diag([(size[0]-1)/width_cm, (size[1]-1)/length_cm, 1])
    overhead = draw_assessment(base, decision, to_map, section)
    state = decision["status"]
    accent = {"passable": ROUTE, "blocked": "#ae382e", "uncertain": "#925405"}[state]
    reason = {
        "clearance": "The observed route still fits after allowing for width error.",
        "insufficient_width": "Even the upper width estimate falls short.",
        "hidden_ground": "Passage depends on ground the camera cannot confirm.",
        "measurement": "Width uncertainty reaches the required clearance.",
        "hidden_and_measurement": "Hidden ground and width error together could change the decision.",
    }[decision["cause"]]
    decision.update(reason=reason, section_start_cm=row["start_cm"],
                    section_centre_cm=y, section_gaps_cm=row["widths_cm"],
                    route_camera_px=project_xy(decision["route_xy_cm"], inverse)
                    if state == "passable" else [],
                    bottleneck_camera_px=project_xy([decision["bottleneck_xy_cm"]], inverse)[0]
                    if state == "passable" else None)

    page = Image.new("RGB", PANEL_SIZE, "#f4f7f9")
    draw = ImageDraw.Draw(page)

    def text(x, y, value, size=17, fill=INK):
        draw.text((x,y), value, font=ImageFont.load_default(size=size), fill=fill, anchor="lm")

    text(24, 31, f"{decision['scene']}    /    {cell:g} cm grid", 24)
    text(816, 30, "RESEARCH DEMO   /   UNVALIDATED", 15)
    draw.rounded_rectangle((20,65,790,480), 14, fill=INK)
    for x, limit, title, view in [(39,460,"CAMERA   /   Entry below",camera),
                                   (522,248,"OVERHEAD   /   Entry above",overhead)]:
        text(x,94,title,15,"#bfe4e1")
        thumb = ImageOps.contain(view, (limit, 342), Image.Resampling.LANCZOS)
        page.paste(thumb, (x+(limit-thumb.width)//2, 118+(342-thumb.height)//2))

    text(816,95,state.upper(),30,accent)
    text(24,56, f"Provisional width range including hidden ground    "
         f"{decision['lower_cm']:.1f} to {decision['upper_cm']:.1f} cm"
         f"      /      Width error ±{decision['error_cm']:g} cm", 15)
    metrics = [("Required clearance",decision["required_cm"]),
               ("Widest observed route",decision["widest_confirmed_cm"]),
               ("Minimum row total",decision["min_row_total_cm"])]
    for i,(label,value) in enumerate(metrics):
        top = 145 + i*75
        text(816,top,label,16)
        text(816,top+31,f"{value:.1f} cm",24)
    text(816,375,f"Section at {y:g} cm from entry",16,SECTION)
    gaps = row["widths_cm"]
    spans = " + ".join(f"{g:g}" for g in gaps[:3])
    text(816,405,(spans+" cm" if spans else "No visible gap") +
         ("  + more" if len(gaps)>3 else ""),19)
    text(816,449,f"Largest gap   {row['largest_cm']:g} cm",16)
    text(24,510,reason,19,accent)
    if state == "passable":
        text(24,548,"Green line = route centre     Gold ring = one tightest point     Dashed line = measured section")
    else:
        text(24,548,"No route or bottleneck shown.     Dashed line = measured section")
    text(24,578,"Overhead map     Mint = visible ground     Navy = contact or boundary     Amber = unknown",15)
    return camera, overhead, page
