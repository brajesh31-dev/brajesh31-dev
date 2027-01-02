"""Compact organically seeded network with synchronized links and packets."""
import math
import re
from collections import defaultdict
from html import escape
from .canvas import ALIASES, luminance, rgb

FRAMES=32
PERIOD=26
CENTER=(520,329)
SEEDS=((624,409),(639,226),(408,187),(338,386),(756,315),(448,470),(730,170),(548,150),(547,521),(660,497))
IDENTITY={"brajesh","brajesh-kumar","brajesh31","brajesh31-dev"}
PROMOTIONAL={"portfolio","projects","github","github-profile","readme","developer","resume","showcase","personal",
             "trending","hackathon","opensource","open-source","seo","web","software","project"}


def meaningful_topics(topics):
    normalized={re.sub(r"[^a-z0-9+#]+","-",value.casefold()).strip("-") for value in topics}
    return {v for v in normalized-IDENTITY-PROMOTIONAL if v and not v.startswith(("brajesh-","portfolio-"))}


def occupy(items):
    placed=[]
    positions=[]
    for i,repo in enumerate(items):
        target=SEEDS[i]
        width=min(156,max(51,len(repo["name"])*7.1))
        radius=12+min(8,math.sqrt(repo.get("stars",0)))
        variants=[(dx,dy) for dy in range(-152,153,19) for dx in range(-285,286,19)]
        variants.sort(key=lambda v: v[0]**2+1.18*v[1]**2)
        for dx,dy in variants:
            x,y=target[0]+dx,target[1]+dy
            extent=radius+11
            zones=((x-extent,y-extent,x+extent,y+extent),
                   (x-width/2-10,y+radius+5,x+width/2+10,y+radius+43))
            if any(left<70 or right>970 or top<117 or bottom>599
                   or math.hypot(max(left-520,520-right,0),max(top-329,329-bottom,0))<50
                   or any(left<a2 and right>a1 and top<b2 and bottom>b1 for a1,b1,a2,b2 in placed)
                   for left,top,right,bottom in zones):
                continue
            placed.extend(zones)
            positions.append((x,y))
            break
        else:
            # The narrow node and footnote lines keep long names inside their own label cell.
            raise ValueError("Project Map labels require more room than the reference layout")
    return positions


