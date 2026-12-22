"""Reproducible paired scores with explicit denominators."""
from math import isfinite
from statistics import mean
from xml.sax.saxutils import escape


def rate(num, total):
    return f"{num}/{total} ({100*num/total:.1f}%)" if total else "unavailable"


def scores(rows, method):
    blocks = [r for r in rows if r["reference"] == "blocked"]
    passes = [r for r in rows if r["reference"] == "passable"]
    def count(group, status):
        return rate(sum(r[method] == status for r in group), len(group))
    return [count(blocks, "passable"), count(passes, "blocked"),
            count(rows, "uncertain"), count(rows, "unassessable"),
            rate(sum(r[method] in ("passable", "blocked") for r in rows), len(rows))]


def gaps(rows):
    matched, missing = [], 0
    for r in rows:
        if r["measured_gap_cm"] in ("", None):
            continue
        if r["predicted_gap_cm"] in ("", None):
            missing += 1
            continue
        actual, estimate = float(r["measured_gap_cm"]), float(r["predicted_gap_cm"])
        if not all(isfinite(v) and v >= 0 for v in (actual, estimate)):
            raise ValueError("Invalid gap width")
        matched.append((r["scene_id"], actual, estimate-actual))
    return matched, missing


def plot(folder, matches):
    height = 110+38*len(matches)
    limit = max([5]+[abs(d) for _, _, d in matches])
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="840" height="{height}" '
           f'viewBox="0 0 840 {height}" font-family="sans-serif" fill="#123349">',
           '<rect width="100%" height="100%" fill="#f1f6f8"/>',
           '<text x="24" y="32" font-size="21">Opening width error · estimated minus reference (cm)</text>',
           f'<text x="24" y="65">Scene</text><text x="209" y="65">Reference</text>'
           f'<text x="340" y="65">−{limit:g}</text><text x="536" y="65">0</text>'
           f'<text x="714" y="65">+{limit:g}</text>',
           f'<path d="M540 76 V{height-15}" stroke="#8da4b2"/>']
    for i, (label, actual, delta) in enumerate(matches):
        y = 96+i*38
        x = 540+190*delta/limit
        svg.append(f'<text x="24" y="{y}">{escape(label[:20])}</text>'
                   f'<text x="210" y="{y}">{actual:g} cm</text>'
                   f'<path d="M540 {y-5} H{x}" stroke="#146c64" stroke-width="4"/>'
                   f'<circle cx="{x}" cy="{y-5}" r="6" fill="#146c64"/>'
                   f'<text x="755" y="{y}">{delta:g}</text>')
    (folder/"errors.svg").write_text("".join(svg)+"</svg>", encoding="utf8")


def report(folder, rows, synthetic):
    title = "Development simulations" if synthetic else "Trial manifest"
    lines = [f"# {title} · {len(rows)} scenes", "",
             "| Group | Method | False clear | False block | Uncertain | Unassessable | Definite |",
             "| --- | --- | --- | --- | --- | --- | --- |"]
    for group in ["All"]+sorted({r["group"] for r in rows}):
        selected = rows if group == "All" else [r for r in rows if r["group"] == group]
        for method in ["summed", "connected"]:
            lines.append("| "+" | ".join([group, method]+scores(selected, method))+" |")
    matches, missing = gaps(rows)
    lines += ["", f"Matched openings {len(matches)} · Missed openings {missing}"]
    if matches:
        plot(folder, matches)
        mae = mean(abs(d) for _, _, d in matches)
        lines += ["", f"Mean absolute opening error {mae:.2f} cm.", "", "![Signed errors](errors.svg)"]
    else:
        lines += ["", "Opening error unavailable."]
    lines += ["", "## Disagreements", ""]
    disagreements = [r for r in rows if r["summed"] != r["connected"]]
    for r in disagreements:
        lines.append(f'- {r["scene_id"]} · Reference {r["reference"]}, sum {r["summed"]}, '
                     f'connected {r["connected"]} ({r["reason"]}).')
    if not disagreements:
        lines.append("No differing decisions.")
    if synthetic:
        lines += ["", "## Interpretation", "", "![Edge and centre maps](pair.png)", "",
                  "The centre box splits the opening into two gaps. The close stagger leaves too little "
                  "space for the turn. Adding disconnected widths misses both failures. The hidden patch "
                  "and shadow cover an empty simulated floor. The connected check withholds a route in both, "
                  "reducing coverage. Both methods abstain on all three near-limit scenes.",
                  "", "The six matched openings use ideal, grid-aligned sections 100 cm from entry. "
                  "This checks the section measurement separately from route width. Zero error on these "
                  "fixtures does not establish physical accuracy. The hidden and staggered cases have no "
                  "matched section. These are development cases only."]
    (folder/"comparison.md").write_text(chr(10).join(lines)+chr(10), encoding="utf8")
