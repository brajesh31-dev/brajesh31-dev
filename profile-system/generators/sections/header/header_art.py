"""Small individually themed graphics used by the native header."""

from generators.components.animations.motion import css_motion
from generators.components.gradients.stops import gradient
from generators.core.svg.builder import local_ref, node, serialize

GLYPHS = {
    "globe": "M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20ZM2 12h20M12 2c5 5 5 15 0 20-5-5-5-15 0-20Z",
    "compass": "M12 2 22 12 12 22 2 12ZM15 9l-2 5-4 1 2-5Z",
    "followers": "M16 7a4 4 0 1 1-8 0 4 4 0 0 1 8 0ZM4 22v-3a8 8 0 0 1 16 0v3",
    "repositories": "M3 4h7l2 3h9v13H3Z",
    "profile-views": "M2 12s4-6 10-6 10 6 10 6-4 6-10 6S2 12 2 12Zm13 0a3 3 0 1 1-6 0 3 3 0 0 1 6 0Z",
    "total-stars": "m12 2 3 6 7 1-5 5 1 7-6-3-6 3 1-7-5-5 7-1Z",
    "contributions": "M3 3h7v7H3Zm11 0h7v7h-7ZM3 14h7v7H3Zm11 0h7v7h-7Z",
    "pull-requests": "M6 7v10m12 0v-6c0-3-2-5-5-5h-1m2-2-2 2 2 2M8 5a2 2 0 1 1-4 0 2 2 0 0 1 4 0Zm0 14a2 2 0 1 1-4 0 2 2 0 0 1 4 0Zm12 0a2 2 0 1 1-4 0 2 2 0 0 1 4 0Z",
    "clock": "M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20Zm0 4v6l4 2",
    "github-since": "M3 5h18v16H3ZM7 2v6m10-6v6M3 10h18",
    "github-time": "M2 12h4l2-6 4 12 4-12 2 6h4",
    "hackathon-awards": "M7 3h10v7a5 5 0 0 1-10 0Zm0 2H3v3a4 4 0 0 0 4 4m10-7h4v3a4 4 0 0 1-4 4m-5 3v6m-5 0h10",
    "hackathons": "M10 4 4 12l6 8m4-16 6 8-6 8",
    "npm-packages": "m12 2 9 5v10l-9 5-9-5V7Zm-9 5 9 5 9-5m-9 5v10",
    "npm-downloads": "M12 2v13m-5-5 5 5 5-5M3 16v5h18v-5",
}


def svg(width, height, title, description):
    root = node(None, "svg", xmlns="http://www.w3.org/2000/svg", width=width, height=height,
                viewBox=f"0 0 {width} {height}", role="img", aria_labelledby="title description")
    node(root, "title", title, id="title")
    node(root, "desc", description, id="description")
    return root


def icon(root, name, x, y, size, color, logos):
    group = node(root, "g", transform=f"translate({x} {y}) scale({size / 24:g})")
    if name in logos:
        node(group, "path", d=logos[name], fill=color)
    else:
        node(group, "path", d=GLYPHS[name], fill="none", stroke=color, stroke_width=1.7,
             stroke_linecap="round", stroke_linejoin="round")


def button(link, palette, layout, logos):
    _, label, identity, _, accent, logo = link
    width, height, split = (layout[key] for key in ("width", "height", "segmentWidth"))
    root = svg(width, height, f"{label} · {identity}", f"Link to {identity} on {label}.")
    node(root, "rect", x=0.5, y=0.5, width=width-1, height=height-1, rx=4,
         fill=palette["surface"], stroke=palette["border"])
    node(root, "path", d=f"M5 1H{split}V{height-2}H5Q1 {height-2} 1 {height-6}V5Q1 1 5 1",
         fill=palette["inner"])
    node(root, "path", d=f"M{split} 2V{height-2}", stroke=palette["border"])
    node(root, "path", d=f"M4 {height-2}H{width-4}", stroke=palette[accent], stroke_width=2)
    icon(root, logo, 10, 11, 17, palette[accent], logos)
    group = node(root, "g", font_family="system-ui, sans-serif")
    node(group, "text", label, x=34, y=25, fill=palette["primary"], font_size=12,
         font_weight=750, letter_spacing=0.5)
    node(group, "text", identity, x=split+10, y=25, fill=palette[accent], font_size=12 if len(identity) > 17 else 13, font_weight=650)
    return serialize(root)


