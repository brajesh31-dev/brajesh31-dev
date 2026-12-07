"""E12: self-issued, snapshot-qualified milestone artwork, not certifications."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from html import escape
import math
from datetime import datetime,timedelta
import sys
SYSTEM=Path(__file__).resolve().parents[3]
ROOT=SYSTEM.parent
sys.path.insert(0,str(SYSTEM))
from generators.core.svg.builder import load_config,write_asset
from generators.sections.language_analytics.generate import Card
from validation.checks.validate_svg import validate_svg
START=b"<!-- PROFILE-SYSTEM:ACHIEVEMENT-MILESTONES-E12:START -->"
END=b"<!-- PROFILE-SYSTEM:ACHIEVEMENT-MILESTONES-E12:END -->"
ANCHOR="## 🧙 RPG Developer Character & Git Animals".encode()
FOLDER="generated/achievement-milestones"
DOC="documentation/seo/achievement-milestones.md"
PUBLIC="data/public/achievement-milestones.json"
from generators.sections.achievement_milestones.gallery import ORIGINALS,HOLOPIN,GROUPS,interleave
HEADING="## 🏛️ Achievement Museum".encode()
# Each level is a transparent threshold, not a credential or a lifetime award.
DEFS=(
 ("building","project-builder","Project Builder","PRJ","public repositories",[1,5,10,25,50],"blue","repos"),
 ("building","contribution-milestone","Contribution Milestone","CON","rolling-year contributions",[100,500,1000,2500,5000],"green","total"),
 ("building","active-days","Active Days","DAY","rolling-year active days",[1,5,10,25,50,100],"cyan","days"),
 ("building","peak-day","Peak Day","MAX","highest daily contributions",[10,100,500,1000,2500],"gold","peak"),
 ("building","commit-craft","Commit Craft","GIT","scanned default-branch commits",[50,100,500,1000,2500],"purple","commits"),
 ("shipping","release-builder","Release Builder","REL","recorded public releases",[1,3,5,10,25],"cyan","releases"),
 ("shipping","stable-shipper","Stable Shipper","SHIP","recorded stable releases",[1,3,5,10,25],"green","stable"),
 ("shipping","package-publisher","Package Publisher","NPM","verified registry packages",[1,2,5,10],"purple","packages"),
 ("shipping","package-reach","Package Reach","DL","npm downloads · last 30 days",[10,100,500,1000,5000],"blue","downloads"),
 ("shipping","documentation","Documentation","DOC","repos with README detected",[1,5,10,25,50],"gold","readme"),
 ("shipping","automation","Automation","CI","repos with CI workflow files",[1,5,10,25,50],"cyan","ci"),
 ("shipping","license-coverage","License Coverage","LIC","repos with license detected",[1,5,10,25,50],"purple","license"),
 ("shipping","test-foundations","Test Foundations","TEST","repos with test indicators",[1,5,10,25,50],"green","tests"),
 ("shipping","security-policy","Security Policy","SEC","repos with security policy",[1,5,10,25,50],"blue","security"),
 ("technical","language-diversity","Language Diversity","LANG","distinct repository languages",[1,3,5,10,20],"blue","languages"),
 ("technical","polyglot-projects","Polyglot Projects","POLY","repos with multiple languages",[1,3,5,10,20],"purple","polyglot"),
 ("technical","project-descriptions","Project Descriptions","DESC","repos with descriptions",[1,5,10,25,50],"green","descriptions"),
 ("technical","project-websites","Project Websites","WEB","repos with homepage links",[1,3,5,10,25],"cyan","homepages"),
 ("technical","primary-languages","Primary Languages","CODE","distinct primary languages",[1,3,5,10,20],"gold","primary"),
 ("growth","recent-projects","Recent Activity","LIVE","repos pushed within 7 days",[1,3,5,10,25],"green","recentPush"),
 ("shipping","new-projects","New Projects","NEW","repos created within 30 days",[1,3,5,10,25],"blue","recentCreated"),
 ("growth","contribution-streak","Contribution Streak","RUN","longest run of active days",[1,3,7,14,30,100],"gold","streak"),
 ("growth","active-weeks","Active Weeks","WK","recorded active week bins",[1,2,4,8,16,26,52],"cyan","weeks"),
 ("shipping","weekly-package-reach","Weekly Package Reach","7D","npm downloads · last 7 days",[10,50,100,500,1000],"purple","downloads7"),
 ("shipping","release-coverage","Release Coverage","REL","repos in recorded release list",[1,3,5,10,25],"blue","releasing"),
 ("engineering","engineering-foundations","Engineering Foundations","ENG","repos with all 5 file indicators",[1,3,5,10,25],"green","allChecks"),
 ("engineering","workflow-success","Workflow Success","CI","successful runs in recent sample",[1,3,5],"cyan","successful"),
 ("growth","community-reach","Community Reach","PEER","public followers",[1,5,10,25,50,100],"purple","followers"),
 ("community","external-repositories","External Repositories","EXT","repos found in external PR/issue search",[1,3,5,10,25],"blue","externalRepos"),
 ("community","external-pull-requests","External Pull Requests","PR","authored public external pull requests",[1,3,5,10,25],"gold","externalPRs"),
)
KEYS=tuple(x[1] for x in DEFS)
COLORS={"dark":{"blue":"#6ba8ee","green":"#68d391","gold":"#e9c46a","purple":"#bb9af7"},"light":{"blue":"#2867b1","green":"#23864c","gold":"#916018","purple":"#8050bb"}}
def encode(v):return (json.dumps(v,ensure_ascii=False,indent=2,allow_nan=False)+"\n").encode()
def derive(insights):
    h=insights.get("header",{});e=insights.get("engineering",{});s=insights.get("supplemental",{})
    result={}
    def take(key,record,fn):
        record=record or {};data=record.get("data");val=fn(data) if data is not None else None
        if val is not None and (type(val) is not int or val<0):raise ValueError("Invalid milestone count "+key)
        result[key]={"value":val,"status":("current" if record.get("status")=="current" else "cached") if val is not None else "unavailable","asOf":record.get("lastSuccessfulAt")}
    take("repos",h.get("github"),lambda d:d.get("repositories"))
    take("total",h.get("graphql"),lambda d:d.get("total"))
    take("days",h.get("graphql"),lambda d:d.get("activeDays"))
    take("peak",s.get("daily"),lambda d:max((r["count"] for r in d.get("daily",[])),default=None))
    take("commits",insights.get("clock"),lambda d:sum(d["hours"]) if d.get("hours") is not None else None)
    take("releases",e.get("releases"),len)
    take("stable",e.get("releases"),lambda d:sum(not x["prerelease"] for x in d))
    take("packages",h.get("registry"),lambda d:len(d["packages"]) if "packages" in d else None)
    take("downloads",h.get("downloads"),lambda d:d.get("totals",{}).get("30"))
    for i,key in enumerate(("readme","license","ci","tests","security")):
        def count(d,i=i):
            known=[r["checks"] for r in d if r.get("checks") is not None]
            return sum(v[i] for v in known) if known else None
        take(key,s.get("health"),count)
    # The inventory already excludes archived, disabled and forked repositories.
    inv={"data":insights.get("repositories"),"status":"cached" if insights.get("inventoryCached") else "current","lastSuccessfulAt":insights.get("inventoryAt")}
    def recent_count(rows,field,days):
        if not insights.get("inventoryAt"):return None
        now=datetime.fromisoformat(insights["inventoryAt"])
        return sum(timedelta(0)<=now-datetime.fromisoformat(r[field])<=timedelta(days=days) for r in rows if r.get(field))
    take("languages",inv,lambda rows:len({k for r in rows for k,v in r.get("languages",{}).items() if v>0}))
    take("polyglot",inv,lambda rows:sum(sum(v>0 for v in r.get("languages",{}).values())>1 for r in rows))
    take("descriptions",inv,lambda rows:sum(bool((r.get("description") or "").strip()) for r in rows))
    take("homepages",inv,lambda rows:sum(bool((r.get("homepage") or "").strip()) for r in rows))
    take("primary",inv,lambda rows:len({r["language"] for r in rows if r.get("language")}))
    take("recentPush",inv,lambda rows:recent_count(rows,"pushedAt",7))
    take("recentCreated",inv,lambda rows:recent_count(rows,"createdAt",30))
    def longest(d):
        if not d.get("daily"):return None
        best=run=0
        for row in d["daily"]:
            run=run+1 if row["count"] else 0
            best=max(best,run)
        return best
    take("streak",s.get("daily"),longest)
    take("weeks",h.get("graphql"),lambda d:sum(r["count"]>0 for r in d["calendarWeeks"]) if "calendarWeeks" in d else None)
    take("downloads7",h.get("downloads"),lambda d:d.get("totals",{}).get("7"))
    take("releasing",e.get("releases"),lambda d:len({r["repository"] for r in d}))
    take("allChecks",s.get("health"),lambda d:sum(all(r["checks"]) for r in d if r.get("checks") is not None) if any(r.get("checks") is not None for r in d) else None)
    take("successful",e.get("workflows"),lambda d:sum(r.get("conclusion")=="success" for r in d))
    take("followers",h.get("github"),lambda d:d.get("followers"))
    take("externalRepos",s.get("external"),lambda d:d.get("repositoryCount"))
    take("externalPRs",s.get("external"),lambda d:d.get("counts",{}).get("pullRequests"))
    badges=[]
    for group,key,title,symbol,scope,levels,color,metric in DEFS:
        evidence=result[metric];val=evidence["value"]
        reached=max((n for n in levels if val is not None and val>=n),default=None)
        nxt=next((n for n in levels if val is None or n>val),None)
        badges.append({"group":group,"id":key,"title":title,"symbol":symbol,"scope":scope,"color":color,"thresholds":levels,"level":reached,"next":nxt,**evidence})
    return {"version":1,"username":insights.get("username","brajesh31-dev"),"scope":"Self-issued snapshot-qualified profile milestones; rolling counts may decrease. Not third-party certification, skill score or security audit.","badges":badges}
def outside_block(doc):
    if START not in doc and END not in doc:return doc
    if doc.count(START)!=1 or doc.count(END)!=1 or doc.count(HEADING)!=1:raise ValueError("Duplicate or missing E12 markers")
    pre,tail=doc.split(START,1);_,end=tail.split(END,1)
    if not end.startswith(b"\n\n"+ANCHOR):raise ValueError("E12 must remain before RPG section")
    # Migration from the old layout, where the 32 originals preceded the managed block.
    if HEADING in pre:
        prefix,legacy=pre.split(HEADING,1)
        for original in ORIGINALS:
            source=original.split('src="',1)[1].split('"',1)[0].encode()
            if legacy.count(source)!=1:raise ValueError("Legacy original missing or duplicated: "+str(source))
        pre=prefix
    elif not tail.startswith(b"\n\n"+HEADING):
        raise ValueError("E12 heading misplaced")
    return pre+end[2:]
def section(desc):
    def dynamic(key):
        p=f"./profile-system/{FOLDER}/{key}"
        return f'<a href="./profile-system/{DOC}#{key}"><picture><source media="(prefers-color-scheme: dark)" srcset="{p}/dark/visual.svg"><source media="(prefers-color-scheme: light)" srcset="{p}/light/visual.svg"><img src="{p}/dark/visual.svg" width="15%" alt="{escape(desc[key],quote=True)}"></picture></a>'
    parts=[HEADING.decode()]
    for title,originals,keys in GROUPS:
        parts.append("### "+title)
        tiles=[ORIGINALS[v] if kind=="original" else dynamic(v) for kind,v in interleave(originals,keys)]
        for i in range(0,len(tiles),6):
            parts.append('<p align="center">'+''.join(tiles[i:i+6])+'</p>')
        if title.startswith("🛡️"):
            parts.append('<p align="center"><sub>Original credential artwork and independent profile milestones; individual credential verification links are not configured.</sub></p>')
    parts.extend(("### 📌 Holopin Badge Wall",'<p align="center">'+HOLOPIN+'</p>'))
    return "\n\n".join(parts)
def replace(doc,body):
    clean=outside_block(doc)
    if clean.count(ANCHOR)!=1 or HEADING in clean:raise ValueError("Unexpected E12 insertion anchor")
    out=clean.replace(ANCHOR,START+b"\n\n"+body.encode()+b"\n\n"+END+b"\n\n"+ANCHOR,1)
    if outside_block(out)!=clean:raise ValueError("E12 scope error")
    return out
# Compact emblem geometry; each subject gets a distinct line icon.
ICONS={
 "project-builder":"M3 7H10L13 10H21V20H3Z M3 7V4H10L13 7H21V10",
 "contribution-milestone":"M5 19V13M12 19V8M19 19V4M3 21H21",
 "active-days":"M4 6H20V21H4Z M4 10H20M8 3V8M16 3V8M8 15L11 18L16 13",
 "peak-day":"M2 20L9 7L13 13L17 3L22 20Z M15 8L17 3L20 9",
 "commit-craft":"M2 12H7M17 12H22M7 12A5 5 0 1 0 17 12A5 5 0 1 0 7 12",
 "release-builder":"M6 16L15 4L21 3L20 9L8 18Z M6 16L3 21L8 18M9 12L4 11L3 16M13 16L14 21L19 20L18 14",
 "stable-shipper":"M3 6L12 2L21 6V17L12 22L3 17Z M3 6L12 11L21 6M12 11V22M8 15L11 18L17 13",
 "package-publisher":"M3 6L12 2L21 6V18L12 22L3 18Z M3 6L12 11L21 6M12 11V22M7 4L16 9V13",
 "package-reach":"M12 3V16M7 11L12 16L17 11M4 17V21H20V17",
 "documentation":"M4 4H11L13 6H20V21H13L11 19H4Z M8 9H16M8 13H16M8 17H13",
 "automation":"M3 4H9V10H3Z M15 14H21V20H15Z M9 7H18V14M6 10V17H15",
 "license-coverage":"M5 3H15L20 8V21H5Z M15 3V8H20M8 12H16M8 16H12",
 "test-foundations":"M9 3H15M10 3V10L4 20H20L14 10V3M7 15H17",
 "security-policy":"M12 2L21 6V13Q19 19 12 22Q5 19 3 13V6Z M7 12L10 15L17 8",
 "language-diversity":"M8 5L2 12L8 19M16 5L22 12L16 19M14 3L10 21",
 "polyglot-projects":"M3 4H10V11H3Z M14 4H21V11H14Z M8 14H16V21H8Z M7 11L12 14M17 11L12 14",
 "project-descriptions":"M3 4H21V20H3Z M7 8H17M7 12H17M7 16H13",
 "project-websites":"M3 4H21V20H3Z M3 8H21M7 14L10 11M7 14L10 17M14 11L17 14L14 17",
 "primary-languages":"M3 5H21V19H3Z M6 8H9M6 12H16M6 16H13",
 "recent-projects":"M3 12H7L10 5L14 19L17 12H21",
 "new-projects":"M3 7H10L13 10H21V20H3Z M12 11V18M8.5 14.5H15.5",
 "contribution-streak":"M12 2Q17 9 15 12Q20 9 20 16Q20 22 12 22Q4 22 4 16Q4 9 12 2Z M12 13Q8 17 12 21Q16 17 12 13",
 "active-weeks":"M3 5H21V21H3Z M3 10H21M7 13H10M14 13H17M7 17H10M14 17H17",
 "weekly-package-reach":"M4 4H20V20H4Z M8 8H16L11 16M3 22H21",
 "release-coverage":"M4 4H20V20H4Z M4 12H20M12 4V20M7 8H9M15 16H17",
 "engineering-foundations":"M3 6L12 2L21 6L12 10Z M3 11L12 15L21 11M3 16L12 20L21 16",
 "workflow-success":"M3 4H9V10H3Z M15 14H21V20H15Z M9 7H18V14M6 13L9 16L14 11",
 "community-reach":"M8 5A3 3 0 1 0 8 11A3 3 0 1 0 8 5M17 7A2.5 2.5 0 1 0 17 12A2.5 2.5 0 1 0 17 7M2 21V18Q2 14 8 14Q14 14 14 18V21M15 15Q22 14 22 20",
 "external-repositories":"M3 7H10L13 10H21V20H3Z M15 3H22V10M22 3L14 11",
 "external-pull-requests":"M5 3V21M19 21V11Q19 6 13 6H10M13 3L10 6L13 9M3 3H7M3 21H7M17 21H21",
}
def cards(d,theme):
    for i,b in enumerate(d["badges"]):
        key=b["id"];attained=b["level"] is not None
        c=Card(160,160,b["title"],b["scope"]+"; self-issued snapshot milestone; value "+str(b["value"])+"; source "+b["status"],theme,{})
        c.p={**c.p,**COLORS[theme]}
        c.b=[]
        color=b["color"] if attained else "muted"
        cx,cy=80,52
        # Different medal silhouettes, layered metallic accents and icon-specific linework.
        c.defs.append(f'<linearGradient id="medal-fill" x1="0" y1="0" x2="1" y2="1"><stop stop-color="{c.c(color)}" stop-opacity=".34"/><stop offset="1" stop-color="{c.c("panel")}"/></linearGradient>')
        if i%4==0:shape="M80 7L119 23V66L80 93L41 66V23Z"
        elif i%4==1:shape="M"+"L".join(f"{cx+45*math.cos(math.pi*j/4-math.pi/2):.3f} {cy+45*math.sin(math.pi*j/4-math.pi/2):.3f}" for j in range(8))+"Z"
        elif i%4==2:shape="M"+"L".join(f"{cx+(45 if j%2==0 else 40)*math.cos(math.pi*j/8-math.pi/2):.3f} {cy+(45 if j%2==0 else 40)*math.sin(math.pi*j/8-math.pi/2):.3f}" for j in range(16))+"Z"
        else:shape="M80 7A45 45 0 1 1 80 97A45 45 0 1 1 80 7Z"
        c.add(f'<path d="{shape}" fill="url(#medal-fill)" stroke="{c.c(color)}" stroke-width="2.2"/>')
        c.circ(cx,cy,32,"panel",color,1.2)
        c.circ(cx,cy,37,"none",color,.7,extra='opacity=".7"')
        if attained:
            c.css.append("@keyframes sweep{to{stroke-dashoffset:-40}}")
            c.circ(cx,cy,39,"none",color,1.8,extra='class="motion" stroke-dasharray="5 15" style="animation:sweep 4s linear infinite"')
        c.add(f'<g transform="translate(62 33) scale(1.5)" stroke-linecap="round" stroke-linejoin="round"><path d="{ICONS[key]}" fill="none" stroke="{c.c(color)}" stroke-width="1.6"/></g>')
        c.rect(51,77,58,16,"panel",3,color)
        level="L"+str(b["thresholds"].index(b["level"])+1) if attained else "LOCKED" if b["value"] is not None else "NO DATA"
        c.t(80,88,level,9,color,750,"middle",True)
        words=b["title"].split();lines=[""]
        for word in words:
            if lines[-1] and len(lines[-1]+" "+word)>22:lines.append(word)
            else:lines[-1]+=(" " if lines[-1] else "")+word
        for j,line in enumerate(lines):c.t(80,105+j*12,line,10.8,weight=750,anchor="middle",maxw=151)
        val="Unavailable" if b["value"] is None else f'{b["value"]:,}'
        c.t(80,133,val,13,color,750,"middle")
        c.t(80,146,"Next "+f'{b["next"]:,}' if b["next"] is not None else "Top configured level",9,"muted",anchor="middle")
        c.t(80,157,"CUSTOM · "+("CACHED" if b["status"]=="cached" else "MILESTONE"),7.6,"muted",anchor="middle",mono=True)
        yield key,c
def generate():
    d=derive(load_config(SYSTEM/"data/public/github-insights.json"))
    manifest_path=SYSTEM/"ASSET_MANIFEST.json";manifest=load_config(manifest_path)
    entries=[a for a in manifest["assets"] if not a["path"].startswith(FOLDER+"/")]
    outputs={};desc={}
    with TemporaryDirectory() as tmp:
        p=Path(tmp)/"visual.svg"
        for theme in ("dark","light"):
            for key,c in cards(d,theme):
                payload=c.render().encode();p.write_bytes(payload);validate_svg(p)
                if len(payload)>150000:raise ValueError("Milestone asset size")
                path=f"{FOLDER}/{key}/{theme}/visual.svg"
                outputs[SYSTEM/path]=payload;desc[key]=c.title+": "+c.desc
                entries.append({"id":f"achievement-milestones-{key}-{theme}","name":c.title,"path":path,"theme":theme,"enhancement":"E12","subsection":f"achievement-milestones-{key}","format":"svg","generator":"generators/sections/achievement_milestones/generate.py","configuration":[],"dimensions":{"width":c.w,"height":c.h},"animation":["CSS"] if c.css else [],"accessibility":["title","description","reduced-motion"],"external_runtime_dependencies":[],"status":"implemented"})
    manifest["assets"]=entries;outputs[manifest_path]=encode(manifest);outputs[SYSTEM/PUBLIC]=encode(d)
    lines=["# Developer Milestone Badges","","Brajesh Kumar · [brajesh31-dev](https://github.com/brajesh31-dev) · previous username brajesh31","","[Public milestone evidence](../../data/public/achievement-milestones.json)","",d["scope"],"","The existing 32 badge images are interleaved with 30 custom badges by subject; Holopin is retained. Credential artwork is not proof of certification ownership. These custom badges are computed from E10 analytics every six hours. File-presence checks do not prove that tests pass or that a repository is secure.",""]
    for key in KEYS:
        lines.extend((f'<a id="{key}"></a>',"## "+desc[key],"","| Milestone | Metric | Value | Current threshold | Next threshold |","|---|---|---:|---:|---:|"))
        for b in d["badges"]:
            if b["id"]==key:lines.append(f"| {b['title']} | {b['scope']} | {b['value'] if b['value'] is not None else 'Unavailable'} | {b['level'] if b['level'] is not None else 'Not reached'} | {b['next'] if b['next'] is not None else 'Top level'} |")
        lines.append("")
    outputs[SYSTEM/DOC]=("\n".join(lines)+"\n").encode()
    outputs[ROOT/"README.md"]=replace((ROOT/"README.md").read_bytes(),section(desc))
    for path,payload in outputs.items():write_asset(path,payload)
if __name__=="__main__":generate()
