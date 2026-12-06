"""The reference elliptical galaxy with attached, horizontal repository labels."""
from collections import defaultdict
import math

from .canvas import point

PERIOD = 110
FRAMES = 60
CENTER = (675,257)


def arm_position(base,radius,phase=0):
    return point(*CENTER,1.12*radius,.65*radius,base+.012*radius+phase)


def tracks(c,name,values,property_name):
    frames="".join(f"{i*100/(len(values)-1):.4f}%{{{property_name}:{value}}}" for i,value in enumerate(values))
    c.add(f"<style>@keyframes {name}{{{frames}}}</style>")


def label_positions(objects):
    """Keep a stable vertical order so interpolated labels cannot cross."""
    widths=[min(164,len(repo["name"]+f' ★ {repo["stars"]:,}')*6.35) for repo,_,_,_ in objects]
    reference=math.tau*5/PERIOD
    order=sorted(range(len(objects)), key=lambda i: arm_position(objects[i][3],objects[i][2],reference)[1])
    history=[[] for _ in objects]
    gap=19
    for frame in range(FRAMES):
        phase=frame*math.tau/FRAMES
        stars=[arm_position(angle,radius,phase) for _,_,radius,angle in objects]
        # Least-squares projection onto the ordered lanes. A pooled block shares
        # one adjusted baseline; the 19-unit per-label gap survives interpolation.
        blocks=[]
        for rank,index in enumerate(order):
            y=stars[index][1]-17-rank*gap
            blocks.append([rank,rank+1,y,1])
            while len(blocks)>1 and blocks[-2][2]/blocks[-2][3]>blocks[-1][2]/blocks[-1][3]:
                a,b=blocks[-2:]
                blocks[-2:]=[[a[0],b[1],a[2]+b[2],a[3]+b[3]]]
        y_values={}
        for start,end,total,count in blocks:
            base=max(113,min(450-(len(order)-1)*gap,total/count))
            for rank in range(start,end):
                y_values[order[rank]]=base+rank*gap
        for i,(x,y) in enumerate(stars):
            half=widths[i]/2
            ay=y_values[i]
            lo,hi=283+half,1023-half
            # Evaluate intervals around actual stars rather than moving labels to
            # fixed side rails. The outlined text remains horizontal.
            forbidden=[(sx-half-9,sx+half+9) for sx,sy in stars if ay-19<sy<ay+8]
            ideal=max(lo,min(hi,x))
            choices=[ideal,lo,hi]+[edge for span in forbidden for edge in span if lo<=edge<=hi]
            ax=min((q for q in choices if not any(a<q<b for a,b in forbidden)),
                   key=lambda q:abs(x-q),default=ideal)
            history[i].append((ax-x,ay-y))
    return [series+[series[0]] for series in history]



def draw(c,snapshot,data):
    c.stars(85)
    groups=defaultdict(list)
    for repo in data["galaxy"]:
        groups[repo["language"]].append(repo)
    languages=sorted(groups,key=lambda name:(-len(groups[name]),name or ""))
    c.title("R E P O  G A L A X Y","@"+snapshot["username"],
            f'{data["stars"]:,} stars · {data["count"]} public repositories'
            if data["count"]==snapshot["publicRepositoryCount"] else
            f'{data["stars"]:,} stars · {data["count"]} eligible public repositories')
    c.text(34,119,"Each named star is a recent repository.",13,c.muted)
    c.text(34,237,"A R M S",11,c.muted,mono=True)
    c.add('<defs><radialGradient id="nucleus"><stop stop-color="#938bea" stop-opacity=".61"/><stop offset="1" stop-color="#7270b8" stop-opacity="0"/></radialGradient></defs>')
    c.add('<ellipse cx="675" cy="257" rx="120" ry="80" fill="url(#nucleus)"/>')
    c.circle(*CENTER,5,"#e9e8ff" if c.theme=="dark" else "#826ac5")
    objects=[]
    for i,language in enumerate(languages):
        repos=groups[language]
        color=c.paint(language)
        base=i*math.tau/len(languages)
        legend_y=267+i*22 if len(languages)>7 else 267+i*27
        c.circle(40,legend_y,5,color)
        c.text(55,legend_y+4,language or "Unclassified",14,fit=135,weight=700)
        c.text(225,legend_y+4,f"{len(repos)} repos",11,c.muted,"end",True)
        for j,repo in enumerate(repos):
            objects.append((repo,color,65+(j+1)*164/(len(repos)+1),base))
    c.add('<g transform="translate(675 257) scale(1.12 .65)"><g class="spin" style="--origin:0px 0px;--duration:110s">')
    for i,language in enumerate(languages):
        base=i*math.tau/len(languages)
        for j in range(67):
            radius=20+j*3.25+math.sin(j*13.1)*8
            x,y=point(0,0,radius,radius,base+.012*radius+math.sin(j*11.4)*.07)
            c.circle(x,y,1.8 if j%15==0 else 1.1,c.paint(language),extra=f'opacity="{.18+j%7*.06:.2f}"')
    c.add("</g></g>")
    c.add(f'<style>.galaxy-motion{{animation:var(--track) {PERIOD}s linear infinite}}@media(prefers-reduced-motion:reduce){{.galaxy-motion{{animation:none}}}}</style>')
    for i,((repo,color,radius,angle),labels) in enumerate(zip(objects,label_positions(objects))):
        star=[arm_position(angle,radius,math.tau*p/FRAMES) for p in range(FRAMES+1)]
        x,y=star[0]
        track=f"g{i}"
        tracks(c,track,[f"translate({a:.1f}px,{b:.1f}px)" for a,b in star],"transform")
        dx,dy=labels[0]
        label=f"l{i}"
        tracks(c,label,[f"translate({a:.1f}px,{b:.1f}px)" for a,b in labels],"transform")
        leader=f"e{i}"
        paths=[f"M0 0L{a:.1f} {b+4 if b<0 else b-10:.1f}" for a,b in labels]
        tracks(c,leader,[f"path('{p}')" for p in paths],"d")
        c.add(f'<g data-galaxy-star="{i}" data-radius="{radius:.5f}" data-angle="{angle:.7f}" class="galaxy-motion" style="--track:{track};transform:translate({x:.1f}px,{y:.1f}px)">')
        size=5+min(8,math.sqrt(repo["stars"]))
        c.circle(0,0,size+6,color,extra='opacity=".15"')
        c.circle(0,0,size,color)
        c.circle(0,0,2,c.ink)
        c.path(paths[0],color,.8,f'class="galaxy-motion" style="--track:{leader}" opacity=".63"')
        c.add(f'<g class="galaxy-motion" style="--track:{label};transform:translate({dx:.1f}px,{dy:.1f}px)">')
        c.text(0,0,f'{repo["name"]} ★ {repo["stars"]:,}',12,anchor="middle",fit=164,weight=700,outline=True)
        c.add("</g></g>")
    c.text(1006,467,f'{len(data["galaxy"])} newest repositories shown',10,c.muted,"end",True)
