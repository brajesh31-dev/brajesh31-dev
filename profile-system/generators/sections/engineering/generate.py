"""Generate the controlled Engineering profile and public evidence equivalents."""

import argparse
import hashlib
from html import escape
import json
from pathlib import Path
import sys

SYSTEM=Path(__file__).resolve().parents[3]
ROOT=SYSTEM.parent
sys.path.insert(0,str(SYSTEM))
sys.path.insert(0,str(SYSTEM/"generators/sections/header"))

from generators.analytics.engineering_evidence import collect
from generators.core.svg.builder import load_config, write_asset
from generators.sections.engineering import diagrams, pipeline
from header_readme import link,picture
from validation.checks.validate_svg import validate_svg

START=b"<!-- PROFILE-SYSTEM:ENGINEERING-E05:START -->"
END=b"<!-- PROFILE-SYSTEM:ENGINEERING-E05:END -->"
LAYOUT="config/layout/engineering/engineering-section.json"
THEME="header_e03"
ORIGINAL="config/layout/engineering/original-content.json"
TEMPLATE="generators/sections/engineering/templates/original-engineering-content.html"
LOGOS="resources/icons/platforms/engineering-logos.json"
SNAPSHOT="data/analytics/status/header-snapshot.json"
CACHE="data/analytics/status/engineering-snapshot.json"


def dump(data):
    return (json.dumps(data,ensure_ascii=False,indent=2,allow_nan=False)+"\n").encode()


def check_original():
    policy=load_config(SYSTEM/ORIGINAL)
    source=(SYSTEM/TEMPLATE).read_bytes()
    if hashlib.sha256(source).hexdigest()!=policy["templateSha256"]:
        raise ValueError("Original engineering HTML changed")
    for file,sha in policy["assets"].items():
        if hashlib.sha256((ROOT/file).read_bytes()).hexdigest()!=sha:
            raise ValueError(f"Original image changed: {file}")
    return source


def replace_section(data,new):
    if data.count(START)!=1 or data.count(END)!=1:
        raise ValueError("Expected a unique E05 marker pair")
    prefix,rest=data.split(START,1)
    body,marker,suffix=rest.partition(END)
    if not marker or not body.startswith((b"\n",b"\r\n")) or not body.endswith(b"\n"):
        raise ValueError("Invalid E05 marker boundaries")
    eol=b"\r\n" if body.startswith(b"\r\n") else b"\n"
    return prefix+START+eol*2+new.strip().replace(b"\n",eol)+eol*2+END+suffix


def picture_at(name,file,alt="",width="100%"):
    return picture(name,file+".svg",alt,width).replace("/generated/header/","/generated/engineering/")


def native(content):
    return f'<p align="center">\n  {" ".join(content)}\n</p>'


def local_doc(slug):
    return "./profile-system/documentation/engineering/"+slug+".md"


def evidence_records(identity, snapshot, gathered, config):
    username=identity["username"]
    profile=identity["github_url"]
    repo=f"{profile}/{username}"
    github=snapshot["sources"]["github"]["data"] or {}
    packages=(snapshot["sources"]["registry"]["data"] or {}).get("packages", [])
    release=(gathered.get("releases") or {}).get("data")
    runs=(gathered.get("workflows") or {}).get("data")
    public={r["name"]:r for field in ("latestCreated","recent") for r in github.get(field,[])}
    projects=[public[k] for k in ("FailureLens-AI","AirKey-Vision") if k in public]
    destinations=[repo+"/actions",repo+"/tree/main/profile-system/validation",
                  profile+"?tab=repositories",f"https://{username}.github.io/{username}/",
                  local_doc("public-releases"),local_doc("published-packages"),
                  repo+"/tree/main/profile-system/documentation/engineering",local_doc("research-evidence")]
    statuses=[
        "Public Actions history available." if runs is not None else "Public Actions entry point.",
        "Repository validation suites and scope checks.",
        "Public owned repositories.",
        "Public GitHub Pages deployment.",
        ("Public releases verified." if release else "No published releases found in the verified scope."
         if release is not None else "Release evidence unavailable."),
        "Registry-verified npm packages." if packages else "No verified package data currently available.",
        "Public architecture, implementation and maintenance documentation.",
        "Public project evidence. Publication and benchmark claims require independent sources.",
    ]
    cards=[{"id":row[0],"category":row[1],"title":row[2],"description":row[3],"accent":row[4],
            "destination":url,"scope":status} for row,url,status in zip(config,destinations,statuses,strict=True)]
    return {"cards":cards,"releases":release,"workflows":runs,"packages":packages,"research":projects,
            "releasesFreshness":{k:v for k,v in (gathered.get("releases") or {}).items() if k!="data"},
            "workflowsFreshness":{k:v for k,v in (gathered.get("workflows") or {}).items() if k!="data"}}


