"""Render bounded orbital regions with one planet per detected language."""
import math
from html import escape

REGION_HEIGHT = 412
LANGUAGES_PER_REGION = 6


def inventory(data):
    languages = dict(data["languages"])
    for repo in data["moons"]:
        if repo["language"] not in languages:
            languages[repo["language"]] = None
    return list(languages.items())


def height(data):
    return 137 + REGION_HEIGHT * max(1, math.ceil(len(inventory(data))/LANGUAGES_PER_REGION))


def draw(c, snapshot, data):
    c.title("DEVELOPER SOLAR SYSTEM", "Languages in orbit", "Planet sizes reflect detected source-code bytes")
    entries = inventory(data)
    if not entries:
        c.avatar_at(376, 301, 39, c.gold, solar=True)
        c.text(675, 295, "No detected languages", 24, c.muted)
        return
    total = sum(count for _,count in data["languages"])
    for region, start in enumerate(range(0,len(entries),LANGUAGES_PER_REGION)):
        band = entries[start:start+LANGUAGES_PER_REGION]
        cx,cy=368, 335+region*REGION_HEIGHT
        c.avatar_at(cx, cy, 38, c.gold, solar=True)
        for i,(language,size) in enumerate(band):
            rx,ry=94+i*43,61+i*24
            orbit = f"M{cx-rx} {cy}a{rx} {ry} 0 1 0 {2*rx} 0a{rx} {ry} 0 1 0 {-2*rx} 0"
            color = c.color(language)
            c.path(orbit,color,1.2,'opacity=".46"')
            radius = 8+7*math.sqrt((size or 0)/max(total,1))
            c.moving(orbit,42+i*10,-(i*13+3),rest=(12+i*19)%100)
            c.badge(0,0,language,radius)
            moons = [r for r in data["moons"] if r["language"]==language]
            for j, repo in enumerate(moons):
                moon_radius = radius+4+(j//3)*3
                c.add(f'<g class="spin" style="--origin:0px 0px;--duration:{8+j%4*2}s;animation-delay:{-j*2}s">')
                c.add(f'<title>{escape(repo["name"])}</title>')
                c.circle(moon_radius,0,2.5,c.ink,extra='stroke-width="1"')
                c.add("</g>")
            c.add("</g>")
            label_y = cy-102+i*49
            c.circle(728,label_y-6,5,color)
            c.text(744,label_y,language or "Unclassified",21,color,fit=213,weight=650)
            summary = f"{100*size/max(total,1):.1f}% · {size:,} bytes" if size is not None else "Language bytes unavailable"
            c.text(744,label_y+20,summary,15,c.muted,fit=216)
    for i,repo in enumerate(data["comets"]):
        route=f"M-165 {172+i*45}Q283 {151+i*47} 717 {283+i*60}"
        c.moving(route,13+i*5,-i*4,rest=44+i*12,fade=True)
        c.path("M-58 11Q-24 2 0 0",c.blue,2,'opacity=".65"')
        c.circle(0,0,4,c.blue)
        c.text(8,-7,repo["name"],16,fit=147,weight=650)
        c.add("</g>")

