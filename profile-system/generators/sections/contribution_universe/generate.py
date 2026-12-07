"""E11: original artwork stays intact; five self-contained animated contribution worlds."""
from collections import Counter
from datetime import date, timedelta
from pathlib import Path
from tempfile import TemporaryDirectory
import json
import math
import sys

SYSTEM=Path(__file__).resolve().parents[3]
ROOT=SYSTEM.parent
sys.path.insert(0,str(SYSTEM))
from generators.core.svg.builder import load_config,write_asset
from generators.sections.language_analytics.generate import Card as BaseCard
from generators.sections.contribution_universe import readme
from validation.checks.validate_svg import validate_svg

PUBLIC="data/public/contribution-universe.json"
PALETTE={"dark":{"blue":"#6ba8ee","green":"#68d391","gold":"#e9c46a","purple":"#bb9af7"},
         "light":{"blue":"#2867b1","green":"#23864c","gold":"#9b6c14","purple":"#8050bb"}}
TITLES={"garden":"Contribution Garden","mosaic":"Contribution Mosaic","lighthouse":"Contribution Lighthouse","river":"Contribution River","fireflies":"Contribution Fireflies","divider":"Animated divider"}
def encode(value):return (json.dumps(value,ensure_ascii=False,indent=2,allow_nan=False)+"\n").encode()
def fmt(n):return f"{n:,}"
def tier(n):return "grid" if n==0 else "green" if n<5 else "blue" if n<100 else "cyan" if n<500 else "gold"
def derive(insights):
    record=insights.get("supplemental",{}).get("daily",{})
    data=record.get("data")
    result={"version":1,"username":insights.get("username","brajesh31-dev"),"status":"unavailable","source":"GitHub GraphQL daily contribution calendar via E10","lastSuccessfulAt":record.get("lastSuccessfulAt"),"from":None,"to":None,"total":None,"activeDays":None,"daily":[]}
    if data is None:return result
    rows=data["daily"];start=date.fromisoformat(data["from"]);end=date.fromisoformat(data["to"])
    if not 1<=len(rows)<=366 or len(rows)!=(end-start).days+1:raise ValueError("Incomplete daily calendar")
    for i,row in enumerate(rows):
        if row["date"]!=(start+timedelta(days=i)).isoformat() or type(row["count"]) is not int or row["count"]<0:raise ValueError("Invalid daily contribution row")
    total=sum(r["count"] for r in rows)
    if total!=data["total"] or sum(r["count"]>0 for r in rows)!=data["activeDays"]:raise ValueError("Daily totals do not reconcile")
    result.update(status="current" if record.get("status")=="current" else "cached",**{"from":str(start),"to":str(end),"total":total,"activeDays":data["activeDays"],"daily":rows})
    return result
def calendar_year_rows(rows):
    """Only the calendar year of the newest verified observation; no old-year plants or lights."""
    if not rows:return []
    year=date.fromisoformat(rows[-1]["date"]).year
    return [r for r in rows if date.fromisoformat(r["date"]).year==year]
def group_active(rows):
    """All active days are represented, at most 24 groups, with explicit date ranges."""
    active=[r for r in rows if r["count"]]
    if not active:return []
    chunk=1 if len(active)<=24 else math.ceil(len(active)/24)
    groups=[]
    for i in range(0,len(active),chunk):
        subset=active[i:i+chunk]
        groups.append({"from":subset[0]["date"],"to":subset[-1]["date"],"count":sum(r["count"] for r in subset),"days":len(subset)})
    return groups
def short(s):return s[5:].replace("-","/")
def label(g):return short(g["from"]) if g["from"]==g["to"] else short(g["from"])+"–"+short(g["to"])
def smooth(points):
    p=f"M{points[0][0]:.3f} {points[0][1]:.3f}"
    for (ax,ay),(bx,by) in zip(points,points[1:]):
        m=(ax+bx)/2;p+=f"C{m:.3f} {ay:.3f} {m:.3f} {by:.3f} {bx:.3f} {by:.3f}"
    return p
