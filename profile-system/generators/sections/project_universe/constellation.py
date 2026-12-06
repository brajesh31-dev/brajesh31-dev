"""Arrange the latest repository around three asymmetric satellites."""
from html import escape


def draw(c, snapshot, data):
    c.title("PROJECT CONSTELLATION", "A universe of work")
    c.text(37, 105, "Newest public repositories under the same GitHub account", 16, c.muted)
    repos = data["constellation"]
    if not repos:
        c.text(500, 218, "No eligible public repositories", 22, c.muted, "middle")
        return
    cx, cy = 495, 244
    satellites = ((218, 192), (753, 159), (786, 295))
    for i, (repo, (x, y)) in enumerate(zip(repos[1:], satellites)):
        color = c.color(repo["language"])
        control_x = x + (cx-x)*.57
        control_y = y + (54, -47, 33)[i]
        d = f"M{cx} {cy}Q{control_x:.1f} {control_y} {x} {y}"
        c.path(d, color, 1.4, 'stroke-dasharray="3 6" opacity=".67"')
        c.signal(d, color, 5+i, -i*2, 3)
        c.circle(x, y, 44, "url(#halo)", extra='class="pulse"')
        c.badge(x, y, repo["language"], 23)
        c.ring(x, y, 34, color, 19+i*2)
        c.text(x, y+54, repo["name"], 20, anchor="middle", fit=231, weight=650)
        c.text(x, y+76, f'{repo["language"] or "Unclassified"} · ★ {repo["stars"]}', 15, color, "middle", fit=221)
    central = repos[0]
    color = c.color(central["language"])
    c.add(f'<g aria-label="Newest repository"><title>{escape(central["name"])}</title>')
    c.circle(cx, cy, 82, "url(#halo)", extra='class="pulse" style="--duration:4.5s"')
    c.badge(cx, cy, central["language"], 41)
    c.ring(cx, cy, 54, color, 20)
    c.ring(cx, cy, 66, color, 25, reverse=True)
    c.text(cx, cy+94, central["name"], 27, anchor="middle", fit=295, weight=720)
    c.text(cx, cy+118, f'{central["language"] or "Unclassified"} · ★ {central["stars"]}', 17, color, "middle", fit=280)
    c.add("</g>")