def public_documents(identity,cfg,evidence):
    base={"schemaVersion":1,"developer":identity["name"],"github":identity["username"]}
    section_names=["What I Work On","How I Build",*[row[1] for row in cfg["sections"]],"Engineering in Practice"]
    data={"engineering-profile":{**base,"originalTemplate":TEMPLATE,"sections":section_names,
                                 "scope":"Conceptual frameworks and verified public engineering evidence."},
          "system-design":{**base,**cfg["design"]},"delivery-pipeline":{**base,**cfg["delivery"],
            "scope":"Illustrative reference architecture; not production telemetry."},
          "security-framework":{**base,"practices":cfg["security"]},
          "innovation-framework":{**base,"stages":cfg["innovation"]},
          "decision-framework":{**base,"factors":cfg["decisions"]},
          "engineering-evidence":{**base,**evidence}}
    for key,value in data.items():
        write_asset(SYSTEM/f"data/public/{key}.json",dump(value))
    directory=SYSTEM/"documentation/engineering"

    def write(name,lines):
        write_asset(directory/f"{name}.md",("\n".join(lines).rstrip()+"\n").encode())

    def safe(value):
        return escape(str(value)).replace("[","&#91;").replace("]","&#93;")

    def bullets(rows):
        return [f"- **{safe(r[0])}** · {safe(r[1])}" for r in rows]

    write("how-i-design",["# How I Design", "",
                         "Brajesh Kumar’s conceptual system-design blueprint links requirements to technical layers and expected design outcomes.",
                         "", "## Inputs", "", *bullets(cfg["design"]["inputs"]), "", "## Layers", "",
                         *[f"- **{r[0]}** · "+", ".join(r[2:]) for r in cfg["design"]["layers"]],
                         "", "## Outputs","",*bullets(cfg["design"]["outputs"]),
                         "", " → ".join(cfg["design"]["workflow"])])
    for filename,title,description,key in (
        ("how-i-secure","How I Secure","Defense in depth applies prevention, detection, response and recovery.", "security"),
        ("how-i-innovate","How I Innovate","A research and innovation cycle from identifying a problem through applying results.", "innovation"),
        ("how-i-make-decisions","How I Make Decisions","Design decisions weigh qualitative trade-offs in context.", "decisions"),
    ):
        write(filename,[f"# {title}","",description,"",*bullets(cfg[key])])
    release=evidence["releases"]
    release_lines=["# Public GitHub releases","",evidence["cards"][4]["scope"],""]
    if release:
        release_lines.extend(f'- [{safe(item["repository"])} {safe(item["tag"])}](<{item["url"]}>) · {safe(item["publishedAt"][:10])}'
                             for item in release)
    release_lines.extend(("", "Scope is published releases from eligible owned public non-fork repositories, including prereleases without drafts."))
    write("public-releases",release_lines)
    write("published-packages",["# Verified published packages","",evidence["cards"][5]["scope"],"",
                               *[f'- [{safe(x["name"])}](https://www.npmjs.com/package/{x["name"]}) · [Registry evidence](<{x["evidence"]}>)'
                                 for x in evidence["packages"]]])
    write("research-evidence",["# Public applied research and experiments","",
                              "These public repositories provide project and prototype evidence. The links do not establish a publication or benchmark.",
                              "",*[f'- [{safe(x["name"])}](<{x["url"]}>) · {safe(x["description"])}' for x in evidence["research"]]])
    write("engineering-in-practice",["# Engineering in Practice","",*[
        f'- **{card["category"]}** · {card["scope"]}' for card in evidence["cards"]],
        "", "## Recent completed public workflow runs","",
        *[f'- [{safe(run["name"])}](<{run["url"]}>) · {safe(run["conclusion"])} · {run["updatedAt"][:10]}'
           for run in (evidence["workflows"] or [])],
        "", "[Public releases](public-releases.md) · [Published packages](published-packages.md) · [Research evidence](research-evidence.md)"])
    ship=(directory/"gitops-interpretation.md").read_text(encoding="utf8").strip()
    lines=["# How I Ship","",ship,"","## Sixteen stages","",
           "| Stage | Name | Technology and scope |","| --- | --- | --- |"]
    lines.extend(f"| {i:02} | {title} | {first} · {second} |"
                 for i,(title,first,second,_,_) in enumerate(cfg["delivery"]["stages"],1))
    lines.extend(("","## Cluster targets and application integration","",
                  *[f"- **{name}** · {service}" for service,name,_,_ in cfg["delivery"]["cloud"]]))
    write("how-i-ship",lines)


