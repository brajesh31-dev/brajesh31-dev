"""Pack independently drifting repository nodes with synchronized curved connections."""
import math
import re

FRAMES = 32
PERIOD = 19
CENTER = (505, 304)
IDENTITY = {"brajesh", "brajesh-kumar", "brajesh31", "brajesh31-dev"}
PROMOTIONAL = {"portfolio", "projects", "github", "github-profile", "readme", "developer",
               "resume", "showcase", "personal", "trending", "hackathon", "opensource", "open-source"}


def meaningful_topics(topics):
    normalized = {re.sub(r"[^a-z0-9+#]+", "-", value.casefold()).strip("-") for value in topics}
    return {v for v in normalized-IDENTITY-PROMOTIONAL if v and not v.startswith(("brajesh-", "portfolio-"))}


def occupy(items):
    """Choose nonoverlapping placements with distinct ownership distances."""
    candidates=[(145,176),(350,151),(610,157),(841,178),(170,285),(352,274),
                (681,283),(869,321),(145,419),(335,453),(616,429),(833,445)]
    widths=[min(159, max(52,len(r["name"])*9)) for r in items]
    ratings=[(math.dist(CENTER,p),i) for i,p in enumerate(candidates)]
    order=sorted(range(len(items)),key=lambda i:(-len(meaningful_topics(items[i]["topics"])),items[i]["id"]))
    used=[]
    positions=[None]*len(items)
    for index in order:
        choices=[]
        for distance,k in ratings:
            x,y=candidates[k]
            if any(k==cell or (abs(x-a)<(widths[index]+w)/2+23 and abs(y-b)<75) for cell,a,b,w in used):
                continue
            related=[positions[j] for j,r in enumerate(items) if positions[j] and
                     ((r["language"] and r["language"]==items[index]["language"]) or
                      meaningful_topics(r["topics"]) & meaningful_topics(items[index]["topics"]))]
            pull=sum(math.dist((x,y),p) for p in related)/max(len(related),1)
            choices.append((distance+pull*.28+(k*17)%83,k))
        _,k=min(choices)
        x,y=candidates[k]
        used.append((k,x,y,widths[index]))
        positions[index]=(x,y)
    return positions


def draw(c,snapshot,data):
    c.title("PROJECT MAP","Everything I build, and how it connects",
            "Size is stars. Lines join projects that share a language or topics.",c.green,35)
    items=data["map"]
    if not items:
        c.text(500,188,"No eligible public repositories",22,c.muted,"middle")
    paths=[]
    for i,(x,y) in enumerate(occupy(items)):
        phase=i*2.39996
        paths.append([(x+9*math.cos(t*math.tau/FRAMES+phase)+2*math.cos(t*math.tau*2/FRAMES+phase),
                       y+7*math.sin(t*math.tau/FRAMES+phase)) for t in range(FRAMES+1)])

    def animate(name,prop,values):
        frames="".join(f"{i*100/FRAMES:g}%{{{prop}:{value}}}" for i,value in enumerate(values))
        c.add(f'<style>@keyframes {name}{{{frames}}}</style>')

    def edge(name,start,end,color,kind,signal=False):
        bends=[((x+a)/2+32,(y+b)/2-26) for (x,y),(a,b) in zip(start,end)]
        coordinates=list(zip(start,bends,end))
        d=[f"M{x:.1f} {y:.1f}Q{u:.1f} {v:.1f} {a:.1f} {b:.1f}" for (x,y),(u,v),(a,b) in coordinates]
        animate(name,"d",[f"path('{p}')" for p in d])
        attrs=f'class="network-motion" style="--track:{name}" opacity="{.30 if kind=="ownership" else .69}"'
        if kind=="language":
            attrs+=' stroke-dasharray="5 6"'
        c.path(d[0],color,1.35 if kind=="ownership" else 1.8,attrs)
        if signal:
            marker=name+"Signal"
            xy=[]
            for i,(a,b,z) in enumerate(coordinates):
                t=i/FRAMES
                xy.append(tuple((1-t)**2*x+2*(1-t)*t*y+t*t*w for x,y,w in zip(a,b,z)))
            animate(marker,"transform",[f"translate({x:.1f}px,{y:.1f}px)" for x,y in xy])
            x,y=xy[0]
            c.add(f'<g class="network-motion network-signal" style="--track:{marker};transform:translate({x:.1f}px,{y:.1f}px)">')
            c.circle(0,0,3,color)
            c.add("</g>")

    c.add(f'<style>.network-motion{{animation:var(--track) {PERIOD}s linear infinite}}'
          '.network-signal{animation-name:var(--track),visibility-cycle}'
          '@media(prefers-reduced-motion:reduce){.network-motion{animation:none}}</style>')
    for i, repo in enumerate(items):
        edge(f"ownership{i}",paths[i],[CENTER]*(FRAMES+1),c.green,"ownership",i in {0,4})
        topics=meaningful_topics(repo["topics"])
        related=[]
        for j,other in enumerate(items[:i]):
            mutual=topics & meaningful_topics(other["topics"])
            same=repo["language"] and repo["language"]==other["language"]
            if mutual or same:
                related.append((bool(mutual),len(mutual),j))
        for meaningful,_,j in sorted(related,reverse=True)[:2]:
            edge(f"edge{i}n{j}",paths[i],paths[j],c.color(repo["language"]),
                 "topic" if meaningful else "language",meaningful and i%2==0)
    c.avatar_at(*CENTER,33,c.green)
    for i,repo in enumerate(items):
        track=f"node{i}"
        animate(track,"transform",[f"translate({x:.1f}px,{y:.1f}px)" for x,y in paths[i]])
        x,y=paths[i][0]
        color=c.color(repo["language"])
        c.add(f'<g class="network-motion" style="--track:{track};transform:translate({x:.1f}px,{y:.1f}px)">')
        c.circle(0,0,23,"url(#halo)",extra='class="pulse"')
        c.circle(0,0,min(15,6+math.sqrt(repo["stars"])),color)
        c.text(0,25,repo["name"],17,anchor="middle",fit=159,weight=640)
        c.text(0,43,f'★ {repo["stars"]}',14,color,"middle")
        c.add("</g>")
    c.text(37,c.height-21,"Faint · ownership     Dashed · language     Solid · technical topic",15,c.muted)