def source_label(d):return ("Cached" if d["status"]=="cached" else "Snapshot" if d["status"]=="current" else "Unavailable")+(" · "+d["lastSuccessfulAt"][:10] if d["lastSuccessfulAt"] else "")
class Card(BaseCard):
    def __init__(self,h,title,desc,theme):
        super().__init__(1040,h,title,desc,theme,{})
        self.p={**self.p,**PALETTE[theme]}
    def foot(self,y,left,right):
        self.line(f"M28 {y}H1012");self.t(28,y+22,left,10,"muted",mono=True,maxw=520);self.t(1012,y+22,right,11,"muted",anchor="end",maxw=440)
    def fillpath(self,d,color,opacity=1,extra=""):
        self.add(f'<path d="{d}" fill="{self.c(color)}" fill-opacity="{opacity}" {extra}/>')
    def motion(self,name,frames):
        self.css.append(f"@keyframes {name}{{{frames}}}")
    def legend(self,x,y):
        for i,(label,color) in enumerate(zip(("0","1–4","5–99","100–499","500+"),("grid","green","blue","cyan","gold"))):
            self.rect(x+i*92,y-10,11,11,color,2);self.t(x+16+i*92,y,label,10,"muted")
def cards(d,theme):
    rows=d["daily"];total=d["total"];n=d["activeDays"];peak=max(rows,key=lambda r:r["count"]) if rows else None;maximum=peak["count"] if peak else 0
    year_rows=calendar_year_rows(rows);groups=group_active(year_rows)
    year=year_rows[-1]["date"][:4] if year_rows else "Current year"
    year_total=sum(r["count"] for r in year_rows);year_n=sum(r["count"]>0 for r in year_rows)
    peak_group=max((g["count"] for g in groups),default=1)
    def C(key,num,h,eyebrow,subtitle):
        c=Card(h,TITLES[key],subtitle,theme);c.head(f"{eyebrow} / {num:02}",TITLES[key],subtitle,29);return c
    def unavailable(key,num,eyebrow,h,subtitle):
        c=C(key,num,h,eyebrow,subtitle);c.rect(28,120,984,h-195,"surface",6,opacity=.55);c.t(520,h/2,"Contribution calendar unavailable" if not rows else "No recorded contributions in this window",20,"muted",650,"middle");c.foot(h-37,"GITHUB CONTRIBUTION CALENDAR",source_label(d));return c
    def log(v):return math.log1p(v)/math.log1p(peak_group)
    numrows=max(1,math.ceil(len(groups)/12));extra=(numrows-1)*244
    c=C("garden",1,445+extra,"CONTRIBUTION BIOME",f"{year} · {year_n} active dates · {len(groups)} living plants" if year_rows else "Current calendar year · recorded active dates")
    if not groups:yield "garden",unavailable("garden",1,"CONTRIBUTION BIOME",445,f"{year} · plants reflect recorded activity")
    else:
        c.motion("sway","0%,100%{transform:rotate(-2.6deg)}50%{transform:rotate(2.6deg)}")
        c.motion("pollen","0%{transform:translate(0,0);opacity:0}25%{opacity:.65}50%{transform:translate(460px,-35px)}75%{opacity:.5}100%{transform:translate(920px,0);opacity:0}")
        for ri in range(numrows):
            off=ri*244;base=310+off
            c.rect(28,120+off,984,244,"surface",6,opacity=.65)
            c.fillpath(f"M28 {306+off}Q155 {284+off} 260 {306+off}T520 {302+off}T780 {300+off}T1012 {304+off}V{364+off}H28Z","green",.13)
            for i in range(60):
                x=33+i*16.2;c.line(f"M{x} {base}l-3 -6m3 6l4 -10","green",1,'opacity=".25"')
            subset=groups[ri*12:(ri+1)*12]
            for i,g in enumerate(subset):
                x=67+i*82.3 if len(subset)==12 else 67+i*906/max(1,len(subset)-1) if len(subset)>1 else 520
                v=g["count"];h=28+log(v)*144;y=base-h;r=6+log(v)*14;col=tier(v)
                c.add(f'<g class="motion" style="transform-origin:{x}px {base}px;animation:sway 4s ease-in-out {-i*.31}s infinite">')
                c.line(f"M{x} {base}Q{x-6} {y+h*.5} {x} {y}","green",2.5)
                for k in range(1,5):
                    yy=base-h*k/5;direction=-1 if k%2 else 1;l=7+h*.07
                    c.fillpath(f"M{x} {yy}Q{x+direction*l} {yy-l} {x+direction*l*1.6} {yy-l*.35}Q{x+direction*l*.6} {yy+5} {x} {yy}Z","green",.78)
                c.circ(x,y,r*1.65,col,extra='opacity=".07"')
                for j in range(5):
                    ang=j*2*math.pi/5;c.circ(x+math.cos(ang)*r*.65,y+math.sin(ang)*r*.65,r*.52,col,extra='opacity=".88"')
                c.circ(x,y,r*.32,"gold");c.add(f"<title>{g['from']} to {g['to']}: {v} contributions, {g['days']} active dates</title></g>")
                c.t(x,base+21,fmt(v),12,col,750,"middle");c.t(x,base+41,label(g),9.5,"muted",anchor="middle",maxw=80)
            for i in range(10):c.circ(60,190+off+(i%3)*20,1.7,"gold",extra=f'class="motion" opacity=".35" style="animation:pollen 7s linear {-i*.7}s infinite"')
        c.t(28,393+extra,f"{len(groups)} growing plants",24,"green",750);c.t(1012,392+extra,"Logarithmic plant height and flower size",12,"muted",anchor="end")
        c.foot(408+extra,"DAILY GARDEN"+(" · GROUPED ACTIVE DATES" if year_n>24 else ""),f"{year} · {fmt(year_total)} contributions · {source_label(d)}");yield "garden",c
    # Mosaic: actual date positions, discrete scanner with synchronised date/count readout.
    if not rows:yield "mosaic",unavailable("mosaic",2,"HEXAGONAL CALENDAR",370,"One hexagonal tile for every recorded date")
    else:
        c=C("mosaic",2,370,"HEXAGONAL CALENDAR","One hexagonal tile for every recorded date")
        pos=[];L=len(rows)
        for i,row in enumerate(rows):
            col=i//7;rr=i%7;x=36+col*18.35;y=145+rr*25.5+(col%2)*5;r=10.4;v=row["count"]
            pts=" ".join(f"{x+r*math.cos(j*math.pi/3):.3f},{y+r*math.sin(j*math.pi/3):.3f}" for j in range(6))
            c.add(f'<polygon points="{pts}" fill="{c.c(tier(v))}" opacity="{1 if v else .62}" stroke="{c.c("panel")}" stroke-width=".7"><title>{row["date"]}: {v} contributions</title></polygon>')
            pos.append((x,y))
            if v==maximum and v:c.circ(x,y,2.6,"panel")
        x0,y0=pos[0]
        frames="".join(f"{i/L*100:.8f}%{{transform:translate({x-x0:.3f}px,{y-y0:.3f}px)}}" for i,(x,y) in enumerate(pos))
        frames+=f"100%{{transform:translate({pos[-1][0]-x0:.3f}px,{pos[-1][1]-y0:.3f}px)}}"
        c.motion("scan",frames);c.motion("read",f"0%{{opacity:1}}{100/L:.8f}%{{opacity:0}}100%{{opacity:0}}")
        c.circ(x0,y0,12,"none","cyan",1.7,extra='class="motion" style="animation:scan 36s steps(1,end) infinite"')
        c.legend(36,329)
        for i,row in enumerate(rows):
            delay=0 if i==0 else -(L-i)*36/L
            c.add(f'<g class="motion" opacity="{1 if i==0 else 0}" style="animation:read 36s steps(1,end) {delay:.8f}s infinite">')
            c.t(1010,329,f'{row["date"]} · {fmt(row["count"])} contributions',12,"cyan",650,"end");c.add("</g>")
        c.foot(336,"CHRONOLOGICAL WEEK COLUMNS",f"{L} dates · {n} active · {source_label(d)}");yield "mosaic",c
    # Lighthouse with animated beam and stars.
    if not maximum:yield "lighthouse",unavailable("lighthouse",3,"PEAK-DAY BEACON",420,"Highest recorded daily contribution count")
    else:
        c=C("lighthouse",3,420,"PEAK-DAY BEACON","Illuminating the highest recorded contribution day")
        c.defs.extend(['<radialGradient id="lamp"><stop stop-color="#fff6b2" stop-opacity=".85"/><stop offset=".35" stop-color="#e9c46a" stop-opacity=".35"/><stop offset="1" stop-color="#e9c46a" stop-opacity="0"/></radialGradient>','<linearGradient id="beam"><stop stop-color="#e9c46a" stop-opacity=".5"/><stop offset="1" stop-color="#e9c46a" stop-opacity="0"/></linearGradient>'])
        c.clip("scene",28,120,604,250);c.rect(28,120,604,250,"surface",6,opacity=.75)
        c.motion("twinkle","0%,100%{opacity:.25}50%{opacity:.85}");c.motion("beam","0%,100%{transform:scaleX(1)}50%{transform:scaleX(-1)}")
        c.add('<g clip-path="url(#scene)">')
        for i in range(33):c.circ(36+i*91%584,130+i*37%115,1.4,"muted",extra=f'class="motion" style="animation:twinkle 3s ease-in-out {-i*.13}s infinite"')
        c.add('<g class="motion" style="transform-origin:325px 184px;animation:beam 9s ease-in-out infinite"><path d="M325 184L631 131L631 239Z" fill="url(#beam)"/><path d="M325 184L19 131L19 239Z" fill="#e9c46a" opacity=".1"/></g>')
        c.fillpath("M282 342L298 200H352L368 342Z","blue",.9);c.fillpath("M293 245H357L362 275H288Z","fg",.85);c.fillpath("M288 200L325 156L362 200Z","cyan")
        c.rect(301,176,48,24,"surface",3,"gold");c.add('<circle cx="325" cy="186" r="45" fill="url(#lamp)"/>');c.circ(325,186,6,"#ffe3a2");c.fillpath("M230 342H420L445 360H205Z","grid")
        for i in range(5):c.line(f"M40 {331+i*6}q40 -6 80 0t80 0M440 {331+i*6}q40 -6 80 0t80 0","cyan",1.5,extra=f'class="motion" style="animation:twinkle 4s ease-in-out {-i*.6}s infinite"')
        c.add("</g>")
        c.t(665,153,"PEAK DAY",12,"muted",mono=True);c.t(665,226,fmt(maximum),67,"gold",750,maxw=330)
        c.t(665,258,date.fromisoformat(peak["date"]).strftime("%B %d, %Y"),22,weight=700,maxw=330);c.t(665,282,f"{maximum/total*100:.1f}% of the recorded total",13,"muted")
        c.rect(665,304,326,10,"grid",3);c.rect(665,304,326*maximum/total,10,"gold",3);c.t(665,341,"Highest daily count in this calendar",12,"muted")
        c.foot(384,"MAXIMUM DAILY CONTRIBUTIONS",source_label(d));yield "lighthouse",c
    # River geometry and particles follow the same smooth cubic centerline.
    if not rows:yield "river",unavailable("river",4,"CONTRIBUTION WATERWAY",425,"Recorded daily activity")
    else:
        c=C("river",4,425,"CONTRIBUTION WATERWAY","Thirty daily observations flowing through a digital landscape")
        recent=rows[-30:];den=max(1,len(recent)-1);scale=max(1,max(r["count"] for r in recent));nodes=[(45+i*950/den,236+math.sin(i*.32)*29+math.cos(i*.15)*12,3+math.sqrt(r["count"]/scale)*47,r) for i,r in enumerate(recent)]
        c.defs.append('<linearGradient id="river"><stop stop-color="#3975aa" stop-opacity=".3"/><stop offset=".75" stop-color="#50dccc" stop-opacity=".56"/><stop offset="1" stop-color="#68d391" stop-opacity=".85"/></linearGradient>')
        c.rect(28,120,984,230,"surface",6,opacity=.6)
        for i in range(12):c.line(f"M35 {133+i*18}Q260 {118+i*18} 520 {133+i*18}T1004 {133+i*18}","grid",1,'opacity=".6"')
        upper=[(x,y-w) for x,y,w,_ in nodes];lower=[(x,y+w) for x,y,w,_ in reversed(nodes)]
        top=smooth(upper);bottom=smooth(lower);tail=bottom[bottom.index("C"):] if "C" in bottom else ""
        c.add(f'<path d="{top}L{lower[0][0]} {lower[0][1]}{tail}Z" fill="url(#river)" stroke="{c.c("cyan")}" stroke-width="1.1"/>')
        center=smooth([(x,y) for x,y,_,_ in nodes]);c.line(center,"cyan",1,'stroke-dasharray="3 6" opacity=".55"')
        high=sorted(range(len(nodes)),key=lambda i:nodes[i][3]["count"],reverse=True)[:3]
        for i,(x,y,w,r) in enumerate(nodes):
            if r["count"]:c.circ(x,y,2.5,tier(r["count"]))
            if i in high and r["count"]:
                yy=145+(i%3)*21;c.line(f"M{x} {y-w}V{yy+4}","gold",1,'opacity=".65"');c.t(x-4,yy,fmt(r["count"]),12,"gold",750,"end")
        # CSS motion path: same cubic path as the waterway centerline, no script or remote resources.
        c.motion("current","0%{offset-distance:0%;opacity:0}5%{opacity:.85}95%{opacity:.85}100%{offset-distance:100%;opacity:0}")
        for i in range(36):
            c.circ(nodes[0][0],nodes[0][1],1.9,"cyan",extra=f'class="motion" opacity=".45" style="offset-path:path(\'{center}\');offset-anchor:{nodes[0][0]}px {nodes[0][1]}px;offset-rotate:0deg;animation:current 17s linear {-i*17/36:.5f}s infinite"')
        c.t(45,340,short(recent[0]["date"]),11,"muted");c.t(995,340,short(recent[-1]["date"]),11,"muted",anchor="end")
        c.t(28,382,f"{len(recent)}-day activity flow",22,"cyan",750);c.t(1012,381,"Wider waterway = higher recorded daily activity",12,"muted",anchor="end");c.foot(390,"SQUARE-ROOT WIDTH SCALE",source_label(d));yield "river",c
    # Fireflies: same date grouping as the garden; glow area changes with counts.
    if not groups:yield "fireflies",unavailable("fireflies",5,"LUMINOUS CONTRIBUTIONS",425,f"{year} · every light represents recorded active dates")
    else:
        c=C("fireflies",5,425+extra,"LUMINOUS CONTRIBUTIONS",f"{year} · {len(groups)} glowing lights representing {year_n} active dates")
        c.defs.append('<radialGradient id="fireglow"><stop stop-color="#e9c46a" stop-opacity=".75"/><stop offset=".25" stop-color="#68d391" stop-opacity=".32"/><stop offset="1" stop-color="#68d391" stop-opacity="0"/></radialGradient>')
        c.motion("fly","0%,100%{transform:translate(-6px,3px);opacity:.65}25%{transform:translate(4px,-8px);opacity:1}50%{transform:translate(9px,4px);opacity:.75}75%{transform:translate(-3px,8px);opacity:.95}")
        c.motion("spark","0%,100%{opacity:.25}50%{opacity:.75}")
        for ri in range(numrows):
            off=ri*244;c.rect(28,120+off,984,240,"surface",6,opacity=.55)
            for i in range(54):
                x=32+i*18.2;h=11+i*29%45;c.line(f"M{x} {360+off}q-2 -{h*.6} -8 -{h}M{x} {360+off}q3 -{h*.5} 8 -{h*.85}","green",1.3,'opacity=".23"')
            for i in range(18):c.circ(45+i*53,133+i*39%80+off,1.1,"muted",extra=f'class="motion" style="animation:spark 3s ease-in-out {-i*.17}s infinite"')
            subset=groups[ri*12:(ri+1)*12]
            for i,g in enumerate(subset):
                x=73+i*81.3 if len(subset)==12 else 73+i*895/max(1,len(subset)-1) if len(subset)>1 else 520
                y=226+(i%3-1)*37+off;v=g["count"];r=5+math.sqrt(v/peak_group)*23
                c.add(f'<g class="motion" style="animation:fly {5+i%3}s ease-in-out {-i*.41}s infinite"><circle cx="{x}" cy="{y}" r="{r*2.8}" fill="url(#fireglow)"/>')
                c.circ(x,y,r*.36,tier(v));c.circ(x,y,1.8,"gold");c.t(x,y+r+18,fmt(v),12,weight=700,anchor="middle")
                c.add(f"<title>{g['from']} to {g['to']}: {v} contributions, {g['days']} active dates</title></g>")
                c.t(x,348+off,label(g),9.5,"muted",anchor="middle",maxw=80)
        c.t(28,381+extra,f"{len(groups)} lights · {fmt(year_total)} contributions",21,"green",750);c.t(1012,380+extra,"Glow radius follows square-root contribution count",12,"muted",anchor="end")
        c.foot(390+extra,"LIVING CONTRIBUTION FIELD"+(" · GROUPED" if year_n>24 else ""),f"{year} · {source_label(d)}");yield "fireflies",c
    c=Card(34,TITLES["divider"],"Decorative moving cyan signals",theme);c.b=[]
    c.line("M16 17H504M536 17H1024","cyan",1.2,'opacity=".65"');c.line("M520 9L528 17L520 25L512 17Z","cyan")
    c.circ(16,17,3,"cyan",extra='class="motion" style="animation:left 3s linear infinite"');c.circ(1024,17,3,"cyan",extra='class="motion" style="animation:right 3s linear infinite"')
    c.motion("left","to{transform:translateX(488px)}");c.motion("right","to{transform:translateX(-488px)}");yield "divider",c

