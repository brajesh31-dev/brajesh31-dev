"""Generate the revised E10 V4 (19 analytics, no repository health matrix)."""
from collections import Counter
from datetime import datetime, date, timedelta, timezone
from pathlib import Path
from tempfile import TemporaryDirectory
from html import escape
import argparse
import json
import math
import sys

SYSTEM=Path(__file__).resolve().parents[3]
ROOT=SYSTEM.parent
sys.path.insert(0,str(SYSTEM))
from generators.core.svg.builder import load_config,write_asset
from generators.sections.language_analytics.generate import Card as BaseCard
from generators.sections.github_insights import readme
from generators.analytics import github_insights as sources
from validation.checks.validate_svg import validate_svg

PUBLIC="data/public/github-insights.json"
PALETTE={"dark":{"blue":"#6ba8ee","green":"#68d391","gold":"#e9c46a","purple":"#bb9af7","red":"#f08091"},
         "light":{"blue":"#2867b1","green":"#23864c","gold":"#9b6c14","purple":"#8050bb","red":"#b72c49"}}
def stamp(s):return datetime.fromisoformat(s.replace("Z","+00:00")).astimezone(timezone.utc)
def dt(s):return stamp(s).strftime("%b %d · %H:%M") if s else "Unavailable"
def fmt(n):return "—" if n is None else f"{n:,}"
def ratio(n,d):return 100*n/d if d else 0
def data(record):return record.get("data") if isinstance(record,dict) else None
def status(record):
    if not isinstance(record,dict) or record.get("data") is None:return "Source unavailable"
    return ("Snapshot · " if record.get("status")=="current" else "Cached · ")+(record.get("lastSuccessfulAt") or "")[:10]
class Card(BaseCard):
    def __init__(self,w,h,title,desc,theme):
        super().__init__(w,h,title,desc,theme,{})
        self.p={**self.p,**PALETTE[theme]}
    def metric(self,x,y,w,h,label,value,sub,color="cyan"):
        self.rect(x,y,w,h,"surface",5,"edge");self.line(f"M{x} {y+8}V{y+h-8}",color,2.2)
        self.t(x+13,y+20,label,10,"muted",mono=True,maxw=w-25)
        self.t(x+13,y+53,fmt(value) if type(value)==int or value is None else value,29,color,750,maxw=w-25)
        self.t(x+13,y+h-10,sub,10.5,"muted",maxw=w-25)
    def foot(self,y,left,right):
        self.line(f"M28 {y}H{self.w-28}");self.t(28,y+21,left,10,"muted",mono=True,maxw=self.w*.53-28);self.t(self.w-28,y+21,right,10,"muted",anchor="end",maxw=self.w*.44-20)
    def bars(self,vals,x,y,w,h,color="green",highlight=-1,tick=True):
        if not vals:
            self.t(x+w/2,y-h/2,"No verified series",14,"muted",anchor="middle");return
        if any(type(v)!=int or v<0 for v in vals):raise ValueError("Invalid activity counts")
        maximum=max(vals+[1]);step=10**math.floor(math.log10(maximum));scale=math.ceil(maximum/step)*step
        if tick:
            for i in range(4):
                v=scale*i/3; yy=y-h*i/3
                self.line(f"M{x} {yy}H{x+w}","grid",extra='stroke-dasharray="3 4"');self.t(x-7,yy+3,f"{v:.0f}",10,"muted",anchor="end")
        bw=w/len(vals)
        for i,n in enumerate(vals):
            hh=n/scale*h
            self.rect(x+i*bw+bw*.09,y-max(.6,hh),bw*.82,max(.6,hh),"gold" if i==highlight else color if n else "grid",1)
        self.rect(x,y-h,bw,h,"cyan",opacity=.065,extra='class="motion" style="animation:scan 18s linear infinite"')
        self.css.append(f"@keyframes scan{{to{{transform:translateX({w-bw}px)}}}}")
    def orbit(self,x,y,r,seconds=18):
        self.add(f'<g class="motion" style="transform-origin:{x}px {y}px;animation:orbit {seconds}s linear infinite">')
        self.circ(x,y-r,3.5,"cyan");self.add("</g>")
        self.css.append("@keyframes orbit{to{transform:rotate(360deg)}}")
    def pulse(self,x,y,r=6):
        self.circ(x,y,r,"none","cyan",extra='class="motion" opacity=".5" style="animation:pulse 3s ease-out infinite"')
        self.css.append(f"@keyframes pulse{{0%{{r:{r}px;opacity:.7}}100%{{r:{r+12}px;opacity:0}}}}")
def derive(inventory,header,engineering,coding,extra):
    repos=[r for r in inventory["repositories"] if r["visibility"]=="public" and not any(r[k] for k in ("archived","disabled","fork"))]
    return {"version":1,"username":inventory["username"],"inventoryAt":inventory["generatedAt"],"inventoryCached":inventory["cached"],
            "repositories":repos,"header":header["sources"],"engineering":engineering,"clock":coding["clock"],"supplemental":extra}

