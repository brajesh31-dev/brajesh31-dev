"""E09 Final V2. Generate six animated analytical SVGs from the shared E07 inventory."""
from collections import Counter
from datetime import datetime, timezone
from html import escape
from pathlib import Path
from tempfile import TemporaryDirectory
import argparse
import colorsys
import hashlib
import json
import math
import sys

SYSTEM = Path(__file__).resolve().parents[3]
ROOT = SYSTEM.parent
sys.path.insert(0, str(SYSTEM))
from generators.core.svg.builder import load_config, write_asset
from generators.sections.language_analytics import readme
from validation.checks.validate_svg import validate_svg

DARK=dict(bg='#0d1117',panel='#0b1420',surface='#142130',edge='#2b4053',fg='#eaf3fb',muted='#95aabd',grid='#263b4d',cyan='#50dccc',empty='#142332')
LIGHT=dict(bg='#f6f8fa',panel='#ffffff',surface='#edf3f8',edge='#c4d3e1',fg='#1b3247',muted='#536c82',grid='#d3e0eb',cyan='#007f7a',empty='#f0f4f8')
COLORS={'Python':'#438fcb','JavaScript':'#e9cd4b','TypeScript':'#528ede','HTML':'#e87652','CSS':'#b28ce3','PowerShell':'#5699ce','SCSS':'#d17fa5','C++':'#ee87a8','Shell':'#83c45e','Dockerfile':'#249bc7','CMake':'#68b4a4'}
LC={'Python':'#3474a7','JavaScript':'#b09113','TypeScript':'#2867b1','HTML':'#c05235','CSS':'#8150af','PowerShell':'#347aa8','SCSS':'#aa4d82','C++':'#bd4e79','Shell':'#478a32','Dockerfile':'#087ba1','CMake':'#308c77'}
SHORT={'Python':'Python','JavaScript':'JS','TypeScript':'TS','HTML':'HTML','CSS':'CSS','PowerShell':'PS','SCSS':'SCSS','C++':'C++','Shell':'Shell','Dockerfile':'Docker','CMake':'CMake'}
CONFIG="config/layout/language-analytics/design.json"
PUBLIC="data/public/language-analytics.json"
COLORS_FILE="config/layout/project-universe/linguist-colors.json"
GROUPS={"Web":["HTML","CSS","SCSS","Sass","Less","Vue","Svelte"],"JS / TS":["JavaScript","TypeScript"],"Python":["Python"],"Automation":["Shell","PowerShell","Batchfile","Makefile"],"Systems":["C++","C","CMake","Rust","Go","Assembly","Zig"],"Containers":["Dockerfile","Containerfile"]}
def stamp(s):
    d=datetime.fromisoformat(s.replace("Z","+00:00"))
    if d.tzinfo is None: raise ValueError("Missing repository timezone")
    return d.astimezone(timezone.utc)
def pct(n,d): return 100*n/d if d else 0
def dt(s,year=False): return stamp(s).strftime("%b %d"+(" %Y" if year else "")).replace(" 0"," ")
def trim(s,n): return s if len(s)<=n else s[:max(1,n-1)]+"…"
def format_bytes(n): return f"{n:,}" if n<10000000 else f"{n/1e6:.1f}M"
def percentage(n,d): 
    p=pct(n,d)
    return "<0.1%" if 0<p<.1 else f"{p:.1f}%" if p<1 else f"{p:.0f}%"