def draw_reference(c,snapshot,data):
    c.title("P R O J E C T  M A P","Everything I build, and how it connects",
            "Size is stars. Lines join projects that share a language or topics.",c.green)
    items=data["map"]
    trajectories=[]
    for i,(x,y) in enumerate(occupy(items)):
        phase=i*2.399963
        trajectories.append([(x+9*math.sin(t*math.tau/FRAMES+phase)+2*math.sin(t*math.tau*2/FRAMES+phase),
                              y+7*math.cos(t*math.tau/FRAMES+phase)) for t in range(FRAMES+1)])

    def animate(name,prop,values):
        frames="".join(f"{i*100/FRAMES:g}%{{{prop}:{value}}}" for i,value in enumerate(values))
        c.add(f"<style>@keyframes {name}{{{frames}}}</style>")

    def edge(name,start,end,color,kind,index,signal=False):
        coordinates=[]
        paths=[]
        for (x,y),(a,b) in zip(start,end):
            distance=math.hypot(a-x,b-y) or 1
            bend=(1 if index%2 else -1)*(14+distance*.11)
            u=(x+a)/2-(b-y)*bend/distance
            v=(y+b)/2+(a-x)*bend/distance
            coordinates.append(((x,y),(u,v),(a,b)))
            paths.append(f"M{x:.1f} {y:.1f}Q{u:.1f} {v:.1f} {a:.1f} {b:.1f}")
        animate(name,"d",[f"path('{p}')" for p in paths])
        attrs=f'class="network-motion" style="--track:{name}" opacity="{.25 if kind=="ownership" else .65 if kind=="language" else .42}"'
        c.path(paths[0],color,1 if kind=="ownership" else 1.45,attrs)
        if signal:
            tag=name+"Packet"
            frames=[]
            sample=[]
            for i,(a,b,z) in enumerate(coordinates):
                t=(i/FRAMES*2+(index%8)/8)%1
                x,y=((1-t)**2*u+2*(1-t)*t*v+t*t*w for u,v,w in zip(a,b,z))
                opacity=max(0,min(1,(t-.065)*10,(.935-t)*10))
                sample.append((x,y))
                frames.append(f"{i*100/FRAMES:g}%{{transform:translate({x:.1f}px,{y:.1f}px);opacity:{opacity:g}}}")
            x,y=sample[0]
            c.add(f'<style>@keyframes {tag}{{{"".join(frames)}}}</style>',
                  f'<g class="network-motion" style="--track:{tag};transform:translate({x:.1f}px,{y:.1f}px)">')
            c.circle(0,0,2.3,color)
            c.add("</g>")

    c.add(f'<style>.network-motion{{animation:var(--track) {PERIOD}s linear infinite}}'
          '@media(prefers-reduced-motion:reduce){.network-motion{animation:none}}</style>')
    packets=0
    for i,repo in enumerate(items):
        edge(f"ownership{i}",[CENTER]*(FRAMES+1),trajectories[i],c.wire,"ownership",i)
        topics=meaningful_topics(repo["topics"])
        related=[]
        for j,other in enumerate(items[:i]):
            shared=topics & meaningful_topics(other["topics"])
            same=bool(repo["language"] and repo["language"]==other["language"])
            if shared or same:
                related.append((same,len(shared),j))
        for same,_,j in sorted(related,reverse=True)[:3]:
            color=c.paint(repo["language"]) if same else "#799594"
            signal=packets<12 and (i%2==0 or same)
            edge(f"edge{i}n{j}",trajectories[i],trajectories[j],color,"language" if same else "topic",
                 i*10+j,signal=signal)
            packets+=signal
    c.avatar_at(*CENTER,40,c.wire)
    for i,repo in enumerate(items):
        track=f"node{i}"
        animate(track,"transform",[f"translate({x:.1f}px,{y:.1f}px)" for x,y in trajectories[i]])
        x,y=trajectories[i][0]
        color=c.paint(repo["language"])
        radius=12+min(8,math.sqrt(repo["stars"]))
        c.add(f'<g data-map-node="{i}" class="network-motion" style="--track:{track};transform:translate({x:.1f}px,{y:.1f}px)">')
        c.circle(0,0,radius+7,color,extra='class="pulse" opacity=".15" style="--duration:6s;fill-opacity:.24"')
        c.circle(0,0,radius,color)
        c.text(0,radius+20,repo["name"],14,anchor="middle",fit=156,weight=700,outline=True)
        c.text(0,radius+36,f'★ {repo["stars"]:,}',11,c.muted,"middle",True,fit=145,outline=True)
        c.add("</g>")
    x=34
    languages=list(dict.fromkeys(r["language"] for r in items))
    for language in languages:
        label=language or "Unclassified"
        c.circle(x,617,4.5,c.paint(language))
        c.text(x+11,621,label,11,c.muted,fit=69)
        x+=min(90,len(label)*7+29)
    c.text(1006,621,f'{len(items)} newest repositories',11,c.muted,"end",True)


# Large inventories retain a full language atlas after an avatar-centred featured graph.
# Shared language is a bounded, visible edge; all cluster hubs share the profile spine.

# Featured nodes preserve the readable network grammar on the much larger inventory.
# Every featured node comes from the verified map selection, never from a sample fixture.
FEATURE_SLOTS = ((300,166),(720,170),(126,314),(906,320),(198,480),(668,478),
                 (505,152),(876,201),(319,325),(704,327),(398,480),(843,490),
                 (182,625),(392,615),(630,625),(855,615))
FEATURE_HEIGHT = 766

def featured(items):
    # Stars lead; creation date and unique repository ID make ties deterministic.
    return sorted(items,key=lambda r:(r.get("stars",0),r.get("createdAt",""),r["id"]),reverse=True)[:len(FEATURE_SLOTS)]

def featured_radius(stars):
    return 14 if stars == 0 else min(44,30+10*math.log2(stars+1))

def language_badge(c,x,y,language,radius):
    # Use the same authentic bundled paths as Canvas.badge, but sized for this map.
    paint=c.paint(language)
    ink="#15191c" if luminance(rgb(paint)) > .28 else "#ffffff"
    c.circle(x,y,radius,paint)
    name=(language or "").casefold()
    slug=ALIASES.get(name,name if re.fullmatch("[a-z0-9]+",name) else "")
    icon=c.icons.get(slug)
    if icon:
        scale=radius*1.13/24
        # One local definition per language keeps hundreds of genuine marks small.
        if not hasattr(c,"map_icon_ids"):
            c.map_icon_ids=set()
        mark="map-icon-"+slug
        if mark not in c.map_icon_ids:
            c.add(f'<defs><g id="{mark}"><path d="{icon}"/></g></defs>')
            c.map_icon_ids.add(mark)
        c.add(f'<use href="#{mark}" fill="{ink}" transform="translate({x-12*scale:.1f} {y-12*scale:.1f}) scale({scale:.3f})"/>')
    else:
        c.text(x,y+4,(language or "—").split()[0][:4].upper(),min(13,max(8,int(radius*.62))),
               ink,"middle",True,fit=radius*1.55,weight=700)