def cards(d,theme):
    repos=d["repositories"];R=len(repos);header=d["header"];extra=d["supplemental"];eng=d["engineering"]
    gh=data(header.get("github")) or {};calrec=header.get("graphql",{});cal=data(calrec) or {}
    dailyrec=extra.get("daily",{});detail=data(dailyrec) or {};days=detail.get("daily",[]);categories=detail.get("categories",{})
    clockrec=d["clock"];clock=data(clockrec) or {};hours=clock.get("hours",[])
    count=cal.get("total");active=cal.get("activeDays");weekly=cal.get("weekly",[])
    pr=data(header.get("pullRequests")) or {};downloadrec=header.get("downloads",{});download=data(downloadrec) or {};totals=download.get("totals",{})
    releaserec=eng.get("releases",{});releases=data(releaserec);runs=data(eng.get("workflows")) or []
    releasecount=len(releases) if releases is not None else None;stable=sum(not x["prerelease"] for x in releases) if releases is not None else None
    release_repos=len({x["repository"] for x in releases}) if releases is not None else None
    eligible_names={r["name"] for r in repos};release_coverage=len({x["repository"] for x in releases}&eligible_names) if releases is not None else None
    start,end=cal.get("from"),cal.get("to");period=f"{start} – {end}" if start and end else "Reporting window unavailable"
    extent=(date.fromisoformat(end)-date.fromisoformat(start)).days+1 if start and end else None
    def C(key,num,title,sub,w,h,desc=None):
        c=Card(w,h,title,desc or sub,theme);c.head(f"{key} / {num:02}",title,sub,24 if w==520 else 29);return c
    c=C("ACCOUNT TELEMETRY",1,"GitHub Overview","Public account and repository statistics",520,392)
    c.circ(57,143,24,"surface","cyan");c.t(57,149,"BK",15,weight=750,anchor="middle")
    c.t(95,140,"Brajesh Kumar",18,weight=700);c.t(95,159,"@"+d["username"],11,"muted")
    c.circ(481,138,4,"green" if header.get("github",{}).get("status")=="current" else "gold");c.pulse(481,138,4)
    c.t(489,159,"Since "+gh.get("createdAt","—"),10,"muted",anchor="end")
    for i,(l,v,s,k) in enumerate((("PUBLIC REPOSITORIES",gh.get("repositories"),"GitHub REST","cyan"),("FOLLOWERS",gh.get("followers"),"GitHub REST","blue"),("TOTAL STARS",gh.get("stars"),"Owned repositories","gold"),("ELIGIBLE REPO FORKS",sum(r["forks"] for r in repos),"Eligible public inventory","purple"))):
        c.metric(28+i%2*238,182+i//2*92,226,82,l,v,s,k)
    c.foot(366,"GITHUB REST",status(header.get("github")));yield "overview",c
    c=C("CONTRIBUTION CONSISTENCY",2,"Contribution Rhythm","Recorded active days in reporting window",520,392)
    cx,cy,r=260,220,86;circ=2*math.pi*r
    c.circ(cx,cy,r,stroke="surface",width=17)
    if active is not None and extent:
        length=circ*active/extent;c.circ(cx,cy,r,stroke="green",width=17,extra=f'stroke-dasharray="{length} {circ-length}" transform="rotate(-90 260 220)"')
    c.circ(cx,cy,101,stroke="grid",extra='stroke-dasharray="2 5"');c.orbit(cx,cy,101)
    c.t(cx,218,fmt(active),42,weight=750,anchor="middle");c.t(cx,240,"ACTIVE DAYS",10,"muted",anchor="middle",mono=True)
    c.t(cx,258,f"{ratio(active,extent):.2f}% of {extent} days" if active is not None and extent else "Unavailable",11,"green",anchor="middle")
    c.t(28,342,fmt(count)+" contributions",13,weight=700);c.t(492,342,f"{extent-active} days without recorded activity" if active is not None and extent else "Calendar unavailable",11,"muted",anchor="end")
    c.foot(366,"CALENDAR COVERAGE",status(calrec));yield "rhythm",c
    c=C("ENGINEERING ACTIVITY",3,"GitHub Summary Stats","Measured activity with explicit reporting scope",520,390)
    for i,(l,v,s,k) in enumerate((("CONTRIBUTIONS",count,"Contribution calendar","cyan"),("SCANNED COMMITS",sum(hours) if hours else None,"Public default branches","blue"),("PUBLIC PULL REQUESTS",pr.get("total"),"PR search window","purple"),("ACTIVE DAYS",active,"Contribution calendar","green"))):
        c.metric(28+i%2*238,123+i//2*113,226,100,l,v,s,k)
    c.foot(357,"ROLLING-YEAR DATA",period);yield "summary",c
    c=C("DAILY COMMIT PROFILE",4,"Productive Time","Commits by hour · IST (UTC+05:30)",520,390)
    peak=max(range(len(hours)),key=lambda i:hours[i]) if hours and max(hours)>0 else None
    c.t(28,145,fmt(sum(hours) if hours else None),28,weight=750);c.t(28,162,"COMMITS REPRESENTED",10,"muted",mono=True)
    c.t(490,145,f"Peak {peak:02}:00–{peak:02}:59" if peak is not None else "No recorded peak",13,"gold",anchor="end")
    c.bars(hours,49,295,441,120,"cyan",peak if peak is not None else -1)
    for i in (0,6,12,18,23):c.t(49+(i+.5)*441/24,314,f"{i:02}",10,"muted",anchor="middle")
    c.t(28,342,f"{peak:02}:00 · {hours[peak]} commits" if peak is not None else "No recorded peak",14,"cyan",700)
    c.t(492,342,f"{sum(v>0 for v in hours)} active hourly buckets" if hours else "Unavailable",11,"muted",anchor="end")
    c.foot(357,"SHARED E08 COMMIT DATA",status(clockrec));yield "productive-time",c
    c=C("ACTIVITY FIELD GUIDE",21,"Reading Activity Signals","How to interpret the charts below",520,520)
    for i,(tag,title,first,second,col) in enumerate((
        ("01","Contribution events","Commits, pull requests, issues and reviews.","A contribution is not a measure of time.","cyan"),
        ("02","Reporting windows","Daily, monthly and rolling-year views differ.","Compare counts over the same period.","purple"),
        ("03","Source confidence","Unavailable data is not zero activity.","Cached values retain their last valid scope.","green"))):
        y=112+i*108
        c.rect(28,y,464,94,"surface",6,"edge")
        c.circ(56,y+27,15,"none",col)
        c.t(56,y+31,tag,10,col,750,anchor="middle",mono=True)
        c.t(82,y+30,title,17,weight=750)
        c.t(82,y+53,first,11.5,"muted",maxw=390)
        c.t(82,y+72,second,11.5,"muted",maxw=390)
    c.line("M56 206V220 M56 314V328","grid",1.5)
    c.foot(476,"INTERPRETATION GUIDE","No additional metrics");yield "activity-field-guide",c
    c=C("CONTRIBUTION CATEGORIES",5,"Contribution Breakdown","GitHub GraphQL contribution categories",520,390)
    cat_colors=["cyan","blue","gold","purple","green"];cat_names=["Commits","Pull requests","Issues","Reviews","Repositories"]
    c.circ(137,218,74,stroke="surface",width=20);c.circ(137,218,88,stroke="grid",extra='stroke-dasharray="3 5"')
    cat_total=sum(categories.values()) if categories else None;off=0;CIRC=2*math.pi*74
    for i,k in enumerate(cat_names):
        v=categories.get(k)
        if cat_total and v:
            length=CIRC*v/cat_total;c.circ(137,218,74,stroke=cat_colors[i],width=20,extra=f'stroke-dasharray="{length} {CIRC-length}" stroke-dashoffset="{-off}" transform="rotate(-90 137 218)"');off+=length
        c.circ(263,145+i*38,4.5,cat_colors[i]);c.t(276,149+i*38,k,13,weight=650);c.t(491,149+i*38,fmt(v),16,weight=650,anchor="end")
    c.t(137,216,fmt(cat_total),30,weight=750,anchor="middle");c.t(137,238,"CATEGORY TOTAL",9,"muted",anchor="middle",mono=True)
    c.orbit(137,218,88)
    c.t(28,333,"Category sum may differ from the calendar total.",11,"muted");c.foot(350,"GITHUB GRAPHQL",status(dailyrec));yield "breakdown",c
    c=C("ACTIVITY COMPARISON",6,"Monthly Activity Comparison","Recorded daily counts grouped by calendar month",520,390)
    months=Counter()
    for row in days:months[row["date"][:7]]+=row["count"]
    month_rows=sorted(months.items());c.t(28,140,f"{month_rows[0][0]} — {month_rows[-1][0]}" if month_rows else "Daily series unavailable",11,"muted",mono=True)
    c.bars([v for _,v in month_rows],53,295,437,126,"blue")
    if month_rows:
        c.t(53,316,month_rows[0][0],10,"muted");c.t(490,316,month_rows[-1][0],10,"muted",anchor="end")
        k,v=max(month_rows,key=lambda r:r[1]);c.t(28,339,f"Peak observed month: {k} · {fmt(v)}",12,"muted")
    c.foot(350,"DAILY CALENDAR · EDGE MONTHS PARTIAL",status(dailyrec));yield "monthly",c
    c=C("CONTRIBUTION CHRONICLE",7,"Contribution Activity","52-week history of recorded contributions",1040,350)
    c.t(28,148,fmt(count),33,weight=750);c.t(28,166,"RECORDED CONTRIBUTIONS",10,"muted",mono=True)
    c.t(1012,145,fmt(weekly[-1] if weekly else None),23,"green",750,"end");c.t(1012,163,"Latest recorded 7-day bin (snapshot)",11,"muted",anchor="end")
    c.bars(weekly,70,283,940,105)
    c.t(70,305,cal.get("weeklyFrom","—"),10,"muted");c.t(1010,305,cal.get("weeklyTo","—"),10,"muted",anchor="end");c.foot(317,"GITHUB GRAPHQL",status(calrec));yield "chronicle",c
    c=C("CONTRIBUTION DNA",8,"Contribution DNA","Category encoding · decorative double helix",520,390)
    # Fixed motion geometry; segment colors reflect verified category shares, not skill or sequence.
    color_seq=[]
    for i in range(34):
        target=(i+.5)/34*(cat_total or 1);running=0;color="muted"
        if cat_total:
            for k,col in zip(cat_names,cat_colors):
                running+=categories.get(k,0)
                if target<=running:color=col;break
        color_seq.append(color)
    for i,color in enumerate(color_seq):
        x=32+i*13.8
        # Precomputed loop so every rung and both nodes move together without JS.
        phase=i*.285;frames=[math.sin(phase-2*math.pi*j/24) for j in range(25)]
        pos=[224+62*s for s in frames];neg=[224-62*s for s in frames]
        c.add(f'<g><line x1="{x}" x2="{x}" y1="{pos[0]}" y2="{neg[0]}" stroke="{c.c(color)}" stroke-opacity=".5" stroke-width="2"/>')
        # CSS keyframes animate coordinates via transform on nodes, and scale rung about its center.
        c.css.append(f'@keyframes dn{ i }a{{'+''.join(f'{j/24*100:.5f}%{{transform:translateY({v-pos[0]:.3f}px)}}' for j,v in enumerate(pos))+'}')
        c.css.append(f'@keyframes dn{ i }b{{'+''.join(f'{j/24*100:.5f}%{{transform:translateY({v-neg[0]:.3f}px)}}' for j,v in enumerate(neg))+'}')
        c.css.append(f'@keyframes dn{ i }r{{'+''.join(f'{j/24*100:.5f}%{{transform:scaleY({s:.5f})}}' for j,s in enumerate(frames))+'}')
        # Replace the static line with a centered scale animation, preserving the first frame under reduced motion.
        c.b[-1]=f'<g><path d="M{x} 162V286" stroke="{c.c(color)}" stroke-opacity=".55" stroke-width="2" transform="translate(0 {224*(1-frames[0]):.3f}) scale(1 {frames[0]:.5f})" class="motion" style="transform-origin:{x}px 224px;animation:dn{i}r 8s linear infinite"/>'
        c.circ(x,pos[0],3.8,color,extra=f'class="motion" style="animation:dn{i}a 8s linear infinite"')
        c.circ(x,neg[0],3.8,color,extra=f'class="motion" style="animation:dn{i}b 8s linear infinite"');c.add("</g>")
    c.t(260,305,"Verified category proportions" if cat_total else "Category totals unavailable",12,"gold" if not cat_total else "muted",650,"middle")
    for i,k in enumerate(cat_names):
        x=29+i*96;c.circ(x,331,3.5,cat_colors[i]);c.t(x+9,335,k,9.3,"muted",maxw=86)
    c.foot(356,"ANIMATED CATEGORY METAPHOR",status(dailyrec));yield "contribution-dna",c
    c=C("RADIAL ACTIVITY",9,"GitHub Activity Fingerprint","Weekly segments · recorded activity intensity",520,390)
    cx,cy=260,225
    if weekly:
        for ri,threshold in enumerate((1,5,25,100,500)):
            radius=34+ri*17
            for i,n in enumerate(weekly):
                angle=-math.pi/2+i*2*math.pi/len(weekly);gap=min(.035,math.pi/len(weekly)*.35)
                def point(a):return f"{cx+radius*math.cos(a):.3f} {cy+radius*math.sin(a):.3f}"
                c.line(f"M{point(angle+gap)}A{radius} {radius} 0 0 1 {point(angle+2*math.pi/len(weekly)-gap)}","cyan" if n>=threshold else "grid",6.5 if n>=threshold else 3.5,'stroke-linecap="round"')
        c.orbit(cx,cy,106)
    c.t(cx,223,fmt(len(weekly)) if weekly else "—",27,weight=750,anchor="middle");c.t(cx,241,"WEEKS",9,"muted",anchor="middle",mono=True)
    c.t(cx,341,f"{sum(v>0 for v in weekly)} weeks with recorded activity" if weekly else "Weekly data unavailable",12,weight=650,anchor="middle")
    c.foot(356,"BANDS: 1 / 5 / 25 / 100 / 500","Oldest to newest · clockwise");yield "fingerprint",c
    c=C("ENGINEERING SIGNAL",10,"Engineering Pulse","Recent recorded daily contribution activity",1040,416)
    recent=days[-30:];c.t(28,146,"30-day daily series",23,weight=750);c.t(1012,145,status(dailyrec),12,"muted",anchor="end")
    if recent:
        vals=[r["count"] for r in recent];scale=max(vals+[1]);coords=[(41+i*956/max(1,len(vals)-1),283-v/scale*105) for i,v in enumerate(vals)]
        for i in range(5):c.line(f"M41 {178+i*26.25}H997","grid",extra='stroke-dasharray="2 5"')
        path="M"+"L".join(f"{x:.3f} {y:.3f}" for x,y in coords)
        c.line(path,"cyan",2.5)
        for x,y in coords:c.circ(x,y,2.3,"cyan")
        c.pulse(*coords[-1]);c.t(41,297,recent[0]["date"],11,"muted");c.t(997,297,recent[-1]["date"],11,"muted",anchor="end")
        c.metric(28,315,480,57,"RECORDED CONTRIBUTIONS",sum(vals),"","cyan")
        c.t(1012,345,f"{sum(v>0 for v in vals)} active days",20,"green",750,"end")
    else:
        c.rect(41,178,956,105,"surface",5);c.t(519,237,"Daily series unavailable",15,"muted",anchor="middle")
        c.t(28,345,"No invented daily counts.",14,"muted")
    c.foot(385,"DAILY CALENDAR SIGNAL","Counts, not live heartbeat");yield "pulse",c
    c=C("PORTFOLIO EXPANSION",11,"Repository Growth","Creation history of current eligible inventory",520,412)
    cohorts=Counter(r["createdAt"][:10] for r in repos);dates=sorted(cohorts)
    if len(dates)>12:
        cohorts=Counter(r["createdAt"][:7] for r in repos);dates=sorted(cohorts)
    if len(dates)>12:cohorts=Counter(r["createdAt"][:4] for r in repos);dates=sorted(cohorts)
    c.t(28,151,R,33,weight=750);c.t(28,169,"CURRENT REPOSITORIES",10,"muted",mono=True)
    n=0;points=[]
    for i,k in enumerate(dates):
        n+=cohorts[k];points.append((53+i*422/max(1,len(dates)-1),317-135*n/max(1,R),n,k))
    for i in range(4):c.line(f"M53 {317-i*45}H491","grid",extra='stroke-dasharray="3 4"')
    if points:
        path=f"M{points[0][0]} 317V{points[0][1]}"
        for x,y,_,_ in points[1:]:path+=f"H{x}V{y}"
        path+="H491";c.add(f'<path d="{path}V317Z" fill="{c.c("blue")}" opacity=".15"/>');c.line(path,"blue",2.4)
        for i,(x,y,n,k) in enumerate(points):
            c.circ(x,y,4,"blue")
            if i in (0,len(points)//2,len(points)-1):c.t(x,y-10,n,11,weight=700,anchor="middle");c.t(x,340,k,9,"muted",anchor="middle")
        c.pulse(points[-1][0],points[-1][1])
    c.foot(376,"CREATION COHORTS","Current inventory only");yield "growth",c
    c=C("REPOSITORY TELEMETRY",12,"Repository Activity Monitor","Latest recorded pushes · UTC",520,412)
    now=stamp(d["inventoryAt"]);pushes=sorted(repos,key=lambda r:(stamp(r["pushedAt"]),r["id"]),reverse=True)
    n24=sum(timedelta(0)<=now-stamp(r["pushedAt"])<=timedelta(days=1) for r in repos);n7=sum(timedelta(0)<=now-stamp(r["pushedAt"])<=timedelta(days=7) for r in repos)
    c.metric(28,121,226,80,"WITHIN 24 HOURS",n24,"Latest push age","green");c.metric(266,121,226,80,"WITHIN 7 DAYS",f"{n7} / {R}","Latest push age","blue")
    c.t(28,216,"LATEST PUSHES",10,"muted",mono=True)
    for i,row in enumerate(pushes[:6]):
        y=224+i*24;c.rect(28,y,464,22,"surface",3,opacity=.4 if i%2 else .8)
        c.circ(39,y+11,3.5,"green" if now-stamp(row["pushedAt"])<=timedelta(days=1) else "blue")
        c.t(49,y+15,row["name"],12,weight=650,maxw=260);c.t(484,y+15,dt(row["pushedAt"]),11,"muted",anchor="end")
    c.foot(376,"PUSH FRESHNESS",("Cached · " if d["inventoryCached"] else "")+dt(d["inventoryAt"])+" UTC");yield "freshness",c
    c=C("ENGINEERING PRACTICES",13,"Repository Engineering Health","Observed file and configuration presence",1040,504)
    health=data(extra.get("health")) or [];byid={r["id"]:r["checks"] for r in health};known=[byid[r["id"]] for r in repos if byid.get(r["id"]) is not None]
    c.t(28,148,f"{len(known)} / {R} repositories scanned",27,weight=750);c.t(1012,145,"Default-branch tree inspection",12,"muted",anchor="end")
    for i,k in enumerate(sources.CHECKS):
        n=sum(v[i] for v in known);y=184+i*43
        c.t(28,y+14,k,15,weight=650);c.rect(260,y,570,17,"surface",3)
        if known:c.rect(260,y,570*n/len(known),17,"green" if n==len(known) else "blue",3)
        c.t(925,y+14,f"{n} / {len(known)}" if known else "—",15,weight=750,anchor="end");c.t(1012,y+14,f"{ratio(n,len(known)):.1f}%" if known else "—",13,"muted",anchor="end")
    c.rect(28,409,984,45,"surface",5,opacity=.65);c.t(45,436,"File presence is not proof of quality, security or passing tests.",12,"muted")
    c.foot(473,"PUBLIC REPOSITORY TREE CHECK",f"{R-len(known)} unknown or unscanned");yield "engineering-health",c
    c=C("OPEN SOURCE REACH",14,"Open Source Contributions","Public activity in repositories outside this account",1040,390)
    extrec=extra.get("external",{});ext=data(extrec) or {};ec=ext.get("counts",{})
    for i,(label,k,color) in enumerate((("EXTERNAL REPOS","repositoryCount","cyan"),("AUTHORED PRS","pullRequests","blue"),("MERGED PRS","mergedPRs","green"),("ISSUES OPENED","issues","gold"))):
        c.metric(28+i*250,123,234,88,label,ext.get(k) if k=="repositoryCount" else ec.get(k),"Public search · all time",color)
    c.rect(28,232,984,105,"surface",5)
    c.t(45,258,"REVIEWED EXTERNAL PULL REQUESTS",11,"muted",mono=True);c.t(45,298,fmt(ec.get("reviewedPRs")),30,"purple",750)
    c.t(365,260,"OWNED PUBLIC PROJECTS (SEPARATE SCOPE)",11,"muted",mono=True);c.t(365,298,R,30,"blue",750)
    c.t(1012,259,"PUBLIC SEARCH",10,"cyan",anchor="end",mono=True)
    c.t(1012,281,"Current account only",12,"muted",anchor="end")
    c.t(1012,303,"Commits excluded; PRs, not review events",11,"muted",anchor="end")
    c.foot(357,"GITHUB PUBLIC ISSUE / PR SEARCH",status(extrec));yield "open-source",c
    c=C("SOFTWARE SHIPPING",15,"Release Timeline","Recorded public releases · stable and prerelease",1040,375)
    c.t(28,143,fmt(releasecount)+" recorded releases",27,weight=750);c.t(1012,140,f"{fmt(stable)} stable · {fmt(releasecount-stable if releasecount is not None else None)} prereleases",13,"muted",anchor="end")
    rec=sorted(releases or [],key=lambda r:r["publishedAt"])[-6:]
    c.line("M86 245H954","grid",2,'stroke-dasharray="5 5"')
    for i,row in enumerate(rec):
        x=86+i*868/max(1,len(rec)-1) if len(rec)>1 else 520;y=291 if i%2 else 183;color="gold" if row["prerelease"] else "green"
        c.line(f"M{x} 245V{279 if i%2 else 217}",color);c.circ(x,245,13,"panel",color,extra='stroke-dasharray="5 4"');c.circ(x,245,5,color)
        c.t(x,y,row["repository"],12,weight=700,anchor="middle",maxw=155);c.t(x,y+17,row["tag"],12,color,650,"middle",maxw=150);c.t(x,y+32,dt(row["publishedAt"]),10,"muted",anchor="middle")
    if rec:
        c.circ(86,245,3,"cyan",extra='class="motion" style="animation:release 12s linear infinite"');c.css.append("@keyframes release{to{transform:translateX(868px)}}")
    else:c.t(520,220,"No recorded releases" if releases is not None else "Release source unavailable",14,"muted",anchor="middle")
    c.foot(346,"RELEASE ORDER · UTC",status(releaserec));yield "release-timeline",c
    c=C("PACKAGE ECOSYSTEM",16,"Package Intelligence","Verified npm package download history",1040,405)
    packages=download.get("packages");registry=data(header.get("registry")) or {}
    for i,(label,value,col) in enumerate((("TRACKED PACKAGES",len(registry["packages"]) if "packages" in registry else None,"cyan"),("LAST 7 DAYS",totals.get("7"),"blue"),("LAST 30 DAYS",totals.get("30"),"purple"),("LAST 90 DAYS",totals.get("90"),"green"))):
        c.metric(28+i*250,120,234,83,label,value,"Verified registry" if i==0 else "Recorded downloads",col)
    c.t(28,232,", ".join(packages or []) or "No verified download series",14,weight=700,maxw=600);c.t(1012,232,"Latest 30 available days",11,"muted",anchor="end")
    c.bars(download.get("daily",[])[-30:],60,344,950,94,"purple")
    c.t(60,366,(date.fromisoformat(download["to"])-timedelta(days=min(29,len(download.get("daily",[]))-1))).isoformat() if download.get("daily") else "—",10,"muted");c.t(1010,366,download.get("to","—"),10,"muted",anchor="end")
    c.foot(376,"NPM DOWNLOADS · NOT UNIQUE USERS",status(downloadrec));yield "packages",c
    c=C("AUTOMATION OPERATIONS",17,"Workflow Operations","Recent profile-repository GitHub Actions results",1040,350)
    runs=runs[:5];success=sum(r.get("conclusion")=="success" for r in runs)
    c.t(28,138,f"{success} of {len(runs)}" if runs else "—",28,"green" if runs and success==len(runs) else "gold",750);c.t(28,158,"Successful runs in retrieved sample",11,"muted")
    for i,r in enumerate(runs):
        outcome=r.get("conclusion") or "unknown";color="green" if outcome=="success" else "red" if outcome=="failure" else "gold"
        c.rect(795+i*43,124,35,23,color,4,opacity=.2,stroke=color);c.t(812+i*43,140,"✓" if outcome=="success" else "×" if outcome=="failure" else "–",15,color,700,"middle")
        y=174+i*25;c.rect(28,y,984,23,"surface",3,opacity=.4 if i%2 else .8);c.circ(41,y+11,4,color);c.t(55,y+16,r["name"],13,weight=650,maxw=600);c.t(685,y+16,dt(r.get("updatedAt"))+" UTC",11,"muted");c.t(998,y+16,outcome.upper(),10,color,700,"end",True)
    c.foot(321,"RECENT RUN SAMPLE · NOT LIFETIME",status(eng.get("workflows")));yield "workflows",c
    c=C("DEVELOPER MILESTONES",18,"Developer Milestone Tracker","Measured thresholds · independent of skill rankings",1040,542)
    milestones=[("Public repositories",R,[1,5,10,25,50],"blue"),("Recorded contributions (year)",count,[100,500,1000,2500,5000],"green"),("Recorded releases",releasecount,[1,5,10,25,50],"cyan"),("Public stars",gh.get("stars"),[1,5,10,50,100],"gold"),("Tracked npm downloads (90d)",totals.get("90"),[10,100,500,1000,5000],"purple")]
    for i,(label,value,goals,color) in enumerate(milestones):
        y=158+i*70;c.t(28,y,label,13,weight=650);c.t(28,y+24,fmt(value),24,color,750);c.line(f"M384 {y+6}H971","grid",2,'stroke-dasharray="4 5"')
        for j,goal in enumerate(goals):
            x=384+j*146.75;hit=value is not None and value>=goal;c.circ(x,y+6,18,"surface",color if hit else "grid",2);c.t(x,y+10,"✓" if hit else "—" if value is None else "○",15,color if hit else "muted",700,"middle");c.t(x,y+38,fmt(goal),11,color if hit else "muted",650,"middle")
    c.foot(512,"CURRENT SNAPSHOT MILESTONES","Rolling counts can decrease");yield "milestones",c
    c=C("DEVELOPER IMPACT",19,"Developer Impact Dashboard","Public shipping, distribution and repository reach",1040,365)
    for i,(label,value,sub,color) in enumerate((("RECORDED RELEASES",releasecount,"Public release inventory","cyan"),("RELEASING REPOS",release_repos,"Recorded release inventory","blue"),("PACKAGE DOWNLOADS",totals.get("30"),"Last 30 days","purple"),("PUBLIC FOLLOWERS",gh.get("followers"),"GitHub account","green"))):
        c.metric(28+i*250,122,234,92,label,value,sub,color)
    c.t(28,245,"RELEASE COVERAGE",11,"cyan",mono=True);c.t(28,276,f"{fmt(release_coverage)} / {R}",26,weight=750);c.t(491,276,f"{ratio(release_coverage,R):.1f}%" if release_coverage is not None and R else "—",13,"muted",anchor="end")
    c.rect(28,288,464,11,"surface",3)
    if release_coverage is not None and R:c.rect(28,288,464*release_coverage/R,11,"cyan",3)
    c.line("M520 239V314");c.t(549,245,"RELEASE CHANNEL MIX",11,"gold",mono=True)
    c.t(549,276,fmt(stable)+" stable",14,"green",700);c.t(1012,276,fmt(releasecount-stable if releasecount is not None else None)+" prereleases",14,"gold",700,"end")
    c.rect(549,288,463,11,"surface",2)
    if releasecount:
        c.rect(549,288,463*stable/releasecount,11,"green",2);c.rect(549+463*stable/releasecount,288,463*(releasecount-stable)/releasecount,11,"gold",2)
    c.foot(329,"MEASURED ECOSYSTEM SIGNALS","Independent source snapshots");yield "impact",c
    c=Card(1040,28,"Animated divider","Decorative cyan moving signals",theme);c.b=[]
    c.line("M16 14H504M536 14H1024","cyan",1.2,'opacity=".65"');c.line("M520 6L528 14L520 22L512 14Z","cyan")
    c.circ(16,14,2.8,"cyan",extra='class="motion" style="animation:left 3s linear infinite"');c.circ(1024,14,2.8,"cyan",extra='class="motion" style="animation:right 3s linear infinite"');c.css.append("@keyframes left{to{transform:translateX(488px)}}@keyframes right{to{transform:translateX(-488px)}}");yield "divider",c
    c=C("PROVIDER FALLBACK",0,"Developer Statistics","Original Awesome GitHub Stats unavailable",624,320)
    c.circ(82,159,32,"surface","cyan");c.t(82,165,"BK",20,weight=750,anchor="middle");c.t(133,151,"Brajesh Kumar",22,weight=700);c.t(133,174,"@"+d["username"],13,"muted")
    for i,(k,v,s,col) in enumerate((("REPOSITORIES",gh.get("repositories"),"Public inventory","cyan"),("CONTRIBUTIONS",count,"Rolling year","purple"),("FOLLOWERS",gh.get("followers"),"GitHub REST","blue"))):
        c.metric(28+i*194,210,180,86,k,v,s,col)
    yield "awesome-fallback",c

def encode(obj):return (json.dumps(obj,ensure_ascii=False,indent=2,allow_nan=False)+"\n").encode()
def docs(d,descriptions):
    lines=["# GitHub Statistics & Insights","","Brajesh Kumar · [brajesh31-dev](https://github.com/brajesh31-dev) · previous username brajesh31 · [Portfolio](https://brajesh31.com/)","",
           "[Public analytics and provenance](../../data/public/github-insights.json)","","Classic integrations are retained; the Awesome GitHub Stats link uses a verified-data local fallback when the provider is unavailable. Self-hosted E10 assets refresh through the existing six-hour workflow.","",
           "## Source scope","","Calendar and commit history are different measures. Category counts can differ from the calendar total. Daily and monthly values come from the verified daily series. Repository growth describes current inventory only. Health is observed file presence, not an audit. No repository health matrix is rendered. Public external searches exclude owned repositories, cover the current account only and do not count commits. Reviewed PRs are not review events. Missing data is unavailable, not zero.",""]
    for k in readme.KEYS:
        if k=="divider":continue
        lines.extend((f'<a id="{k}"></a>',"## "+k.replace("-"," ").title(),"",descriptions[k],""))
    ext=data(d["supplemental"].get("external")) or {}
    if ext:
        lines.extend(("## External public search results","",ext["scope"],""))
        for k,v in ext["counts"].items():lines.append(f"- {k}: {fmt(v)}")
        lines.append(f'- Distinct repositories in complete search: {fmt(ext["repositoryCount"])}')
    return ("\n".join(lines)+"\n").encode()
def generate(live=False):
    inv=load_config(SYSTEM/"data/public/project-universe.json")
    h=load_config(SYSTEM/"data/analytics/status/header-snapshot.json");eng=load_config(SYSTEM/"data/analytics/status/engineering-snapshot.json")
    coding=load_config(SYSTEM/"data/public/coding-activity.json")
    target=SYSTEM/PUBLIC;old=load_config(target).get("supplemental",{}) if target.exists() else {}
    extra=sources.collect(inv,old,live,readme.ORIGINALS[5][0]);d=derive(inv,h,eng,coding,extra)
    manifest_path=SYSTEM/"ASSET_MANIFEST.json";manifest=load_config(manifest_path)
    entries=[a for a in manifest["assets"] if not a["path"].startswith(readme.FOLDER+"/")]
    output={};descriptions={}
    with TemporaryDirectory() as temp:
        candidate=Path(temp)/"visual.svg"
        for theme in ("dark","light"):
            for key,c in cards(d,theme):
                payload=c.render().encode();candidate.write_bytes(payload);validate_svg(candidate)
                if len(payload)>240000:raise ValueError("E10 asset size limit: "+key)
                path=f"{readme.FOLDER}/{key}/{theme}/visual.svg";output[SYSTEM/path]=payload;descriptions[key]=c.title+": "+c.desc
                entries.append({"id":f"github-insights-{key}-{theme}","name":c.title,"path":path,"theme":theme,"enhancement":"E10","subsection":f"github-insights-{key}","format":"svg","generator":"generators/sections/github_insights/generate.py","configuration":[],"dimensions":{"width":c.w,"height":c.h},"animation":["CSS"] if c.css else [],"accessibility":["title","description","reduced-motion"],"external_runtime_dependencies":[],"status":"implemented"})
    manifest["assets"]=entries;output[manifest_path]=encode(manifest);output[target]=encode(d);output[SYSTEM/readme.DOC]=docs(d,descriptions)
    output[ROOT/"README.md"]=readme.replace((ROOT/"README.md").read_bytes(),readme.render(descriptions,data(extra.get("awesome")) is True and extra["awesome"].get("status")=="current"))
    for path,payload in output.items():write_asset(path,payload)
if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument("--live",action="store_true");generate(parser.parse_args().live)
