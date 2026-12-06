"""Lay out repository relationships with synchronized, node-specific motion."""
import math
from .canvas import point

SAMPLES = 16


def draw(c, snapshot, data):
    c.title("06 / RELATIONSHIP MAP", "Solid edges share a topic · dashed edges share a primary language")
    items = data["map"]
    nodes = []
    for i, repo in enumerate(items):
        angle = (i + .25) * math.tau / len(items)
        x, y = point(500, 398, 336, 181, angle)
        phase = i * 2.39996
        rest = [(x+8*math.cos(t*math.tau/SAMPLES+phase), y+7*math.sin(t*math.tau/SAMPLES+phase))
                for t in range(SAMPLES + 1)]
        nodes.append(rest)

    def animate(name, property_name, values):
        frames = "".join(f"{i*100/SAMPLES:g}%{{{property_name}:{value}}}" for i, value in enumerate(values))
        c.add(f'<style>@keyframes {name}{{{frames}}}</style>')

    def edge(name, start, end, color, decorative=False, dashed=False):
        def route(a, b):
            return f"M{a[0]:.1f} {a[1]:.1f}Q{(a[0]+b[0]+46)/2:.1f} {(a[1]+b[1]-37)/2:.1f} {b[0]:.1f} {b[1]:.1f}"
        paths = [route(a, b) for a, b in zip(start, end)]
        animate(name, "d", [f"path('{path}')" for path in paths])
        attrs = f'class="network-motion" style="--track:{name}" opacity="{.24 if decorative else .62}"'
        if dashed:
            attrs += ' stroke-dasharray="5 7"'
        c.path(paths[0], color, 1.6, attrs)

    c.add('<style>.network-motion{animation:var(--track) 19s linear infinite}@media(prefers-reduced-motion:reduce){.network-motion{animation:none}}</style>')
    for i, repo in enumerate(items):
        color = c.color(repo["language"])
        edge(f"ownership{i}", nodes[i], [(500,398)]*(SAMPLES+1), c.blue, decorative=True)
        for j, other in enumerate(items[:i]):
            shared = set(repo["topics"]) & set(other["topics"])
            if shared or repo["language"] and repo["language"] == other["language"]:
                edge(f"edge{i}n{j}", nodes[i], nodes[j], color, dashed=not shared)
    c.avatar_at(500, 398, 50, c.blue)
    for i, repo in enumerate(items):
        track = f"node{i}"
        animate(track, "transform", [f"translate({x:.1f}px,{y:.1f}px)" for x, y in nodes[i]])
        x, y = nodes[i][0]
        c.add(f'<g class="network-motion" style="--track:{track};transform:translate({x:.1f}px,{y:.1f}px)">')
        color = c.color(repo["language"])
        c.circle(0, 0, 38, "url(#halo)", extra='class="pulse"')
        c.badge(0, 0, repo["language"], min(28, 18+math.sqrt(repo["stars"])))
        c.label(0, 39, repo["name"], 20, size=16, anchor="middle")
        c.text(0, 58, f'★ {repo["stars"]}', 13, color, "middle", True)
        c.add('</g>')