def draw_chart(root, panel, layout, palette, values):
    key, label, _, accent, kind = panel
    width, height = layout
    color = palette[accent]
    if kind == "line":
        for y in (5, 13, 21):
            node(root, "line", x1=1, x2=width-1, y1=y, y2=y, stroke=palette["border"], stroke_dasharray="3 4")
        if values:
            minimum, maximum = min(values), max(values)
            span = maximum - minimum
            points = [f"{2+i*(width-4)/max(1,len(values)-1):.2f},{22-(v-minimum)*17/span if span else 13:.2f}"
                      for i, v in enumerate(values)]
            node(root, "polyline", points=" ".join(points), fill="none", stroke=color, stroke_width=1.7)
    elif kind == "segments":
        if key == "availability-bars" and not values:
            segments = [(palette["muted"], False)] * 10
        else:
            keys = {"award-distribution": ("cyan", "blue", "purple"), "event-distribution": ("amber", "muted"),
                    "traffic-classes": ("blue", "green"),
                    "availability-bars": ("green", "amber")}.get(key, (accent,))
            counts = values or [0]
            total = sum(counts)
            if total > 32:
                counts = [max(1, round(value * 28 / total)) if value else 0 for value in counts]
            segments = [(palette[keys[index]], True) for index, count in enumerate(counts) for _ in range(count)]
            segments = segments or [(palette["border"], False)] * 8
        step = width / len(segments)
        for index, (paint, measured) in enumerate(segments):
            node(root, "rect", x=f"{index*step+1:.2f}", y=7, width=f"{max(step-3,1):.2f}",
                 height=13, rx=2, fill=paint if measured else "none", stroke=paint)
    elif kind == "progress":
        node(root, "rect", x=1, y=9, width=width-2, height=9, rx=4, fill=palette["border"])
        if values:
            node(root, "rect", x=1, y=9, width=(width-2)*values[0]/100, height=9, rx=4, fill=color)
    elif kind == "symbol":
        # Illustrative, non-quantitative marks; never fabricate samples.
        if key == "sentence-pairs":
            for index in range(3):
                x = width/4*(index+1)
                node(root, "rect", x=x-13, y=5, width=26, height=17, rx=3, fill="none", stroke=color)
                node(root, "path", d=f"M{x-8} 10h16m-16 5h12", fill="none", stroke=color)
        elif key == "gpt-parameters":
            for index in range(5):
                x = width/6*(index+1)
                node(root, "rect", x=x-10, y=5, width=20, height=17, rx=3, fill="none", stroke=color)
                node(root, "path", d=f"M{x-6} 10h12m-12 5h12", fill="none", stroke=color)
        else:
            node(root, "path", d=f"M1 13H{width-1}", fill="none", stroke=color, stroke_dasharray="5 4")
            node(root, "circle", cx=width-8, cy=13, r=5, fill="none", stroke=color)
    else:
        for index in range(3):
            x = width/4*(index+1)
            node(root, "circle", cx=x, cy=13, r=8, fill="none", stroke=color, opacity=0.7)
            if key == "security-tiers" and values:
                node(root, "circle", cx=x, cy=13, r=3, fill=color)
            elif values and index < len(values) and values[index]:
                node(root, "path", d=f"M{x-4} 13l3 3 5-6", fill="none", stroke=color)
            else:
                node(root, "line", x1=x-3, x2=x+3, y1=13, y2=13, stroke=color)


