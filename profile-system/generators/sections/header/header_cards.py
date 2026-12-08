"""Complete themed SVG cards and monitoring dashboards."""

import json
from textwrap import wrap

from generators.core.svg.builder import node, serialize
from header_art import draw_chart, icon, svg

SANS = "system-ui, Helvetica, Arial, sans-serif"
MONO = "ui-monospace, Consolas, monospace"


def frame(root, x, y, width, height, palette, radius, inner=False):
    node(root, "rect", x=x + 0.5, y=y + 0.5, width=width - 1, height=height - 1,
         rx=radius, fill=palette["inner" if inner else "surface"], stroke=palette["border"])


def text(root, label, x, y, size, fill, weight=500, family=SANS, **attrs):
    node(root, "text", label, x=x, y=y, font_size=size, fill=fill,
         font_weight=weight, font_family=family, **attrs)


def metadata(root, data):
    node(root, "metadata", json.dumps(data, ensure_ascii=False, sort_keys=True, separators=(",", ":")))


def metric_description(metric):
    return f'{metric["label"]}: {metric["displayValue"]}. {metric["scope"]}.'


def display_value(value):
    if value is None:
        return "No data"
    return f"{value:,}" if type(value) is int else str(value)


def metric_card(group, spec, record, palette, dimensions, logos):
    key, label, _, accent = spec
    width, height = dimensions
    paint = palette[accent]
    root = svg(width, height, label, metric_description(record))
    metadata(root, record)
    frame(root, 0, 0, width, height, palette, 8)
    node(root, "path", d=f"M9 {height-2}H{width-9}", fill="none", stroke=paint, stroke_width=3)
    value = record["displayValue"]
    if group == "achievements":
        icon(root, key, width/2-12, 14, 24, paint, logos)
        text(root, value, width/2, 86, 43 if len(value) <= 8 else 30, paint, 780, text_anchor="middle")
        text(root, label.upper(), width/2, 111, 14, palette["primary"], 740, text_anchor="middle")
        text(root, record["scope"], width/2, 133, 11, palette["muted"], family=MONO, text_anchor="middle")
    else:
        icon(root, key, 20, 20, 24, paint, logos)
        text(root, label.upper(), 55, 38, 17, palette["primary"], 760, letter_spacing=0.8)
        text(root, value, 20, 94, 44 if len(value) <= 10 else 30,
             palette["primary"] if group == "github" else paint, 790)
        descriptions = wrap(record["scope"], width=45)[:2]
        for index, line in enumerate(descriptions):
            text(root, line, 21, 117 + index*14, 12, palette["muted"], family=MONO)
    return serialize(root)


def dashboard_description(identity, page):
    return f'{identity["name"]}, {page["title"]}. ' + " ".join(metric_description(panel) for panel in page["metrics"])


