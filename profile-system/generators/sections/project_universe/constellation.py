"""Connect the newest repositories around the profile avatar."""
import math
from .canvas import point


def draw(c, snapshot, data):
    c.title("01 / CONSTELLATION", "The newest public repositories in orbit")
    c.avatar_at(500, 360, 49, c.blue)
    c.ring(500, 360, 74, c.blue, 22)
    items = data["constellation"]
    for i, repo in enumerate(items):
        angle = -math.pi * .75 + i * math.tau / len(items)
        x, y = point(500, 360, 265, 159, angle)
        color = c.color(repo["language"])
        route = f"M500 360Q{(500+x)/2:.1f} {y:.1f} {x:.1f} {y:.1f}"
        c.path(route, color, 2, 'opacity=".6"')
        c.signal(route, color, 4 + i)
        c.circle(x, y, 48, "url(#halo)", extra='class="pulse"')
        c.badge(x, y, repo["language"], 27)
        c.ring(x, y, 37, color, 15 + i * 2)
        c.label(x, y + 59, repo["name"], 31, size=21, anchor="middle")
        c.text(x, y + 83, f'{repo["language"] or "Unclassified"} · ★ {repo["stars"]}', 15, color, "middle", True)