def divider(identifier, seconds, palette):
    root = svg(840, 24, f"{identifier.title()} divider", "Decorative engineering divider.")
    defs = node(root, "defs")
    fade = gradient(defs, "linearGradient", "fade", (0, 0.3, 0.7, 1),
                    (palette["cyan"], palette["cyan"], palette["purple"], palette["purple"]),
                    x1="0%", x2="100%")
    fade[0].set("stop-opacity", "0")
    fade[-1].set("stop-opacity", "0")
    paths = {
        "diamond": "M4 12H408M432 12H836M420 3l9 9-9 9-9-9Z",
        "circuit": "M4 14H250l7-7h115l8 7h82l7-7h100l8 7h259",
        "pulse": "M4 12H836",
        "signal": "M4 12H389l6-3 7 6 6-12 8 18 7-13 6 6 7-2H836",
    }
    node(root, "path", d=paths[identifier], fill="none", stroke=local_ref("fade"), stroke_width=1.4)
    if identifier in ("pulse", "circuit"):
        y = 12 if identifier == "pulse" else 14
        node(root, "path", d=f"M-25 {y}H0", class_="energy", stroke=palette["cyan"],
             stroke_width=3, stroke_linecap="round")
        frames = {"transform": {"0%": "translateX(-5px)", "100%": "translateX(870px)"}}
        easing = "linear"
        if identifier == "circuit":
            for x, at in ((250, 14), (372, 7), (462, 14), (569, 7)):
                node(root, "circle", cx=x, cy=at, r=2.2, fill=palette["blue"])
    else:
        for x, y in ((420, 12),) if identifier == "diamond" else ((389, 12), (416, 21), (436, 12)):
            node(root, "circle", cx=x, cy=y, r=3, fill=palette["cyan"], class_="energy")
        frames = {"opacity": {"0%,100%": 0.28, "50%": 1}}
        easing = "ease-in-out"
    styles = css_motion({"repeat": {"css": "infinite"}, "css": {"energy": ("flow", seconds, easing, 0)},
                         "keyframes": {"flow": frames}})
    node(defs, "style", styles + "\n@media (prefers-reduced-motion: reduce){.energy{animation:none}}")
    return serialize(root)


def typing(config, palette):
    width, height, char = 840, 61, 12
    statements = config["statements"]
    durations = [len(s)*(config["typeMs"]+config["deleteMs"])+config["pauseMs"]+config["gapMs"]
                 for s in statements]
    total = sum(durations)
    root = svg(width, height, "Engineering focus", config["caption"] + ". " + " ".join(statements))
    defs = node(root, "defs")
    group = node(root, "g", font_family="ui-monospace, Consolas, monospace",
                 text_anchor="middle", fill=palette["cyan"])
    node(group, "text", config["caption"], x=420, y=15, font_size=11, letter_spacing=3)
    node(group, "text", statements[0], x=420, y=45, font_size=20, class_="static")
    rules = [".static{display:none}", f"@keyframes blink{{50%{{opacity:0}}}}",
             f".cursor{{animation:blink {config['cursorMs']}ms steps(1,end) infinite}}"]
    at = 0
    for i, (sentence, span) in enumerate(zip(statements, durations, strict=True)):
        count = len(sentence)
        x = (width - count*char)/2
        times = [at, at+count*config["typeMs"], at+count*config["typeMs"]+config["pauseMs"],
                 at+span-config["gapMs"], at+span]
        start, typed, pause, gone, end = (f"{value/total*100:.8f}%" for value in times)
        clip = node(defs, "clipPath", id=f"clip-{i}")
        node(clip, "rect", x=x, y=22, width=0, height=32, class_=f"wipe-{i}")
        line = node(group, "g", class_=f"animated line-{i}")
        node(line, "text", sentence, x=420, y=45, font_size=20, textLength=count*char,
             lengthAdjust="spacingAndGlyphs", clip_path=local_ref(f"clip-{i}"))
        cursor = node(line, "g", class_=f"caret-{i}")
        node(cursor, "rect", x=x, y=27, width=2, height=20, fill=palette["cyan"], class_="cursor")
        visible = "" if at == 0 else "0%{visibility:hidden}"
        rules.append(f"@keyframes show-{i}{{{visible}{start}{{visibility:visible}}"
                     f"{end}{{visibility:hidden}}100%{{visibility:hidden}}}}")
        rules.append(f".line-{i}{{animation:show-{i} {total}ms steps(1,end) infinite}}")
        for name, property_name, scale in (
            ("wipe", "width", lambda n: f"{n}px"),
            ("caret", "transform", lambda n: f"translateX({n}px)"),
        ):
            zero, full = scale(0), scale(count*char)
            rules.append(f"@keyframes {name}-{i}{{0%,{start}{{{property_name}:{zero};"
                         f"animation-timing-function:steps({count},end)}}"
                         f"{typed},{pause}{{{property_name}:{full};animation-timing-function:steps({count},end)}}"
                         f"{gone},100%{{{property_name}:{zero}}}}}")
            rules.append(f".{name}-{i}{{animation:{name}-{i} {total}ms linear infinite}}")
        at += span
    rules.append("@media (prefers-reduced-motion: reduce){.animated,.cursor{display:none}.static{display:inline}*{animation:none!important}}")
    node(defs, "style", "\n".join(rules))
    return serialize(root)
