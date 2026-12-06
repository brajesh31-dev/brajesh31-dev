"""Compose the README hero from shared SVG primitives and profile configuration."""

from generators.components.animations.motion import animate_values, css_motion, translate_gradient
from generators.components.effects.filters import glow
from generators.components.gradients.stops import gradient
from generators.components.typography.text import centered_text
from generators.core.svg.builder import local_ref, node, serialize


def define_paint(defs, theme, layout, animation):
    cx, cy, radius = layout["backdrop_glow"]
    gradient(
        defs, "radialGradient", "backdrop", (0, 0.42, 1), theme["background"],
        cx=cx, cy=cy, r=radius,
    )
    blue, gray, green = theme["name_gradient"]
    paints = {
        "name": ((0, 0.25, 0.5, 0.75, 1), (blue, gray, green, gray, blue)),
        "border": ((0, 0.5, 1), (*theme["border"], theme["border"][0])),
    }
    for identifier, (offsets, colors) in paints.items():
        left, right = layout["gradients"][identifier]
        for suffix in ("", "-still"):
            paint = gradient(
                defs, "linearGradient", identifier + suffix, offsets, colors,
                x1=left, x2=right, y1=0, y2=0, gradientUnits="userSpaceOnUse",
                spreadMethod="repeat",
            )
            if not suffix:
                translate_gradient(paint, animation["svg"][identifier], animation["repeat"]["svg"])


def define_effects(defs, animation):
    for suffix in ("", "-still"):
        effect = node(defs, "filter", id="crackle" + suffix, x="-30%", y="-30%",
                      width="160%", height="160%")
        noise = node(effect, "feTurbulence", type="fractalNoise", baseFrequency=0.013,
                     numOctaves=2, seed=2, result="field")
        if not suffix:
            repeat = animation["repeat"]["svg"]
            animate_values(noise, "baseFrequency", animation["svg"]["noise_frequency"], repeat)
            animate_values(noise, "seed", animation["svg"]["noise_seed"], repeat)
        node(effect, "feDisplacementMap", in_="SourceGraphic", in2="field",
             scale=16, xChannelSelector="R", yChannelSelector="G")

    glow(defs, "edge-halo", 5, dict(x="-40%", y="-40%", width="180%", height="180%"), layers=2)
    glow(defs, "title-halo", 6, dict(x="-20%", y="-60%", width="140%", height="220%"))


def define_styles(defs, animation):
    reduced = animation["reduced_motion"]
    opacity_rules = "\n".join(
        f'[class^="{group}"] {{ opacity: {opacity}; }}'
        for group, opacity in reduced["opacity"].items()
    )
    node(defs, "style", css_motion(animation) + f"""
@media {reduced["media"]} {{
  * {{ animation: none !important; }}
  {opacity_rules}
  .name-paint {{ fill: url(#name-still); }}
  .border-paint {{ stroke: url(#border-still); }}
  .electric {{ filter: url(#crackle-still); }}
}}
""".rstrip())


def draw_decoration(root, theme, layout):
    width, height = layout["canvas"]
    particles = node(root, "g", fill=theme["particle"])
    for index, (x, y, radius) in enumerate(layout["particles"]):
        node(particles, "circle", cx=x, cy=y, r=radius, class_=f"spark-{'abc'[index % 3]}")

    bolts = node(root, "g", stroke_width=2, filter=local_ref("edge-halo"),
                 stroke_linecap="round", stroke_linejoin="round")
    for suffix, points, color in zip(
        "ab", layout["bolts"], (theme["accents"]["blue"], theme["text"]["muted"]), strict=True
    ):
        coordinates = " ".join(f"{x},{y}" for x, y in points)
        node(bolts, "polyline", points=coordinates, stroke=color, class_=f"bolt-{suffix}")

    border = layout["border"]
    inset = border["inset"]
    halo = node(root, "g", filter=local_ref("edge-halo"))
    node(halo, "rect", x=inset, y=inset, width=width - 2 * inset, height=height - 2 * inset,
         rx=border["radius"], stroke_width=border["stroke"], stroke=local_ref("border"),
         filter=local_ref("crackle"), class_="border-paint electric")

    bracket = layout["brackets"]
    inset, length = bracket["inset"], bracket["length"]
    corners = node(root, "g", stroke=theme["accents"]["green"], stroke_width=bracket["stroke"],
                   stroke_linecap="round", class_="corner")
    for x, dx in ((inset, length), (width - inset, -length)):
        for y, dy in ((inset, length), (height - inset, -length)):
            node(corners, "polyline", points=f"{x},{y + dy} {x},{y} {x + dx},{y}")


def render(identity, theme, layout, animation):
    name = identity["name"]
    role = f'{identity["designation"]} | {identity["specialization"]}'
    width, height = layout["canvas"]
    root = node(None, "svg", xmlns="http://www.w3.org/2000/svg", width=width, height=height,
                viewBox=" ".join(map(str, layout["view_box"])), fill="none", role="img",
                aria_labelledby="hero-title hero-description")
    node(root, "title", f"{name} — {role}", id="hero-title")
    node(root, "desc", "Profile banner with a glowing border and stars. "
         "The centered name is followed by the professional role.", id="hero-description")
    defs = node(root, "defs")
    define_paint(defs, theme, layout, animation)
    define_effects(defs, animation)
    define_styles(defs, animation)

    node(root, "rect", width=width, height=height, rx=layout["backdrop_radius"],
         fill=local_ref("backdrop"))
    draw_decoration(root, theme, layout)

    content = node(root, "g", class_="float", font_family=theme["typography"]["family"])
    text = layout["text"]
    centered_text(content, f'‹ {identity["username"].upper()} ›', text["handle"],
                  fill=theme["accents"]["green"])
    centered_text(content, name, text["name"], fill=local_ref("name"),
                  filter=local_ref("title-halo"), class_="name-paint")
    line = layout["underline"]
    node(content, "line", x1=line["x1"], x2=line["x2"], y1=line["y"], y2=line["y"],
         stroke_width=line["stroke"], stroke_linecap="round", stroke=local_ref("border"),
         stroke_dasharray=" ".join(map(str, line["dash"])), class_="border-paint dash")
    centered_text(content, role, text["role"], fill=theme["text"]["secondary"])
    return serialize(root)
