"""Build the curated flagship gallery, native Atlas and public project records."""

import argparse
from html import escape
import json
from pathlib import Path
import re
import sys

SYSTEM=Path(__file__).resolve().parents[3]
ROOT=SYSTEM.parent
sys.path.insert(0,str(SYSTEM))
sys.path.insert(0,str(SYSTEM/"generators/sections/header"))

from generators.analytics.flagship_links import destination, verify
from generators.core.svg.builder import load_config, write_asset
from generators.sections.flagship import artwork, header_art
from header_readme import link, picture
from validation.checks.validate_svg import validate_svg

START=b"<!-- PROFILE-SYSTEM:FLAGSHIP-PROJECTS-E06:START -->"
END=b"<!-- PROFILE-SYSTEM:FLAGSHIP-PROJECTS-E06:END -->"
ABOUT=b"<!-- PROFILE-SYSTEM:ABOUT-E04:START -->"
CONFIG="config/layout/flagship-projects/projects.json"
CACHE="data/analytics/status/flagship-links.json"
PUBLIC="data/public/flagship-projects.json"
REPO="https://github.com/brajesh31-dev/brajesh31-dev"


def encode(data):
    return (json.dumps(data,ensure_ascii=False,indent=2,allow_nan=False)+"\n").encode()


def projects_from(config):
    if config["version"]!=1:
        raise ValueError("Unsupported flagship configuration version")
    projects=[p for p in config["projects"] if p["approval"]=="approved" and p["publication"]=="published"]
    ids=[p["id"] for p in projects]
    if not projects or len(ids)!=len(set(ids)) or any(not re.fullmatch(r"[a-z0-9-]+",i) for i in ids):
        raise ValueError("Invalid approved flagship identifiers")
    if [p["order"] for p in projects]!=list(range(1,len(projects)+1)):
        raise ValueError("The curated order must be explicit and consecutive")
    for p in projects:
        if (p["documentation"]!=f'documentation/seo/projects/{p["id"]}.md'
                or p["illustration"] not in artwork.ARTWORK or not p["technologies"] or not p["highlights"]):
            raise ValueError(f'Incomplete flagship project: {p["id"]}')
    return projects


def rows(projects):
    # Ten projects form two equal rails. Eleven use the approved five/six layout.
    head=5 if len(projects)>=10 else (len(projects)+1)//2
    return [projects[:head],projects[head:]] if projects[head:] else [projects]


def replace(data,rendered):
    if data.count(START)!=1 or data.count(END)!=1:
        raise ValueError("Unique E06 markers required")
    prefix,rest=data.split(START,1)
    body,end,suffix=rest.partition(END)
    if not end or not body.startswith((b"\n",b"\r\n")) or not body.endswith(b"\n") or not prefix.rstrip().endswith(b"<!-- PROFILE-SYSTEM:ENGINEERING-E05:END -->") or not suffix.lstrip().startswith(b"<!-- PROFILE-SYSTEM:PROJECT-UNIVERSE-E07:START -->"):
        raise ValueError("E06 must follow Engineering and precede the Project Universe")
    eol=b"\r\n" if body.startswith(b"\r\n") else b"\n"
    return prefix+START+eol*2+rendered.strip().encode().replace(b"\n",eol)+eol*2+END+suffix


def image(component,alt,width="100%",align=None):
    rendered=picture(component,"visual.svg",alt,width).replace("/generated/header/","/generated/flagship-projects/")
    if align:
        rendered=rendered.replace(f'width="{width}"',f'width="{width}" align="{align}"')
    return rendered


def center(children):
    return '<p align="center">'+ "".join(children)+"</p>"


def render_readme(config,projects,checks):
    heading='<a name="flagship-projects"></a>\n<h2 align="center">'+image("header","Flagship Projects", "51%")+image(
        "engineering-core",f"Layered engineering processor. {len(projects)} flagship projects.", "48%")+"</h2>"
    result=[heading,config["introduction"],center([image("category-strip","AI / ML, Full-Stack, XR / AR and Research")]),
            "### Engineering Exhibition"]
    for row in rows(projects):
        width=str(156 if len(row)<6 else 132)
        result.append(center([f'<a href="#user-content-flagship-{p["id"]}">'+image(
            f'projects/{p["id"]}/exhibition',f'{p["name"]} exhibit. Open its project entry.',width)+"</a>" for p in row]))
    result.extend((center([image("decorations/transition","")]),"### Engineering Project Atlas",
                   center([image("project-atlas",f"Curated collection, projects 01 through {len(projects):02}.")])))
    timeline=["<blockquote>"]
    for index,p in enumerate(projects):
        _,dest=destination(p,checks)
        title=link(dest,escape(p["name"]))
        technical=link(dest,image(f'projects/{p["id"]}/technical-view',
                                  f'{p["name"]}. Conceptual technical illustration. Open project.', "40%","right"))
        timeline.extend((f'<a name="flagship-{p["id"]}"></a>',
                         '<h3>'+image(f'projects/{p["id"]}/marker',f'{p["order"]:02}',"34")+" "+title+"</h3>",
                         f'<p><sub>{escape(p["category"].upper())}</sub></p>',
                         f'<p>{technical}{escape(p["description"])}</p>',
                         '<p>'+ " ".join(f"<code>{escape(x)}</code>" for x in p["technologies"])+"</p>",
                         '<p>'+escape(" · ".join(p["highlights"]))+"</p>",
                         '<p>'+link(dest,"Explore Project ↗")+"</p>",
                         '<br clear="all">'))
        if index<len(projects)-1:
            timeline.append("<hr>")
    timeline.append("</blockquote>")
    result.extend(("\n".join(timeline),center([image("decorations/closing-divider","")])))
    return "\n\n".join(result)


