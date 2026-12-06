"""Rotate the galaxy geometry and labels around the same galactic center."""
import math
from .canvas import point


def draw(c, snapshot, data):
    c.title("03 / GALACTIC SURVEY", f'@{snapshot["username"]} · {data["count"]} eligible repositories · {data["stars"]} stars in scope')
    cx, cy = 500, 456
    c.circle(cx, cy, 164, "url(#halo)")
    c.circle(cx, cy, 17, c.blue, extra='class="pulse"')
    c.ring(cx, cy, 39, c.blue, 34)
    c.add('<g class="spin" style="--origin:500px 456px;--duration:108s">')
    groups = list(dict.fromkeys(r["language"] for r in data["galaxy"]))
    for i, language in enumerate(groups):
        angle = i * math.tau / len(groups)
        coords = [point(cx, cy, radius, radius, angle + .009 * radius) for radius in range(20, 232, 4)]
        route = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in coords)
        c.path(route, c.color(language), 7, 'opacity=".25"')
        c.path(route, c.color(language), 1.3, 'stroke-dasharray="2 4"')
    for i, repo in enumerate(data["galaxy"]):
        angle = i * math.tau / len(data["galaxy"])
        radius = 159 if i % 2 else 220
        x, y = point(cx, cy, radius, radius, angle)
        color = c.color(repo["language"])
        ax, ay = point(cx, cy, 111, 111, angle-.68)
        bx, by = point(cx, cy, 168, 168, angle-.29)
        c.path(f"M{ax:.1f} {ay:.1f}Q{bx:.1f} {by:.1f} {x:.1f} {y:.1f}", color, 1.2, 'opacity=".6"')
        c.circle(x, y, 20, "url(#halo)", extra='class="pulse"')
        c.circle(x, y, min(12, 4 + math.sqrt(repo["stars"])), color)
        c.add(f'<g class="spin" style="--origin:{x:.1f}px {y:.1f}px;--duration:108s;animation-direction:reverse">')
        c.path(f"M{x:.1f} {y:.1f}l12 -10h9", color)
        c.label(x+24, y-9, f'{repo["name"]} ★{repo["stars"]}', 24, size=15)
        c.add('</g>')
    c.add('</g>')
    for i, language in enumerate(groups):
        c.label(43+(i%5)*188, 758+(i//5)*21, language or "Unclassified", 22, size=15, color=c.color(language), mono=True)