def docs(d,desc):
    lines=["# Contribution Universe","","Brajesh Kumar · [brajesh31-dev](https://github.com/brajesh31-dev) · previous username brajesh31","","[Daily calendar and source provenance](../../data/public/contribution-universe.json)","","Original city, achievements and fortune, Skyline, Snake, Pacman, Space Shooter, Breakout, Minesweeper and Koi retain their original assets and generators. The 3D map uses the existing animated rainbow (dark) and season (light) variants; the original green SVG remains in the repository. Gitlyy provides an independent external contribution card. The five new visuals are independent, self-contained SVGs in both themes. Refresh: shared six-hour workflow; original Koi uses its daily lifecycle.","",f"Source: {source_label(d)}. Window: {d['from']} – {d['to']}. Recorded contributions: {d['total']}. Active dates: {d['activeDays']}.","", "Garden and fireflies use only the calendar year of the latest verified daily observation (January 1 through the snapshot date), not earlier years. Other cards retain their existing reporting windows. Garden and fireflies represent each active date when at most 24 are active; larger inventories use consecutive active-date groups (up to 24 groups). Counts are conserved. River width uses the recent-window square-root count scale; particles and light beams are decorative. Missing calendars are shown as unavailable, not zero.",""]
    for k in readme.KEYS:
        if k!="divider":lines.extend((f'<a id="{k}"></a>',"## "+TITLES[k],"",desc[k],""))
    return ("\n".join(lines)+"\n").encode()
