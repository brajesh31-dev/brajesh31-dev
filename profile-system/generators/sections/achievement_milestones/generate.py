"""E12: self-issued, snapshot-qualified milestone artwork, not certifications."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from html import escape
import math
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
KEYS=("building","shipping")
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
)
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
    badges=[]
    for group,key,title,symbol,scope,levels,color,metric in DEFS:
        evidence=result[metric];val=evidence["value"]
        reached=max((n for n in levels if val is not None and val>=n),default=None)
        nxt=next((n for n in levels if val is None or n>val),None)
        badges.append({"group":group,"id":key,"title":title,"symbol":symbol,"scope":scope,"color":color,"thresholds":levels,"level":reached,"next":nxt,**evidence})
    return {"version":1,"username":insights.get("username","brajesh31-dev"),"scope":"Self-issued snapshot-qualified profile milestones; rolling counts may decrease. Not third-party certification, skill score or security audit.","badges":badges}
def outside_block(doc):
    if START not in doc and END not in doc:return doc
    if doc.count(START)!=1 or doc.count(END)!=1:raise ValueError("Duplicate or missing E12 markers")
    pre,tail=doc.split(START,1);_,end=tail.split(END,1)
    if not end.startswith(b"\n\n"+ANCHOR):raise ValueError("E12 must remain before RPG section")
    return pre+end[2:]
def section(desc):
    parts=["### ✨ Developer Milestone Badges"]
    for key in KEYS:
        p=f"./profile-system/{FOLDER}/{key}"
        parts.append(f'<p align="center"><a href="./profile-system/{DOC}#{key}"><picture><source media="(prefers-color-scheme: dark)" srcset="{p}/dark/visual.svg"><source media="(prefers-color-scheme: light)" srcset="{p}/light/visual.svg"><img src="{p}/dark/visual.svg" width="100%" alt="{escape(desc[key],quote=True)}"></picture></a></p>')
    return "\n\n".join(parts)
def replace(doc,body):
    clean=outside_block(doc)
    if clean.count(ANCHOR)!=1:raise ValueError("Unexpected E12 insertion anchor")
    out=clean.replace(ANCHOR,START+b"\n\n"+body.encode()+b"\n\n"+END+b"\n\n"+ANCHOR,1)
    if outside_block(out)!=clean:raise ValueError("E12 scope error")
    return out
def cards(d,theme):
    for key,title,sub in (("building","Developer Milestone Gallery","Project building and contribution achievements"),("shipping","Engineering & Shipping Gallery","Release, package and engineering-practice achievements")):
        badges=[x for x in d["badges"] if x["group"]==key]
        rows=math.ceil(len(badges)/5);height=168+rows*202
        c=Card(1040,height,title,sub+" · self-issued snapshot milestones",theme,{})
        c.p={**c.p,**COLORS[theme]}
        c.head("ACHIEVEMENT MUSEUM / "+key.upper(),title,sub+" · self-issued, not certifications",29)
        c.css.append("@keyframes medal{to{stroke-dashoffset:-64}}")
        for i,b in enumerate(badges):
            x=28+i%5*198;y=120+i//5*202;cx=x+96;cy=y+64
            attained=b["level"] is not None;color=b["color"] if attained else "muted"
            c.rect(x,y,192,190,"surface",7,"edge",.8)
            # Shield, seal and octagon silhouettes alternate, always independent of the metric.
            if i%3==0:shape=f"M{cx} {cy-47}L{cx+42} {cy-24}V{cy+18}L{cx} {cy+45}L{cx-42} {cy+18}V{cy-24}Z"
            elif i%3==1:shape="M"+"L".join(f"{cx+46*math.cos(math.pi*j/4-math.pi/2):.3f} {cy+46*math.sin(math.pi*j/4-math.pi/2):.3f}" for j in range(8))+"Z"
            else:shape="M"+"L".join(f"{cx+(46 if j%2==0 else 39)*math.cos(math.pi*j/8-math.pi/2):.3f} {cy+(46 if j%2==0 else 39)*math.sin(math.pi*j/8-math.pi/2):.3f}" for j in range(16))+"Z"
            c.add(f'<path d="{shape}" fill="{c.c(color)}" fill-opacity=".13" stroke="{c.c(color)}" stroke-width="2"/>')
            c.circ(cx,cy,31,"panel",color,1.5)
            if attained:
                c.circ(cx,cy,36,"none",color,1.6,extra=f'class="motion" stroke-dasharray="8 8" style="animation:medal {5+i%3}s linear infinite"')
            c.t(cx,cy+5,b["symbol"],17,color,750,"middle",True,maxw=57)
            c.rect(cx-35,cy+32,70,18,"panel",3,color)
            c.t(cx,cy+44,"LEVEL "+str(b["thresholds"].index(b["level"])+1) if attained else "NOT YET",9,color,700,"middle",True)
            c.t(cx,y+125,b["title"],14,weight=700,anchor="middle",maxw=181)
            val="Unavailable" if b["value"] is None else f"{b['value']:,}"
            c.t(cx,y+144,val+" · "+b["scope"],10.3,"muted",anchor="middle",maxw=183)
            c.t(cx,y+161,"Threshold "+f"{b['level']:,}" if attained else "No qualifying snapshot",11,color,650,"middle",maxw=183)
            nxt="Top configured level" if b["next"] is None else "Next: "+f"{b['next']:,}"
            c.t(cx,y+178,nxt+(" · cached" if b["status"]=="cached" else ""),10,"muted",anchor="middle",maxw=182)
            c.add(f'<g><title>{escape(b["title"])}: {escape(b["scope"])}; value {escape(val)}; source {b["status"]}; {escape(str(b["asOf"] or "unknown date"))}</title></g>')
        bottom=120+rows*202
        c.line(f"M28 {bottom}H1012")
        c.t(28,bottom+24,f"{sum(b['level'] is not None for b in badges)} / {len(badges)} snapshot-qualified milestones",12,"green",700)
        c.t(1012,bottom+24,"Actual data · rolling thresholds can decrease",11,"muted",anchor="end")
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
                entries.append({"id":f"achievement-milestones-{key}-{theme}","name":c.title,"path":path,"theme":theme,"enhancement":"E12","subsection":f"achievement-milestones-{key}","format":"svg","generator":"generators/sections/achievement_milestones/generate.py","configuration":[],"dimensions":{"width":c.w,"height":c.h},"animation":["CSS"],"accessibility":["title","description","reduced-motion"],"external_runtime_dependencies":[],"status":"implemented"})
    manifest["assets"]=entries;outputs[manifest_path]=encode(manifest);outputs[SYSTEM/PUBLIC]=encode(d)
    lines=["# Developer Milestone Badges","","Brajesh Kumar · [brajesh31-dev](https://github.com/brajesh31-dev) · previous username brajesh31","","[Public milestone evidence](../../data/public/achievement-milestones.json)","",d["scope"],"","The existing 32 badge images and Holopin board are preserved separately. Credential artwork is not proof of certification ownership. These custom badges are computed from E10 analytics every six hours. File-presence checks do not prove that tests pass or that a repository is secure.",""]
    for key in KEYS:
        lines.extend((f'<a id="{key}"></a>',"## "+desc[key],"","| Milestone | Metric | Value | Current threshold | Next threshold |","|---|---|---:|---:|---:|"))
        for b in d["badges"]:
            if b["group"]==key:lines.append(f"| {b['title']} | {b['scope']} | {b['value'] if b['value'] is not None else 'Unavailable'} | {b['level'] if b['level'] is not None else 'Not reached'} | {b['next'] if b['next'] is not None else 'Top level'} |")
        lines.append("")
    outputs[SYSTEM/DOC]=("\n".join(lines)+"\n").encode()
    outputs[ROOT/"README.md"]=replace((ROOT/"README.md").read_bytes(),section(desc))
    for path,payload in outputs.items():write_asset(path,payload)
if __name__=="__main__":generate()