def ranked(counter): return sorted(counter.items(),key=lambda v:(-v[1],v[0].casefold(),v[0]))
def derive(snapshot, limit=10):
    if not isinstance(limit,int) or limit<1 or limit>10: raise ValueError("Matrix limit must be 1..10")
    if snapshot["publicRepositoryCount"]!=len(snapshot["repositories"]): raise ValueError("Incomplete repository inventory")
    repos=[]
    for r in snapshot["repositories"]:
        if r["visibility"]!="public" or r["archived"] or r["disabled"] or r["fork"]: continue
        langs=r["languages"]
        if not isinstance(langs,dict) or any(not isinstance(k,str) or type(v)!=int or v<0 for k,v in langs.items()): raise ValueError("Invalid language bytes")
        repos.append({"id":r["id"],"name":r["name"],"url":r["url"],"lang":r["language"] or "Unclassified","created":stamp(r["createdAt"]).isoformat(),"pushed":stamp(r["pushedAt"]).isoformat(),"bytes":{k:v for k,v in langs.items() if v}})
    if len({r["id"] for r in repos})!=len(repos): raise ValueError("Duplicate repositories")
    repos.sort(key=lambda r:(r["created"],r["id"]),reverse=True)
    b=Counter(); p=Counter(r["lang"] for r in repos)
    for r in repos:b.update(r["bytes"])
    dates=sorted({r["created"][:10] for r in repos})
    # Use equally spaced categorical cohorts, never invent historical language learning dates.
    if len(dates)<=3: period=lambda r:r["created"][:10]; unit="day"
    elif len({d[:7] for d in dates})<=6: period=lambda r:r["created"][:7]; unit="month"
    elif len({d[:4] for d in dates})<=6: period=lambda r:r["created"][:4]; unit="year"
    else:
        first=int(dates[0][:4]); span=max(1,math.ceil((int(dates[-1][:4])-first+1)/6))
        def period(r):
            y=first+((int(r["created"][:4])-first)//span)*span
            return f"{y}–{y+span-1}"
        unit="year range"
    cohorts=[]
    for name in sorted({period(r) for r in repos}):
        subset=[r for r in repos if period(r)==name]
        counts=Counter(k for r in subset for k in r["bytes"])
        cohorts.append({"period":name,"repositories":len(subset),"languages":dict(ranked(counts))})
    groups=dict(GROUPS)
    other=sorted(set(b)-{k for ks in groups.values() for k in ks})
    if other:groups["Other"]=other
    coverage=[{"group":k,"languages":ks,"repositories":sum(any(r["bytes"].get(l,0)>0 for l in ks) for r in repos)} for k,ks in groups.items()]
    return {"version":1,"username":snapshot["username"],"source":"project-universe.json","generatedAt":snapshot.get("lastSuccessfulRefresh",snapshot["generatedAt"]),"cached":bool(snapshot.get("cached",False)),"repositoryCount":len(repos),"totalBytes":sum(b.values()),"languages":dict(ranked(b)),"primaryLanguages":dict(ranked(p)),"cohortUnit":unit,"cohorts":cohorts,"coverage":coverage,"matrixLimit":limit,"latestRepositoryIds":[r["id"] for r in repos[:limit]],"repositories":repos}
class Card:
    def __init__(self,w,h,title,desc,theme,known):
        self.w=w; self.h=h; self.title=title; self.desc=desc; self.theme=theme; self.p=DARK if theme=='dark' else LIGHT; self.colors=COLORS if theme=='dark' else LC; self.known=known; self.b=[];self.css=[];self.defs=[]
        self.rect(1,1,w-2,h-2,'panel',9,stroke='edge')
    def c(self,k):
        if k in self.p:return self.p[k]
        if k in self.colors:return self.colors[k]
        if k=="none" or k in ("url(#shine)","url(#tile-shine)"):return k
        if len(k)==7 and k[0]=="#" and all(v in "0123456789abcdefABCDEF" for v in k[1:]):return k
        raw=self.known.get(k.casefold())
        if isinstance(raw,str) and len(raw)==7 and raw.startswith("#"):
            try:
                h,l,s=colorsys.rgb_to_hls(*(int(raw[i:i+2],16)/255 for i in (1,3,5)))
            except ValueError:raw=None
        if not isinstance(raw,str) or len(raw)!=7 or not raw.startswith("#"):
            h=int(hashlib.sha256(k.encode()).hexdigest()[:8],16)/2**32;s=.60
        l=.63 if self.theme=="dark" else .38
        return "#"+"".join(f"{round(v*255):02x}" for v in colorsys.hls_to_rgb(h,l,max(.4,min(.8,s))))
    def add(self,s):self.b.append(s)
    def t(self,x,y,v,size=13,color='fg',weight=400,anchor='start',mono=False,maxw=None):
        v=str(v)
        if maxw: v=trim(v,max(3,int(maxw/(size*.56))))
        self.add(f'<text x="{x:.3f}" y="{y:.3f}" font-size="{size}" fill="{self.c(color)}" font-weight="{weight}" text-anchor="{anchor}"'+(' font-family="monospace" letter-spacing=".65"' if mono else '')+f'>{escape(v)}</text>')
    def rect(self,x,y,w,h,color,rx=0,stroke='none',opacity=1,extra=''):
        self.add(f'<rect x="{x:.4f}" y="{y:.4f}" width="{max(0,w):.4f}" height="{max(0,h):.4f}" rx="{rx}" fill="{self.c(color)}" fill-opacity="{opacity}" stroke="{self.c(stroke)}" {extra}/>')
    def line(self,d,color='edge',width=1,extra=''):self.add(f'<path d="{d}" fill="none" stroke="{self.c(color)}" stroke-width="{width}" {extra}/>')
    def circ(self,x,y,r,color='none',stroke='none',width=1,extra=''):self.add(f'<circle cx="{x:.4f}" cy="{y:.4f}" r="{r:.4f}" fill="{self.c(color)}" stroke="{self.c(stroke)}" stroke-width="{width}" {extra}/>')
    def head(self,eyebrow,title,sub,fs=25):
        self.line(f'M22 48V22H48M{self.w-48} 22H{self.w-22}V48','grid',1.2);self.t(29,34,eyebrow,10.5,'cyan',mono=True);self.t(29,65,title,fs,weight=750,maxw=self.w-58);self.t(29,87,sub,11.5,'muted',maxw=self.w-58);self.line(f'M29 103H{self.w-29}')
    def chip(self,x,y,w,label,h=23):
        self.rect(x,y,w,h,'surface',5,'edge');self.t(x+w/2,y+h/2+3.5,label,10,'muted',600,'middle',True,maxw=w-10)
    def footer(self,y,l,v,r,rv):
        self.line(f'M29 {y}H{self.w-29}');self.t(29,y+21,l,10,'muted',mono=True);self.t(29,y+43,v,16,weight=700,maxw=self.w/2-40);self.t(self.w-29,y+21,r,10,'muted',anchor='end',mono=True);self.t(self.w-29,y+43,rv,14.5,weight=700,anchor='end',maxw=self.w/2-24)
    def clip(self,id,x,y,w,h):self.defs.append(f'<clipPath id="{id}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4"/></clipPath>')
    def shine(self,id,opacity):self.defs.append(f'<linearGradient id="{id}"><stop stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity="{opacity}"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>')
    def render(self):
        return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" role="img" aria-labelledby="title desc" font-family="Arial,Helvetica,sans-serif"><title id="title">{escape(self.title)}</title><desc id="desc">{escape(self.desc)}</desc><defs>{"".join(self.defs)}</defs><style>{"".join(self.css)}@media(prefers-reduced-motion:reduce){{.motion{{animation:none!important}}}}</style>{"".join(self.b)}</svg>\n'
def cards(d,theme,known):
    rank=list(d["languages"].items());dist=list(d["primaryLanguages"].items());N=len(rank);R=d["repositoryCount"];total=d["totalBytes"];repos=d["repositories"]
    pair_h=max(590,282+28*N,445+29*len(dist))
    pair2_h=max(510,235+25*N)
    def C(w,h,t,desc):return Card(w,h,t,desc,theme,known)
    c=C(520,pair_h,'Top Programming Languages',', '.join(f'{k}: {n:,} bytes' for k,n in rank) or "No detected language bytes")
    c.head('LANGUAGE SPECTRUM / 01',c.title,'Source-code composition across public repositories')
    c.t(29,145,f'{total/1e6:.2f} MB',34,weight=750);c.t(29,163,'TOTAL DETECTED BYTES',10,'muted',mono=True);c.chip(379,126,112,f'{N} DETECTED');c.clip('spectrum',29,183,462,22);c.shine('shine',.28);c.add('<g clip-path="url(#spectrum)">');x=29
    c.rect(29,183,462,22,'surface',4)
    for k,n in rank:
        w=462*n/total;c.rect(x,183,w,22,k);x+=w
    c.rect(-80,183,80,22,'url(#shine)',extra='class="motion" style="animation:sheen 7s linear infinite"');c.css.append('@keyframes sheen{to{transform:translateX(650px)}}');c.add('</g>')
    for i,(k,n) in enumerate(rank):
        y=235+i*28;w=211*n/rank[0][1];c.circ(35,y-4,4.7,k);c.t(48,y,k,13,weight=650,maxw=103);c.rect(158,y-12,211,13,'surface',3);c.rect(158,y-12,w,13,k,min(3,w/2),opacity=.92);c.t(491,y,f'{pct(n,total):.2f}%',13,weight=700,anchor='end')
    if not rank:c.t(29,240,"No detected language bytes",16,'muted')
    c.footer(pair_h-51,'LEADING LANGUAGE',rank[0][0] if rank else "Unavailable",'MEASUREMENT','GitHub language bytes')
    yield "language-spectrum",c
    c=C(520,pair_h,'Repository Language Distribution',', '.join(f'{k}: {n} repositories' for k,n in dist) or "No eligible repositories")
    c.head('REPOSITORY MIX / 02',c.title,'Each repository counted by its primary language',23);x,y,r=260,245,98;CIRC=2*math.pi*r
    c.circ(x,y,124,stroke='grid',extra='stroke-dasharray="2 5"');c.circ(x,y,115,stroke='edge');c.circ(x,y,r,stroke='surface',width=29);c.circ(x,y,70,'surface','edge');off=0
    for k,n in dist:
        length=CIRC*n/R;seg=length-min(3,length*.12)
        c.circ(x,y,r,stroke=k,width=29,extra=f'stroke-dasharray="{seg} {CIRC-seg}" stroke-dashoffset="{-off}" transform="rotate(-90 260 245)"');off+=length
    c.add('<g class="motion" style="transform-origin:260px 245px;animation:spin 18s linear infinite">');c.line('M260 113V124','cyan',2);c.circ(260,119,3,'cyan');c.add('</g>');c.css.append('@keyframes spin{to{transform:rotate(360deg)}}')
    c.t(260,240,R,49,weight=750,anchor='middle');c.t(260,262,'REPOSITORIES',10.5,'muted',anchor='middle',mono=True);c.t(260,280,f'{len(dist)} primary languages',11,'muted',anchor='middle')
    for i,(k,n) in enumerate(dist):
        y=398+i*29;c.circ(35,y-4,5,k);c.t(49,y,k,13,weight=650,maxw=125)
        if R<=16:
            for j in range(R):c.rect(181+j*12,y-12,8.5,13,k if j<n else 'surface',2)
        else:
            c.rect(181,y-12,188,13,'surface',3);c.rect(181,y-12,188*n/R,13,k,3)
        c.t(402,y,n,14,weight=700,anchor='end');c.t(491,y,f'{pct(n,R):.1f}%',13,'muted',anchor='end')
    c.footer(pair_h-51,'MOST COMMON PRIMARY',dist[0][0] if dist else "Unavailable",'SCOPE','Public repositories')
    yield "repository-distribution",c
    c=C(520,pair2_h,'Programming Language Timeline','Current language presence by actual repository creation cohorts; not historical learning dates. '+json.dumps(d["cohorts"],ensure_ascii=False))
    c.head('LANGUAGE CHRONOLOGY / 03',c.title,'Current language presence in repository creation cohorts')
    cohorts=d["cohorts"];m=len(cohorts);xs=[325] if m==1 else [184+i*282/max(1,m-1) for i in range(m)]
    end=pair2_h-67;c.rect(151,117,340,end-111,'surface',5,opacity=.5)
    for x,co in zip(xs,cohorts):
        name=co["period"]
        label=dt(name+"T00:00:00Z",False) if len(name)==10 else name
        c.t(x,139,label,13 if m<=3 else 10,weight=700,anchor='middle',maxw=65);n=co["repositories"];c.t(x,156,f'{n} '+('REPO' if n==1 else 'REPOS'),9.5,'muted',anchor='middle',mono=True);c.line(f'M{x} 166V{end}','grid',extra='stroke-dasharray="2 5"')
    if m:
        scan_w=min(50,282/max(1,m-1)*.8)
        c.rect(xs[0]-scan_w/2,166,scan_w,end-166,'cyan',6,opacity=.075,extra=f'class="motion" style="animation:cohort {4*m}s steps(1,end) infinite"')
        c.css.append('@keyframes cohort{'+''.join(f'{j/m*100:.7f}%{{transform:translateX({x-xs[0]}px)}}' for j,x in enumerate(xs))+'100%{transform:translateX(0)}}')
    for i,(k,_) in enumerate(rank):
        y=185+i*24.5;vs=[co["languages"].get(k,0) for co in cohorts];c.circ(35,y,4,k);c.t(47,y+4,k,12,weight=600,maxw=100);c.line(f'M151 {y}H491','grid',extra='stroke-opacity=".75"');present=[j for j,v in enumerate(vs) if v]
        if len(present)>1:c.line(f'M{xs[present[0]]} {y}H{xs[present[-1]]}',k,1.5,'stroke-dasharray="4 5" stroke-opacity=".75"')
        for x,v in zip(xs,vs):
            if v:
                radius=min(11,5+math.sqrt(v)*2.1);c.circ(x,y,radius,k);c.t(x,y+3.6,v,9 if v>=100 else 10.5,'#111b27' if theme=='dark' else '#ffffff',750,'middle',maxw=22)
            else:c.circ(x,y,2.7,'grid')
    if not rank:c.t(29,210,"No detected language data",16,'muted')
    c.line(f'M29 {pair2_h-48}H491');c.t(29,pair2_h-28,'NODE COUNT = REPOSITORIES',10,'cyan',mono=True);c.t(29,pair2_h-11,f'Creation cohorts ({d["cohortUnit"]}) · not language-learning dates',10.5,'muted')
    yield "language-timeline",c
    groups=d["coverage"];g=len(groups);c=C(520,pair2_h,'Developer Activity Radar',', '.join(f'{v["group"]}: {v["repositories"]}/{R}' for v in groups)+'; overlapping technology groups, not proficiency.')
    c.head('TECHNOLOGY COVERAGE / 04',c.title,'Repository technology-group presence',24);x,y,r=260,265,112
    def pt(rad,i):return (x+rad*math.sin(i*2*math.pi/g),y-rad*math.cos(i*2*math.pi/g))
    def poly(pts,fill,opacity,stroke,w=1,extra=''):c.add(f'<polygon points="{" ".join(f"{a:.3f},{b:.3f}" for a,b in pts)}" fill="{c.c(fill)}" fill-opacity="{opacity}" stroke="{c.c(stroke)}" stroke-width="{w}" {extra}/>')
    for i in range(1,5):poly([pt(r*i/4,j) for j in range(g)],'surface' if i==4 else 'none',.22,'grid',extra='stroke-dasharray="3 3"' if i<4 else '')
    for i in range(g):
        a,b=pt(r,i);c.line(f'M{x} {y}L{a} {b}','grid')
    c.defs.append('<clipPath id="radclip"><circle cx="260" cy="265" r="112"/></clipPath>');c.add('<g clip-path="url(#radclip)"><g class="motion" style="transform-origin:260px 265px;animation:sweep 12s linear infinite">');c.add(f'<path d="M260 265L260 153A112 112 0 0 1 316 168.0Z" fill="{c.c("cyan")}" opacity=".10"/>');c.line('M260 265V153','cyan',extra='opacity=".5"');c.add('</g></g>');c.css.append('@keyframes sweep{to{transform:rotate(360deg)}}@keyframes pulse{0%{r:5;opacity:.48}100%{r:14;opacity:0}}')
    points=[pt(r*v["repositories"]/max(1,R),i) for i,v in enumerate(groups)];poly(points,'cyan',.2,'cyan',2.2,extra='stroke-linejoin="round"')
    for i,(v,(a,b)) in enumerate(zip(groups,points)):
        lx,ly=pt(149,i);anchor='middle' if abs(lx-260)<20 else 'start' if lx>260 else 'end';c.circ(a,b,4.6,'cyan','panel',1.4);c.circ(a,b,7,'none','cyan',extra=f'class="motion" opacity=".35" style="animation:pulse 3.5s {-i*.56}s linear infinite"');c.t(lx,ly-3,v["group"],12.2,weight=700,anchor=anchor,maxw=85);c.t(lx,ly+12,f'{v["repositories"]}/{R}',11,'muted',anchor=anchor,mono=True)
    c.circ(x,y,3,'cyan');c.t(260,438,f'COVERAGE SCALE: 0–{R} REPOSITORIES',10,'muted',anchor='middle',mono=True);c.line(f'M29 {pair2_h-48}H491');c.t(29,pair2_h-28,'EVIDENCE, NOT SKILL SCORES',10,'cyan',mono=True);c.t(29,pair2_h-11,'Overlapping technology groups · repository presence',10,'muted')
    yield "activity-radar",c
    latest=repos[:d["matrixLimit"]];sums=Counter()
    for repo in latest:sums.update(repo["bytes"])
    cols=[k for k,n in ranked(sums)];panels=[cols[i:i+8] for i in range(0,len(cols),8)] or [[]]
    block_h=51+max(1,len(latest))*31+18;mh=max(545,101+block_h*len(panels)+65)
    c=C(1040,mh,'Latest projects. Every language.','Newest eligible repositories by UTC creation date, each cell a share of repository detected bytes. '+', '.join(r["name"] for r in latest))
    c.head('REPOSITORY LANGUAGE MATRIX / 05',c.title,'The newest repositories, ranked by creation date',30);c.chip(812,24,199,f'{len(latest)} OF {R} PROJECTS',34)
    for panel,part in enumerate(panels):
        off=panel*block_h;mx=309;cw=524/max(1,len(part))
        c.t(29,146+off,'REPOSITORY',11,'muted',mono=True);c.t(232,146+off,'CREATED',10,'muted',mono=True);c.t(860,146+off,'LAST PUSH',10,'muted',mono=True);c.t(1010,146+off,'BYTES',10,'muted',anchor='end',mono=True)
        for j,k in enumerate(part):
            xx=mx+cw*(j+.5);c.circ(xx,122+off,4.3,k);c.t(xx,146+off,SHORT.get(k,k),12,weight=700,anchor='middle',maxw=cw-5)
        if part:
            c.rect(mx,153+off,cw,8+max(1,len(latest))*31,'cyan',4,opacity=.06,extra=f'class="motion" style="animation:scan{panel} {len(part)*1.8}s steps(1,end) infinite"')
            c.css.append(f'@keyframes scan{panel}'+'{'+''.join(f'{j/len(part)*100:.7f}%{{transform:translateX({j*cw}px)}}' for j in range(len(part)))+'100%{transform:translateX(0)}}')
        for i,repo in enumerate(latest):
            y=162+i*31+off;rt=sum(repo['bytes'].values())
            if i%2==0:c.rect(20,y-2,1000,30,'surface',3,opacity=.5)
            c.circ(35,y+12,4.5,repo['lang']);c.t(47,y+17,repo['name'],13.5,weight=750 if i==0 else 600,maxw=180);c.t(232,y+17,dt(repo['created'],True),10,'muted',maxw=76)
            for j,k in enumerate(part):
                n=repo['bytes'].get(k,0);xx=mx+j*cw+5;w=cw-10
                c.rect(xx,y+1,w,23,k if n else 'empty',3,k if n else 'edge',.22+.64*math.sqrt(n/rt) if n else 1,extra=f'stroke-opacity="{.65 if n else .4}"')
                if n:c.t(xx+w/2,y+17,percentage(n,rt),11,weight=650,anchor='middle',maxw=w-2)
                else:c.line(f'M{xx+w/2-3} {y+13}h6','muted',extra='opacity=".35"')
            c.t(860,y+17,dt(repo['pushed'],True),10,'muted',maxw=80);c.t(1010,y+17,format_bytes(rt),12,anchor='end',mono=True,maxw=80)
        if not latest:c.t(29,190,"No eligible repositories",16,'muted')
    fy=mh-63;c.line(f'M29 {fy}H1011');c.t(29,fy+23,'NEWEST FIRST',11,'cyan',mono=True);c.t(29,fy+44,'Repository creation · UTC',12,'muted');c.t(345,fy+23,'DETECTED LANGUAGES',11,'muted',mono=True);c.t(345,fy+44,f'{len(cols)} in displayed projects',14,weight=700);c.t(1011,fy+23,'CACHED SNAPSHOT' if d['cached'] else 'DATA SNAPSHOT',11,'muted',anchor='end',mono=True);c.t(1011,fy+44,stamp(d['generatedAt']).strftime('%b %d, %Y · %H:%M UTC'),12,'muted',anchor='end')
    yield "latest-projects-matrix",c
    th=max(485,210+25*N);c=C(1040,th,'The shape of my codebase','Proportional territory areas represent GitHub language bytes, with a complete legend. '+', '.join(f'{k}: {n}' for k,n in rank))
    c.head('PROGRAMMING LANGUAGE TERRITORY / 06',c.title,'A proportional map of every detected language',29);c.chip(862,22,149,f'{total/1e6:.2f} MB TOTAL');tiles=[]
    def partition(items,x,y,w,h):
        if not items:return
        if len(items)==1:tiles.append((*items[0],x,y,w,h));return
        s=sum(n for _,n in items);running=0;best=(float('inf'),1)
        for i in range(1,len(items)):
            running+=items[i-1][1];best=min(best,(abs(running-s/2),i))
        cut=best[1];f=sum(n for _,n in items[:cut])/s
        if w>=h:partition(items[:cut],x,y,w*f,h);partition(items[cut:],x+w*f,y,w*(1-f),h)
        else:partition(items[:cut],x,y,w,h*f);partition(items[cut:],x,y+h*f,w,h*(1-f))
    h=th-180;partition(rank,29,124,680,h);c.clip('tiles',29,124,680,h);c.shine('tile-shine',.16);c.add('<g clip-path="url(#tiles)">');c.css.append('@keyframes tilepulse{0%,100%{fill-opacity:.46}50%{fill-opacity:.54}}@keyframes tile-scan{to{transform:translateX(910px)}}')
    for i,(k,n,x,y,w,h2) in enumerate(tiles):
        c.rect(x,y,w,h2,k,stroke='panel',opacity=.48,extra=f'class="motion" style="animation:tilepulse 12s {-i*1.56}s ease-in-out infinite" stroke-width=".9"')
        if w>99 and h2>56:
            fs=23 if w>185 and h2>110 else 16;c.t(x+13,y+fs+13,k,fs,weight=750,maxw=w-26);c.t(x+13,y+fs+35,f'{pct(n,total):.2f}%',fs-2,weight=600)
            if h2>110 and w>160:c.t(x+13,y+fs+58,f'{n:,} bytes',12,'muted',maxw=w-26)
        elif w>42 and h2>27:c.t(x+w/2,y+h2/2+4,SHORT.get(k,k),10.5,weight=700,anchor='middle',maxw=w-4)
    if not rank:c.t(45,168,"No detected language bytes",16,'muted')
    c.rect(-100,124,100,h,'url(#tile-shine)',extra='class="motion" style="animation:tile-scan 13s linear infinite"');c.add('</g>');c.line(f'M728 124V{124+h}');c.t(750,140,'TERRITORY INVENTORY',10.5,'cyan',mono=True)
    for i,(k,n) in enumerate(rank):
        y=165+i*25;c.circ(754,y-4,4.5,k);c.t(767,y,k,13,weight=650,maxw=165);c.t(1010,y,f'{pct(n,total):.2f}%',13,anchor='end',mono=True)
    c.line(f'M29 {th-39}H1011');c.t(29,th-19,'AREA = DETECTED SOURCE-CODE BYTES',10.5,'muted',mono=True);c.t(1011,th-19,'Small territories are identified in the inventory.',11,'muted',anchor='end')
    yield "language-territory",c
    c=C(1040,28,'Section divider','Decorative moving cyan signals.');c.b=[];c.line('M16 14H504M536 14H1024','cyan',1.2,'opacity=".7"');c.line('M520 6L528 14L520 22L512 14Z','cyan');c.circ(16,14,2.8,'cyan',extra='class="motion" style="animation:left 3s linear infinite"');c.circ(1024,14,2.8,'cyan',extra='class="motion" style="animation:right 3s linear infinite"');c.css.append('@keyframes left{to{transform:translateX(488px)}}@keyframes right{to{transform:translateX(-488px)}}')
    yield "divider",c

def encode(d):return (json.dumps(d,ensure_ascii=False,indent=2,allow_nan=False)+"\n").encode()
def docs(d,descriptions):
    lines=["# Programming Language Analytics","","Brajesh Kumar · [brajesh31-dev](https://github.com/brajesh31-dev) · previous username brajesh31 · [Portfolio](https://brajesh31.com/)","",f'{d["repositoryCount"]} eligible public repositories; {len(d["languages"])} detected classifications; {d["totalBytes"]:,} detected bytes. Snapshot: {d["generatedAt"]}. Cached: {d["cached"]}.',"","Source: shared E07 repository inventory. Archived, disabled and forked repositories excluded. GitHub language bytes are not coding duration or skill. Primary languages count each repository once (unclassified separately).","","[Public analytics JSON](../../data/public/language-analytics.json) · [Shared inventory](../../data/public/project-universe.json)",""]
    for key,title in zip(readme.KEYS,("Top Programming Languages","Repository Language Distribution","Programming Language Timeline","Developer Activity Radar","Latest projects. Every language.","The shape of my codebase","Divider")):
        if key=="divider":continue
        lines.extend((f'<a id="{key}"></a>',f"## {title}","",descriptions[key],""))
    lines.extend(("## Latest projects","","Ordered by UTC creation timestamp descending, stable repository ID tie-break. Last push does not change selection. All selected language columns are retained; large inventories split into panels.",""))
    for repo in d["repositories"][:d["matrixLimit"]]:
        sizes=", ".join(f'{k}: {n:,} bytes' for k,n in ranked(Counter(repo["bytes"])))
        lines.append(f'- [{repo["name"]}]({repo["url"]}) — created {repo["created"]}, pushed {repo["pushed"]}'+(f"; {sizes}" if sizes else ""))
    lines.extend(("","## Technology coverage","", "Groups overlap. Unmapped languages are shown in Other; no skill scores. Cohorts group current language presence by creation date, not historical adoption.",""))
    for g in d["coverage"]:
        languages=", ".join(g["languages"])
        lines.append(f'- {g["group"]}: {g["repositories"]} repositories'+(f"; {languages}" if languages else ""))
    lines.extend(("","## Complete inventory",""))
    for repo in d["repositories"]:
        sizes=", ".join(f'{k}: {n:,} bytes' for k,n in ranked(Counter(repo["bytes"])))
        lines.append(f'- [{repo["name"]}]({repo["url"]}) — {repo["lang"]}'+(f"; {sizes}" if sizes else ""))
    lines.extend(("","The existing profile workflow refreshes this dataset every six hours. The images animate independently and respect reduced motion. Known reference colors are maintained; other colors use the existing attributed Linguist data or a deterministic fallback.",""))
    return "\n".join(lines).encode()
def generate(live=False):
    snapshot=load_config(SYSTEM/"data/public/project-universe.json")
    identity=load_config(SYSTEM/"config/identity/developer.json")
    if snapshot["username"]!=identity["username"]:raise ValueError("Identity mismatch")
    config=load_config(SYSTEM/CONFIG);d=derive(snapshot,config["matrixLimit"])
    color_data=load_config(SYSTEM/COLORS_FILE)
    known=color_data.get("colors",{})
    manifest_path=SYSTEM/"ASSET_MANIFEST.json";manifest=load_config(manifest_path)
    entries=[a for a in manifest["assets"] if not a["path"].startswith(readme.FOLDER+"/")]
    output={}; descriptions={}
    with TemporaryDirectory() as temp:
        candidate=Path(temp)/"visual.svg"
        for theme in ("dark","light"):
            for key,card in cards(d,theme,known):
                payload=card.render().encode();candidate.write_bytes(payload);validate_svg(candidate)
                if len(payload)>config["assetSizeLimit"]:raise ValueError("E09 size budget exceeded: "+key)
                path=f"{readme.FOLDER}/{key}/{theme}/visual.svg";output[SYSTEM/path]=payload
                descriptions[key]=card.desc
                entries.append({"id":f"language-analytics-{key}-{theme}","name":card.title,"path":path,"theme":theme,"enhancement":"E09","subsection":f"language-analytics-{key}","format":"svg","generator":"generators/sections/language_analytics/generate.py","configuration":[CONFIG,COLORS_FILE],"dimensions":{"width":card.w,"height":card.h},"animation":["CSS"],"accessibility":["title","description","reduced-motion"],"external_runtime_dependencies":[],"status":"implemented"})
    manifest["assets"]=entries;output[manifest_path]=encode(manifest)
    output[SYSTEM/PUBLIC]=encode(d);output[SYSTEM/readme.DOC]=docs(d,descriptions)
    output[ROOT/"README.md"]=readme.replace((ROOT/"README.md").read_bytes(),readme.render(descriptions))
    for path,payload in output.items():write_asset(path,payload)
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--live",action="store_true");generate(p.parse_args().live)
