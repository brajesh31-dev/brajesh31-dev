"""Use a shared spiral equation for the arms, repositories and rotating dust."""
import math
from collections import defaultdict
from .canvas import point

PERIOD = 108
FRAMES = 36
CENTER = (646, 241)


def span(c, name, property_name, values):
    frames = "".join(f"{i*100/FRAMES:.5f}%{{{property_name}:{value}}}" for i, value in enumerate(values))
    c.add(f'<style>@keyframes {name}{{{frames}}}</style>')


def arm_position(base_angle, radius, phase=0):
    return point(*CENTER, radius, radius, base_angle + .0115*radius + phase)


def draw(c, snapshot, data):
    c.text(36, 44, "REPO GALAXY", 15, c.blue, mono=True, weight=720)
    c.text(34, 92, "@"+snapshot["username"], 34, fit=284, weight=730)
    c.text(36, 124, f'{data["count"]} eligible repositories · {data["stars"]} stars', 17, c.muted, fit=282)
    c.text(36, 153, "Each arm is a primary language.", 16, c.muted)
    c.text(36, 175, "Each labeled star is a repository.", 16, c.muted)
    groups = defaultdict(list)
    for repo in data["galaxy"]:
        groups[repo["language"]].append(repo)
    c.circle(*CENTER, 192, "url(#halo)")
    c.circle(*CENTER, 48, "url(#halo)")
    c.circle(*CENTER, 8, c.blue, extra='class="pulse"')
    c.add('<g class="spin" style="--origin:646px 241px;--duration:108s">')
    stars = []
    for j, (language, repos) in enumerate(groups.items()):
        color = c.color(language)
        angle = j*math.tau/len(groups)
        samples = [arm_position(angle, r) for r in range(17,167,3)]
        route = "M" + "L".join(f"{x:.1f} {y:.1f}" for x,y in samples)
        c.path(route, color, 20, 'opacity=".08" stroke-linecap="round"')
        c.path(route, color, 2.2, 'opacity=".54" stroke-linecap="round"')
        for _ in range(52):
            radius = c.rng.uniform(13,172)
            dx, dy = arm_position(angle+c.rng.gauss(0,.09),radius)
            c.circle(dx,dy,c.rng.choice([.5,.8,1.2,1.7]),color,extra=f'opacity="{c.rng.uniform(.19,.70):.2f}"')
        for i, repo in enumerate(repos):
            radius = 57 + i*104/max(1,len(repos)-1)
            if len(repos)==1:
                radius = 98 + 16*(j%4)
            x,y=arm_position(angle,radius)
            c.circle(x,y,13,"url(#halo)",extra='class="pulse"')
            c.circle(x,y,min(9,3.6+math.sqrt(repo["stars"])),color,extra='stroke-width="1"')
            stars.append((repo,angle,radius,color))
    c.add("</g>")
    c.add(f'<style>.galaxy-track{{animation:var(--track) {PERIOD}s linear infinite}}@media(prefers-reduced-motion:reduce){{.galaxy-track{{animation:none}}}}</style>')
    for j, language in enumerate(groups):
        x, y = 37+(j%2)*137, 235+(j//2)*32
        c.circle(x+5,y-5,4,c.color(language))
        c.text(x+15,y,language or "Unclassified",16,c.color(language),fit=115)
    for i,(repo,angle,radius,color) in enumerate(stars):
        side = -1 if i%2 else 1
        slot=138+(i//2)*51
        labels, edges = [], []
        for frame in range(FRAMES+1):
            x,y=arm_position(angle,radius,frame*math.tau/FRAMES)
            lx=(474 if side<0 else 827)+(x-CENTER[0])*.07
            ly=slot+(y-CENTER[1])*.065
            labels.append((lx,ly))
            edges.append(f"M{x:.1f} {y:.1f}Q{(x+lx)/2:.1f} {ly-6:.1f} {lx-side*3:.1f} {ly-6:.1f}")
        a,b=f"galaxyLabel{i}",f"galaxyEdge{i}"
        span(c,a,"transform",[f"translate({x:.1f}px,{y:.1f}px)" for x,y in labels])
        span(c,b,"d",[f"path('{d}')" for d in edges])
        c.path(edges[0],color,1,'class="galaxy-track" '+f'style="--track:{b}" opacity=".62"')
        x,y=labels[0]
        c.add(f'<g class="galaxy-track" style="--track:{a};transform:translate({x:.1f}px,{y:.1f}px)">')
        c.text(0,0,repo["name"],16,anchor="end" if side<0 else "start",fit=135,weight=650)
        c.text(0,17,f'★ {repo["stars"]}',14,color,"end" if side<0 else "start")
        c.add("</g>")