def public_data(identity,config,projects,checks):
    public=[]
    for p in projects:
        kind,url=destination(p,checks)
        if kind=="documentation":
            url=f'{REPO}/blob/main/profile-system/{p["documentation"]}'
        safe={k:p[k] for k in ("id","order","name","category","description","technologies","highlights",
                               "contribution","seoTitle","seoDescription","documentation")}
        safe.update(destination=url,destinationType=kind,
                    atlas=f'{identity["github_url"]}#user-content-flagship-{p["id"]}',
                    artwork=f'{REPO}/raw/main/profile-system/generated/flagship-projects/projects/{p["id"]}/technical-view/dark/visual.svg')
        public.append(safe)
    return {"version":1,"owner":identity["name"],"github":identity["github_url"],
            "portfolio":"https://brajesh31.com","introduction":config["introduction"],"projects":public}


def documents(data):
    base=SYSTEM/"documentation/seo"
    index=["# Brajesh Kumar’s flagship projects","",data["introduction"],"",
           "The curated exhibition covers AI engineering, full-stack applications, XR experiences, and technical research.",""]
    for p in data["projects"]:
        name=p["name"]
        slug=p["id"]
        index.append(f'{p["order"]}. [{name}](projects/{slug}.md) · {p["category"]}')
        text=[f"# {name}","",f'**Technical domain** · {p["category"]}',"",p["description"],"",
              "## Documented contribution","",p["contribution"],"",
              "## Technologies","",", ".join(p["technologies"]),"",
              "## Functionality and highlights","",*[f"- {x}" for x in p["highlights"]],"",
              "## Project links",""]
        if p["destinationType"]!="documentation":
            text.append(f'- [Explore project]({p["destination"]})')
        text.extend((f'- [Developer Universe project page](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/{slug}/)',
                     f'- [README Project Atlas]({p["atlas"]})',
                     f'- [Brajesh Kumar’s GitHub profile]({data["github"]})',
                     f'- [Portfolio]({data["portfolio"]})',
                     "- [Flagship project index](../flagship-projects.md)",
                     "- [Developer profile](../developer-profile.md)",
                     "- [Engineering philosophy](../engineering-philosophy.md)",
                     "- [Engineering impact](../engineering-impact.md)",
                     "- [Engineering research evidence](../../engineering/research-evidence.md)",
                     "", "The illustration is a conceptual representation of the documented components."))
        write_asset(base/f"projects/{slug}.md",("\n".join(text)+"\n").encode())
    index.extend(("", "[Developer profile](developer-profile.md) · [Engineering impact](engineering-impact.md) · "
                  "[Engineering philosophy](engineering-philosophy.md) · [Engineering research evidence](../engineering/research-evidence.md)",
                  "", "[Developer Universe project pages](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/)"))
    write_asset(base/"flagship-projects.md",("\n".join(index)+"\n").encode())


def generate(live=False):
    config=load_config(SYSTEM/CONFIG)
    projects=projects_from(config)
    identity=load_config(SYSTEM/"config/identity/developer.json")
    cache=SYSTEM/CACHE
    checks=load_config(cache) if cache.exists() else {}
    if live:
        checks=verify(projects,checks)
    readme=ROOT/"README.md"
    rendered=replace(readme.read_bytes(),render_readme(config,projects,checks))
    manifest=load_config(SYSTEM/"ASSET_MANIFEST.json")
    records=[entry for entry in manifest["assets"] if entry.get("enhancement")!="E06"]
    for theme in ("dark","light"):
        colors=load_config(SYSTEM/f"config/themes/{theme}.json")["header_e03"]

        def save(component, dims, graphic, motion=True):
            path=f"generated/flagship-projects/{component}/{theme}/visual.svg"
            write_asset(SYSTEM/path,graphic)
            validate_svg(SYSTEM/path)
            records.append({"id":f'flagship.{component.replace("/",".")}.{theme}',"enhancement":"E06",
                            "section":"flagship-projects","subsection":component.split("/")[0],
                            "component":component,"theme":theme,"path":path,
                            "generator":"generators/sections/flagship/generate.py",
                            "configuration":[CONFIG,f"config/themes/{theme}.json"],"format":"svg",
                            "dimensions":{"width":dims[0],"height":dims[1]},
                            "animation":["CSS"] if motion else [],
                            "accessibility":["title","description",*(["reduced-motion"] if motion else [])],
                            "external_runtime_dependencies":[],"status":"implemented"})

        save("header",(600,300),header_art.title(identity,colors))
        save("engineering-core",(560,300),header_art.core(len(projects),colors))
        save("category-strip",(1200,92),header_art.categories(colors))
        save("project-atlas",(1200,55),header_art.atlas_bar(len(projects),colors))
        for i,name in ((1,"transition"),(3,"closing-divider")):
            save(f"decorations/{name}",(840,30),header_art.separator(i,colors))
        for row in rows(projects):
            for i,p in enumerate(row):
                pos="single" if len(row)==1 else "first" if i==0 else "last" if i==len(row)-1 else "middle"
                base=f'projects/{p["id"]}'
                save(f"{base}/exhibition",(246,278),artwork.tile(p,colors,pos))
                save(f"{base}/technical-view",(620,352),artwork.technical(p,colors))
                save(f"{base}/marker",(44,44),header_art.marker(p,colors),False)

    data=public_data(identity,config,projects,checks)
    documents(data)
    write_asset(SYSTEM/PUBLIC,encode(data))
    if live:
        write_asset(cache,encode(checks))
    manifest["assets"]=records
    write_asset(SYSTEM/"ASSET_MANIFEST.json",encode(manifest))
    write_asset(readme,rendered)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live",action="store_true")
    generate(parser.parse_args().live)
