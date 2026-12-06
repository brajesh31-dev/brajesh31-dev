"""Animate a data-sized system of language planets, moons and push comets."""
import math
from html import escape


def draw(c, snapshot, data):
    c.title("04 / ORBITAL INVENTORY", "Planet radius and inventory report detected source-code bytes")
    c.avatar_at(500, 354, 52, c.color("Sun"))
    total = sum(size for _, size in data["languages"])
    languages = data["languages"]
    for i, (language, size) in enumerate(languages):
        rx = 91 + 348 * (i+1) / max(1,len(languages))
        ry = 51 + 121 * (i+1) / max(1,len(languages))
        cx, cy = 500, 354
        route = f"M{cx-rx:.1f} {cy}a{rx:.1f} {ry:.1f} 0 1 0 {2*rx:.1f} 0a{rx:.1f} {ry:.1f} 0 1 0 {-2*rx:.1f} 0"
        color = c.color(language)
        c.path(route, color, 1, 'opacity=".32"')
        c.add(f'<g class="signal" style="offset-path:path(\'{route}\');--duration:{43+i%18*3}s;animation-delay:{-i*7}s;--rest:{(i*37)%100}%">')
        c.badge(0, 0, language, 12+22*math.sqrt(size/max(total,1)))
        for moon_index, repo in enumerate(r for r in data["moons"] if r["language"] == language):
            c.add(f'<g class="spin" style="--duration:{12+moon_index*3}s;--origin:0px 0px">')
            c.circle(34+moon_index*5, 0, 3, color)
            c.add(f'<title>{escape(repo["name"])}</title>')
            c.add('</g>')
        c.add('</g>')
        c.label(39+(i%4)*235, 604+(i//4)*28, f'{language} · {100*size/max(total,1):.1f}%', 27, size=16, color=color, mono=True)
    for i, repo in enumerate(data["comets"]):
        route = f"M-140 {195+i*50}Q490 {130+i*57} 1140 {330+i*47}"
        duration = 12+i*4
        c.add(f'<g class="signal" style="offset-path:path(\'{route}\');--duration:{duration}s;animation-delay:{-i*5}s;--rest:{28+i*16}%">')
        c.path("M-60 8L0 0", c.blue, 2, 'opacity=".6"')
        c.circle(0, 0, 4, c.blue)
        c.label(9, -6, repo["name"], 24, size=13)
        c.add('</g>')