def draw_featured(c,snapshot,data):
    c.title("P R O J E C T  M A P","Everything I build, and how it connects",
            "Size is stars. Lines join projects that share a language or meaningful topics.",c.green)
    items=featured(data["map"])
    positions=FEATURE_SLOTS[:len(items)]
    center=(520,326)
    # Preserve a muted ownership spine without implying technical similarity.
    for i,(x,y) in enumerate(positions):
        bend=9 if i%2 else -9
        c.path(f"M{center[0]} {center[1]} Q{(x+center[0])/2+bend:.1f} {(y+center[1])/2:.1f} {x} {y}",
               c.wire,1.1,'stroke-opacity=".44"')
    packets=0
    for i,repo in enumerate(items):
        x,y=positions[i]
        topics=meaningful_topics(repo.get("topics",[]))
        related=[]
        for j,other in enumerate(items[:i]):
            same=bool(repo["language"] and repo["language"]==other["language"])
            shared=topics & meaningful_topics(other.get("topics",[]))
            if same or shared:
                related.append((same,len(shared),j))
        for same,_,j in sorted(related,reverse=True)[:3]:
            a,b=positions[j]
            distance=math.hypot(a-x,b-y) or 1
            bend=(1 if (i+j)%2 else -1)*(10+distance*.055)
            u=(x+a)/2-(b-y)*bend/distance
            v=(y+b)/2+(a-x)*bend/distance
            route=f"M{x} {y} Q{u:.1f} {v:.1f} {a} {b}"
            color=c.paint(repo["language"]) if same else c.color(repo["language"])
            c.path(route,color,1.7 if same else 1.25,'stroke-opacity=".48"' if same else 'stroke-opacity=".30"')
            if packets<8 and (i+j)%3==0:
                c.signal(route,color,5+i%3,-j*.5,2.8)
                packets+=1
    c.avatar_at(*center,43,c.blue)
    c.text(center[0],center[1]+65,"@"+snapshot["username"],13,c.ink,"middle",weight=700,outline=True)
    for i,(repo,(x,y)) in enumerate(zip(items,positions)):
        radius=featured_radius(repo["stars"])
        color=c.paint(repo["language"])
        c.add(f'<g data-featured-repo="{repo["id"]}"><title>{escape(repo["name"])} · {escape(repo["language"] or "Unclassified")} · {repo["stars"]:,} stars</title>')
        c.circle(x,y,radius+7,color,extra='fill-opacity=".16"')
        language_badge(c,x,y,repo["language"],radius)
        # Full name remains accessible in title and in the complete atlas below.
        label=repo["name"]
        c.label(x,y+radius+19,label,max_chars=24,size=14,anchor="middle",fit=176,weight=700,outline=True)
        c.text(x,y+radius+35,f'★ {repo["stars"]:,}',11,c.muted,"middle",True,outline=True)
        c.add("</g>")
    c.path("M34 712H1006",c.wire,1,'stroke-opacity=".45"')
    c.text(34,733,f'{len(items)} featured repositories · starred first, then newest',11,c.muted)
    c.text(1006,733,f'{len(data["map"]):,} repositories in the complete atlas below',11,c.muted,"end")
    c.text(34,751,"Muted spokes: account ownership · colored links: shared language or topics",11,c.muted)

# Full atlas: each panel is an actual connected network; no tiny grid or
# arbitrary label omission. The featured overview is deliberately repeated
# only as a navigation preview; each actual map node occurs exactly once.
PANEL_CAPACITY=24
PANEL_HEIGHT=579
ATLAS_HEADER=91
PANEL_SLOTS=tuple((x+((r%2)*14-7 if col not in (0,4) else 0),
                   55+r*103+((col%2)*5-2))
                  for r in range(5) for col,x in enumerate((115,313,520,727,925))
                  if (r,col)!=(2,2))

def atlas_items(data):
    return sorted(data["map"],key=lambda r:((r["language"] or "").casefold(),
                  -r["stars"],r["name"].casefold(),r["id"]))