def generate():
    d=derive(load_config(SYSTEM/"data/public/github-insights.json"))
    manifest_path=SYSTEM/"ASSET_MANIFEST.json";manifest=load_config(manifest_path)
    entries=[a for a in manifest["assets"] if not a["path"].startswith(readme.FOLDER+"/")]
    outputs={};desc={}
    with TemporaryDirectory() as tmp:
        p=Path(tmp)/"visual.svg"
        for theme in ("dark","light"):
            for key,c in cards(d,theme):
                payload=c.render().encode();p.write_bytes(payload);validate_svg(p)
                if len(payload)>240000:raise ValueError(f"E11 asset too large: {key}")
                path=f"{readme.FOLDER}/{key}/{theme}/visual.svg";outputs[SYSTEM/path]=payload;desc[key]=c.title+": "+c.desc
                entries.append({"id":f"contribution-universe-{key}-{theme}","name":c.title,"path":path,"theme":theme,"enhancement":"E11","subsection":f"contribution-universe-{key}","format":"svg","generator":"generators/sections/contribution_universe/generate.py","configuration":[],"dimensions":{"width":c.w,"height":c.h},"animation":["CSS"] if c.css else [],"accessibility":["title","description","reduced-motion"],"external_runtime_dependencies":[],"status":"implemented"})
    manifest["assets"]=entries;outputs[manifest_path]=encode(manifest);outputs[SYSTEM/PUBLIC]=encode(d);outputs[SYSTEM/readme.DOC]=docs(d,desc)
    outputs[ROOT/"README.md"]=readme.replace((ROOT/"README.md").read_bytes(),readme.render(desc))
    for path,payload in outputs.items():write_asset(path,payload)
if __name__=="__main__":generate()