def generate(live=False):
    original=check_original()
    cfg=load_config(SYSTEM/LAYOUT)
    identity=load_config(SYSTEM/"config/identity/developer.json")
    snapshot=load_config(SYSTEM/SNAPSHOT)
    logos=load_config(SYSTEM/LOGOS)
    cache=SYSTEM/CACHE
    gathered=load_config(cache) if cache.exists() else {}
    if live:
        gathered=collect(identity["username"],snapshot,gathered)
    evidence=evidence_records(identity,snapshot,gathered,cfg["evidence"])
    manifest=load_config(SYSTEM/"ASSET_MANIFEST.json")
    records=[r for r in manifest["assets"] if r.get("enhancement")!="E05"]
    build=(
        lambda t,ds:diagrams.design(cfg["design"],t,ds),
        lambda t,ds:pipeline.render(cfg["delivery"],t,logos,ds),
        lambda t,ds:diagrams.radial(cfg["security"],t,ds),
        lambda t,ds:diagrams.innovate(cfg["innovation"],t,ds),
        lambda t,ds:diagrams.radial(cfg["decisions"],t,ds,True),
    )
    alts=("System architecture blueprint with four inputs, five technical layers and four outcomes.",
          "Sixteen-stage three-dimensional GitOps reference, with serpentine CI and delivery, SLO verification, promotion and conditional rollback.",
          "Defense-in-depth architecture with a secure core and eight connected practices.",
          "Eight-stage research lab with notes, connected experimental models and an innovation core.",
          "Decision engine connecting eight engineering trade-off criteria.")
    for theme in ("dark","light"):
        palette=load_config(SYSTEM/f"config/themes/{theme}.json")[THEME]

        def save(component,name,dimensions,svg,dependencies=()):
            path=f"generated/engineering/{component}/{theme}/{name}.svg"
            write_asset(SYSTEM/path,svg)
            validate_svg(SYSTEM/path)
            w,h=dimensions
            records.append({"id":f'engineering.{component.replace("/",".")}.{theme}',"enhancement":"E05",
                            "section":"engineering","subsection":component.split("/")[0],"component":component,
                            "theme":theme,"path":path,"generator":"generators/sections/engineering/generate.py",
                            "configuration":[LAYOUT,f"config/themes/{theme}.json"],"dataDependencies":list(dependencies),
                            "format":"svg","dimensions":{"width":w,"height":h},"animation":["CSS"],
                            "accessibility":["title","description","reduced-motion"],"external_runtime_dependencies":[],
                            "status":"implemented"})

        for i,(component,_,name,w,h) in enumerate(cfg["sections"]):
            save(component,name,(w,h),build[i](palette,(w,h)),(LOGOS,) if i==1 else ())
        for i,item in enumerate(cfg["evidence"]):
            card=evidence["cards"][i]
            save("engineering-in-practice/"+item[0],"evidence",(285,235),
                 diagrams.evidence_card(i,item,palette,card["destination"],card["scope"]),(SNAPSHOT,))
        for i,(name,left,right) in enumerate(cfg["dividers"]):
            save("decorations/"+name,"divider",(840,30 if i<6 else 52),diagrams.divider(i,name,left,right,palette))

    def separator(index):
        name=cfg["dividers"][index][0]
        return native([picture_at("decorations/"+name,"divider",
                                  "Explore the engineering behind the code." if index==6 else "")])

    parts=[separator(0)]
    for index,(component,heading,name,*_) in enumerate(cfg["sections"]):
        parts.extend((f"## {heading}",native([link(local_doc(component),picture_at(component,name,alts[index]))]),
                      separator(index+1)))
    parts.extend(("## Engineering in Practice",
                  '<p align="center"><code>engineering / proof-of-work</code> · <strong>PUBLIC EVIDENCE</strong></p>'))
    cards=[link(card["destination"],picture_at("engineering-in-practice/"+card["id"],"evidence",
                                              f'{card["category"]} · {card["title"]}. {card["scope"]}',"24%"))
           for card in evidence["cards"]]
    parts.extend((native(cards[:4]),native(cards[4:]),separator(6)))
    readme=ROOT/"README.md"
    write_asset(readme,replace_section(readme.read_bytes(),original+b"\n"+"\n\n".join(parts).encode()))
    manifest["assets"]=records
    write_asset(SYSTEM/"ASSET_MANIFEST.json",dump(manifest))
    if live:
        write_asset(cache,dump(gathered))
    public_documents(identity,cfg,evidence)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live",action="store_true")
    generate(parser.parse_args().live)