def dashboard(spec, page, identity, palette, layout):
    key, heading, _, panels = spec
    width, height = layout["canvas"]
    root = svg(width, height, heading, dashboard_description(identity, page))
    metadata(root, page)
    frame(root, 0, 0, width, height, palette, 16)
    status = page["visualStatus"]
    # Preserve the original desktop header; reserve room for the compact status badge.
    heading_size = 22
    if key == "project-performance" and width < 1200:
        available = width - 39 - len(status) * 7.8 - 16 - 28
        heading_size = max(12, min(22, int(available / (len(heading) * .64))))
    node(root, "rect", x=28, y=16, width=29, height=27, rx=5, fill=palette["inner"], stroke=palette["green"])
    node(root, "path", d="M34 24l7 5-7 5m9 0h7", fill="none", stroke=palette["green"], stroke_width=1.7)
    text(root, heading, 67, 38, heading_size, palette["primary"], 690, MONO)
    status_color = palette["green" if status == "Profile metrics" else "blue" if key == "impact-in-production" else "muted"]
    node(root, "line", x1=28, y1=63, x2=width-28, y2=63, stroke=palette["border"])
    text(root, status, width-27, 37, 13, palette["muted"], 650, MONO, text_anchor="end")
    node(root, "circle", cx=width-39-len(status)*7.8, cy=32, r=3.5, fill=status_color)
    if key == "project-performance":
        text(root, page["project"], 28, 58, 12, palette["muted"], family=MONO)
    left = layout["padding"]
    gap = layout["gap"]
    columns = layout.get("columns", 4)
    panel_width = (width - 2*left - (columns-1)*gap) / columns
    for index, (panel, record) in enumerate(zip(panels, page["metrics"], strict=True)):
        panel_id, title, _, accent, _ = panel
        row, column = divmod(index, columns)
        top = layout["panelTop"] + row * (layout["panelHeight"] + gap)
        group = node(root, "g", id=f"panel-{panel_id}",
                     transform=f"translate({left + column*(panel_width+gap):g} {top})")
        frame(group, 0, 0, panel_width, layout["panelHeight"], palette, 12, inner=True)
        value = record["displayValue"]
        text(group, value, 18, 49, 42 if len(value) < 9 else 30, palette[accent], 800)
        # Small accent marker, not a data-dependent progress indicator.
        node(group, "rect", x=panel_width-46, y=14, width=28, height=28, rx=6, fill=palette[accent], opacity=0.13)
        node(group, "path", d=f"M{panel_width-38} 28h12m-6-6v12", fill="none", stroke=palette[accent], stroke_width=1.5)
        text(group, title, 18, 83, 15, palette["primary"], 730)
        scope = record["scope"]
        lines = scope.split(": ", 1) if panel_id == "award-distribution" else wrap(scope, width=35)
        for i, line in enumerate(lines[:2]):
            text(group, line, 18, 105+i*13, 11, palette["muted"], family=MONO)
        chart = node(group, "g", transform="translate(18 130)")
        draw_chart(chart, panel, (panel_width-36, 26), palette, record["samples"])
        if panel_id in ("audit-indicators", "security-tiers"):
            captions = ("IAM", "Logs", "Crypto") if panel_id == "audit-indicators" else ("Detect", "Triage", "Respond")
            for n, caption in enumerate(captions, 1):
                text(chart, caption, (panel_width-36)*n/4, 35, 10, palette["muted"],
                     family=MONO, text_anchor="middle")
    return serialize(root)


def repository_card(repo, palette, config):
    dimensions = config["canvas"]
    width, height = dimensions
    root = svg(width, height, repo["name"], repository_description(repo))
    metadata(root, repo)
    accent = palette[config["language"].get(repo["language"], "muted")]
    frame(root, 0, 0, width, height, palette, 8)
    icon(root, "repositories", 17, 16, 24, accent, {})
    text(root, repo["name"], 49, 34, 19 if len(repo["name"]) < 26 else 15, palette["primary"], 770)
    node(root, "path", d=f"M{width-36} 31l14-14m-8 0h8v8", fill="none", stroke=accent, stroke_width=2)
    lines = wrap(repo["description"], width=43, max_lines=3, placeholder="…")
    for index, line in enumerate(lines):
        text(root, line, 18, 61+index*17, 14, palette["muted"])
    node(root, "circle", cx=21, cy=height-21, r=4, fill=accent)
    line = f'{repo["language"] or "Language unlisted"} · ★ {repo["stars"]:,} · {repo["pushedAt"][:10]}'
    text(root, line, 32, height-17, 12, palette["primary"], family=MONO)
    node(root, "path", d=f"M9 {height-2}H{width-9}", fill="none", stroke=accent, stroke_width=2)
    return serialize(root)


def repository_description(repo):
    return f'{repo["name"]}. {repo["description"]}. {repo["language"] or "Language unlisted"}, {repo["stars"]} stars, pushed {repo["pushedAt"][:10]}.'
