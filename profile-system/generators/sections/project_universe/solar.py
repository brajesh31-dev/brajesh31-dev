"""Use separate orbital regions only when the language inventory needs them."""
from collections import defaultdict
from html import escape
import math

REGION_LIMIT=12


def inventory(data):
    values=dict(data["languages"])
    for item in data["moons"]:
        values.setdefault(item["language"],None)
    return list(values.items())


def regions(data):
    entries=inventory(data)
    moons=defaultdict(list)
    for repo in data["moons"]:
        moons[repo["language"]].append(repo)
    total=sum(value for _,value in data["languages"])
    for start in range(0,len(entries),REGION_LIMIT):
        band=[]
        outer=39
        for language,size in entries[start:start+REGION_LIMIT]:
            radius=4.5+14*math.sqrt((size or 0)/max(1,total))
            satellites=moons[language]
            envelope=radius+(4.2 if satellites else 0)
            ry=outer+envelope+1
            outer=ry+envelope
            band.append((language,size,radius,ry,satellites))
        yield band,outer


def height(data):
    bands=list(regions(data))
    return sum(max(580,math.ceil(outer*2+148)) for _,outer in bands) if bands else 580


def draw(c,snapshot,data):
    c.stars(140)
    c.title("SOLAR SYSTEM · @"+snapshot["username"].upper(),"Developer Solar System")
    total=sum(value for _,value in data["languages"])
    offset=0
    for band,outer in regions(data):
        h=max(580,math.ceil(outer*2+148))
        cx,cy=388,offset+h/2+19
        c.circle(cx,cy,95,"url(#sunlight)")
        c.avatar_at(cx,cy,39,c.gold,solar=True)
        c.path(f"M758 {offset+115}V{offset+h-71}",c.border)
        c.text(780,offset+119,"L A N G U A G E S",11,c.blue,mono=True)
        for i,(language,size,radius,ry,moons) in enumerate(band):
            rx=ry+max(22,340-outer)
            path=f"M{cx-rx:.2f} {cy:.2f}a{rx:.2f} {ry:.2f} 0 1 0 {2*rx:.2f} 0a{rx:.2f} {ry:.2f} 0 1 0 {-2*rx:.2f} 0"
            color=c.paint(language)
            c.path(path,c.wire,extra='stroke-dasharray="3 7" stroke-opacity=".6"')
            rest=(46-i*37.3)%100
            c.moving(path,31+i*6,-rest*(31+i*6)/100,rest=rest)
            c.circle(0,0,radius+5,color,extra='opacity=".10"')
            c.badge(0,0,language,radius,solid=True)
            for j,repo in enumerate(moons):
                phase=360*j/len(moons)
                c.add(f'<g transform="rotate({phase:g})"><g class="spin" style="--origin:0px 0px;--duration:{12+i%4*2}s">')
                c.circle(radius+2.6,0,1.6,c.ink,extra=f'data-moon="{repo["id"]}"')
                c.add(f'<title>{escape(repo["name"])}</title></g></g>')
            c.add("</g>")
            yy=offset+148+i*29
            c.circle(786,yy,5.5,color)
            c.text(801,yy+4,language or "Unclassified",13,fit=137,weight=700)
            share=f"{100*size/max(total,1):.1f}%" if size is not None else "—"
            c.text(1010,yy+4,share,11,c.muted,"end",True)
        offset+=h
    if not inventory(data):
        c.avatar_at(388,309,39,c.gold,solar=True)
        c.text(780,145,"No detected languages",15,c.muted)
    for i,repo in enumerate(data["comets"]):
        route=f"M40 {115+i*22}L635 {147+i*22}"
        c.moving(route,13+i*5,-.45*i,rest=15+4*i,fade=True)
        c.path("M-77 -18L0 0",c.muted,1, 'opacity=".6"')
        c.circle(0,0,3.5,c.ink)
        c.text(9,-9,repo["name"],11,c.muted,mono=True,fit=160,outline=True)
        c.add("</g>")
    c.text(34,c.height-40,"Planets = languages · moons = recent repos · comets = recent pushes",10,c.muted,mono=True)
    c.text(34,c.height-20,"Language shares: GitHub code-byte snapshot",10,c.muted,mono=True)

