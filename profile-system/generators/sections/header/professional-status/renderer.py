"""Compose the professional availability card from shared profile primitives."""

from generators.components.animations.motion import css_motion
from generators.components.effects.filters import glow
from generators.components.gradients.stops import gradient
from generators.components.typography.text import centered_text
from generators.core.svg.builder import local_ref, node, serialize


def display_status(availability):
    if availability["confirmed"] is True:
        workplace = " / ".join(availability["workplace_preferences"])
        employment = " or ".join(availability["employment_types"])
        context = " · ".join(filter(None, (workplace, employment)))
        return availability["status"], context
    return availability["neutral_status"], availability["neutral_context"]


def render_motion(config):
    pulse, halo, bars = (config[key] for key in ("pulse", "glow", "bars"))
    start, end = pulse["scale"]
    low, high = bars["scale"]
    dim, bright = halo["opacity"]
    selectors = {
        "status-ring": ("ring-size", pulse["duration"], pulse["easing"], 0),
        "status-ripple": ("ring-fade", pulse["duration"], pulse["easing"], 0),
        "status-halo": ("edge-shimmer", halo["duration"], halo["easing"], 0),
    }
    for index, delay in enumerate(bars["delays"]):
        selectors[f"status-bar-{index}"] = ("bar-rise", bars["duration"], bars["easing"], delay)
    rules = css_motion({
        "repeat": config["repeat"],
        "css": selectors,
        "keyframes": {
            "ring-size": {"transform": {"0%": f"scale({start})", "100%": f"scale({end})"}},
            "ring-fade": {"opacity": {"0%": pulse["opacity"][0], "100%": pulse["opacity"][1]}},
            "edge-shimmer": {"opacity": {"0%,100%": dim, "50%": bright}},
            "bar-rise": {"transform": {"0%,100%": f"scaleY({low})", "50%": f"scaleY({high})"}},
        },
    })
    reduced = config["reduced_motion"]
    return rules + f"""
.status-ring {{ transform-box: fill-box; transform-origin: center; }}
.status-bar {{ transform-box: fill-box; transform-origin: center bottom; }}
@media {reduced["media"]} {{
  * {{ animation: none !important; }}
  .status-ripple {{ opacity: 0; }}
  .status-bar {{ transform: scaleY({reduced["bar_scale"]}); }}
}}
""".rstrip()


def label(parent, content, metrics, color, **attributes):
    return node(
        parent, "text", content, x=metrics["x"], y=metrics["y"],
        font_size=metrics["size"], font_weight=metrics["weight"], fill=color, **attributes,
    )


def draw_chips(root, chips, palette, row):
    x = row["x"]
    y = row["y"]
    height = row["height"]
    for chip, width in zip(chips, row["widths"], strict=True):
        paint = palette["accents"][chip["accent"]]
        group = node(root, "g", class_="specialization-chip")
        node(group, "rect", x=x, y=y, width=width, height=height,
             rx=height / 2, fill=paint["tint"], stroke=paint["outline"])
        centered_text(group, chip["label"], {
            "x": x + width / 2, "y": y + 19.5, "size": row["size"],
            "spacing": 0, "weight": row["weight"],
        }, fill=paint["text"])
        x += width + row["gap"]


def draw_bars(root, layout, palette, motion):
    bars = node(root, "g", class_="activity-bars", aria_hidden="true")
    for index, (height, accent, _) in enumerate(zip(
        layout["heights"], layout["accents"], motion["bars"]["delays"], strict=True
    )):
        x = layout["x"] + index * (layout["width"] + layout["gap"])
        node(bars, "rect", x=x, y=layout["baseline"] - height, width=layout["width"],
             height=height, rx=layout["width"] / 2, fill=palette["accents"][accent]["outline"],
             class_=f"status-bar status-bar-{index}")


def render(developer, availability, theme, layout, motion):
    status, context = display_status(availability)
    title = availability["professional_title"] or (
        f'{developer["designation"]} | {availability["specialization_label"]}'
    )
    contact = availability["contact_display_text"]
    palette = theme["professional_status"]
    active = palette["accents"][availability["status_indicator_accent"]]
    width, height = layout["canvas"]
    root = node(None, "svg", xmlns="http://www.w3.org/2000/svg", width=width, height=height,
                viewBox=f"0 0 {width} {height}", role="img",
                aria_labelledby="availability-title availability-description")
    node(root, "title", f'{developer["name"]} — {status}', id="availability-title")
    specialties = ", ".join(chip["label"] for chip in availability["chips"])
    description = ". ".join(filter(None, (title, context, specialties, contact)))
    node(root, "desc", f"{description}. The animated bars are decorative.",
         id="availability-description")
    defs = node(root, "defs")
    gradient(defs, "linearGradient", "status-edge", (0, 0.32, 0.67, 1),
             palette["edge"], x1="0%", y1="0%", x2="100%", y2="12%")
    gradient(defs, "radialGradient", "status-surface", (0, 1),
             (palette["highlight"], palette["surface"]), cx="6%", cy="8%", r="99%")
    glow(defs, "status-soft-light", 2.6, dict(x="-5%", y="-15%", width="110%", height="130%"))
    node(defs, "style", render_motion(motion))
    frame = layout["frame"]
    inset = frame["inset"]
    bounds = dict(x=inset, y=inset, width=width - 2 * inset,
                  height=height - 2 * inset, rx=frame["radius"])
    node(root, "rect", **bounds, fill=local_ref("status-surface"),
         stroke=local_ref("status-edge"), stroke_width=frame["stroke"])
    node(root, "rect", **bounds, fill="none", stroke=local_ref("status-edge"),
         stroke_width=2, opacity=0.38, filter=local_ref("status-soft-light"), class_="status-halo")
    content = node(root, "g", font_family=theme["typography"]["family"])
    indicator = layout["indicator"]
    dot = dict(cx=indicator["x"], cy=indicator["y"], r=indicator["radius"])
    ripple = node(content, "g", class_="status-ripple")
    node(ripple, "circle", **dot, fill=active["outline"], class_="status-ring")
    node(content, "circle", **dot, fill=active["outline"])
    label(content, status, layout["status"], active["text"], letter_spacing=layout["status"]["spacing"])
    label(content, context, layout["context"], palette["muted"])
    label(content, title, layout["title"], palette["title"])
    draw_chips(content, availability["chips"], palette, layout["chips"])
    draw_bars(content, layout["bars"], palette, motion)
    centered_text(content, contact, {**layout["contact"], "spacing": 0}, fill=palette["contact"])
    return serialize(root)