def height(data):
    if len(data["map"])<=10:
        return 650
    return FEATURE_HEIGHT+ATLAS_HEADER+PANEL_HEIGHT*math.ceil(len(data["map"])/PANEL_CAPACITY)+25

def panel_radius(stars):
    return min(28,14+8*math.log2(1+stars))

def draw_panel(c,snapshot,items,start,number,total,y):
    center=(520,y+261)
    positions=[(x,y+dy) for x,dy in PANEL_SLOTS[:len(items)]]
    # A panel boundary is a faint frame; it does not encode a fake relationship.
    c.add(f'<rect x="21" y="{y-25}" width="998" height="{PANEL_HEIGHT-10}" rx="14" fill="none" stroke="{c.wire}" stroke-opacity=".32"/>')
    c.text(40,y-4,f"NETWORK {number:02d} / {total:02d}",11,c.green,mono=True,weight=700)
    c.text(998,y-4,f"{start+1:,}–{start+len(items):,} · {len(items)} repositories",11,c.muted,"end",True)
    for i,(x,py) in enumerate(positions):
        c.path(f"M{center[0]} {center[1]} Q{(x+center[0])/2:.1f} {(py+center[1])/2+(7 if i%2 else -7):.1f} {x} {py}",
               c.wire,.9,'stroke-opacity=".28"')
    packets=0
    for i,repo in enumerate(items):
        x,py=positions[i]
        topics=meaningful_topics(repo.get("topics",[]))
        related=[]
        for j,other in enumerate(items[:i]):
            same=bool(repo["language"] and repo["language"]==other["language"])
            shared=topics & meaningful_topics(other.get("topics",[]))
            if same or shared:
                a,b=positions[j]
                distance=math.hypot(a-x,b-py)
                related.append((same,len(shared),-distance,j))
        for same,_,_,j in sorted(related,reverse=True)[:2]:
            a,b=positions[j]
            distance=math.hypot(a-x,b-py) or 1
            bend=(12 if (i+j)%2 else -12)
            u=(x+a)/2-(b-py)*bend/distance
            v=(py+b)/2+(a-x)*bend/distance
            route=f"M{x} {py} Q{u:.1f} {v:.1f} {a} {b}"
            color=c.paint(repo["language"]) if same else c.color(repo["language"])
            c.path(route,color,1.2 if same else .85,'stroke-opacity=".40"' if same else 'stroke-opacity=".25"')
            if packets<2 and (i+j)%8==0:
                c.signal(route,color,6+i%4,-j*.4,2.1)
                packets+=1
    c.avatar_at(*center,24,c.blue)
    c.text(center[0],center[1]+43,"@"+snapshot["username"],10,c.muted,"middle",outline=True)
    for j,(repo,(x,py)) in enumerate(zip(items,positions)):
        radius=panel_radius(repo["stars"])
        color=c.paint(repo["language"])
        c.add(f'<g data-map-node="{start+j}"><title>{escape(repo["name"])} · {escape(repo["language"] or "Unclassified")} · {repo["stars"]:,} stars</title>')
        c.circle(x,py,radius+5,color,extra='fill-opacity=".12"')
        language_badge(c,x,py,repo["language"],radius)
        c.label(x,py+radius+17,repo["name"],max_chars=26,size=12,anchor="middle",fit=176,weight=700,outline=True)
        c.text(x,py+radius+31,f'★ {repo["stars"]:,}',10,c.muted,"middle",True,outline=True)
        c.add("</g>")

def draw(c,snapshot,data):
    if len(data["map"])<=10:
        return draw_reference(c,snapshot,data)
    draw_featured(c,snapshot,data)
    c.text(34,FEATURE_HEIGHT+27,"COMPLETE REPOSITORY NETWORK",11,c.green,mono=True,weight=700)
    c.text(34,FEATURE_HEIGHT+54,"Explore every repository",25,weight=700)
    c.text(34,FEATURE_HEIGHT+74,"Full names appear in the linked inventory; the network keeps labels readable.",12,c.muted)
    items=atlas_items(data)
    total=math.ceil(len(items)/PANEL_CAPACITY)
    for number,start in enumerate(range(0,len(items),PANEL_CAPACITY),1):
        y=FEATURE_HEIGHT+ATLAS_HEADER+(number-1)*PANEL_HEIGHT+24
        draw_panel(c,snapshot,items[start:start+PANEL_CAPACITY],start,number,total,y)
    c.text(1005,c.height-10,f'{len(items):,} repositories · {total} networks · snapshot inventory',11,c.muted,"end",True)
