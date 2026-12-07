"""Generate the About Me section from the shared public GitHub snapshot."""

import argparse
from html import escape
import json
from pathlib import Path
import sys

SYSTEM = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(SYSTEM))
sys.path.insert(0, str(SYSTEM / "generators/sections/header"))

from generators.components.portraits.avatar import refresh
from generators.core.svg.builder import load_config, node, serialize, write_asset
from generators.sections.about import about_art as art, mindset, mixtape
from header_readme import link, picture
from validation.checks.validate_svg import validate_svg

START = b"<!-- PROFILE-SYSTEM:ABOUT-E04:START -->"
END = b"<!-- PROFILE-SYSTEM:ABOUT-E04:END -->"
LAYOUT = "config/layout/about/about-section.json"
SNAPSHOT = "data/analytics/status/header-snapshot.json"
CACHE = "resources/identity/avatar.json"
LINKS = "config/integrations/component-links.json"
DIVIDER_PATHS = (
    "M3 16H312l10-8h75l13 8 10-10 10 10-10 10-10-10h104l10-8h45l10 8h258",
    "M3 16H837",
    "M3 16H343l9-5 8 5h38l8-10 14 20 12-12h47l9 4h349",
    "M3 16H350l8-3h22l8 7 10-14 12 20 14-13 10 4h404",
)


def encoded(data):
    return (json.dumps(data, ensure_ascii=False, indent=2, allow_nan=False) + "\n").encode()


def replace_about(source, replacement):
    if source.count(START) != 1 or source.count(END) != 1:
        raise ValueError("Expected exactly one About Me marker pair")
    left, tail = source.split(START)
    old, end, right = tail.partition(END)
    if not end or not old.startswith((b"\n", b"\r\n")) or not old.endswith(b"\n"):
        raise ValueError("Incorrect About Me marker order or layout")
    eol = b"\r\n" if old.startswith(b"\r\n") else b"\n"
    return left + START + eol*2 + replacement.strip().encode().replace(b"\n",eol) + eol*2 + END + right


def divider(index, seconds, theme):
    root, defs = art.frame((840,32), "Engineering divider", "Decorative animated signal.", theme)
    root.remove(root.find("rect"))
    style = ".pulse{animation:sweep "+str(seconds)+"s linear infinite}"+art.CSS
    node(defs,"style",style)
    art.line(root,DIVIDER_PATHS[index],"url(#edge)",1.4)
    for x in ((322,420,522),(420,),(352,420,488),(358,420,488))[index]:
        art.circle(root,x,16,2.6,theme["cyan"],class_="glow")
    art.line(root,"M-30 16H-10",theme["cyan"],2.6,class_="sweep",style=f"--travel:875px;--speed:{seconds}s")
    return serialize(root)


def presentation(config, identity, github, graph):
    portfolio = "brajesh31.com"
    keys = {"Languages": " · ".join(x["name"] for x in github.get("languages", [])[:5]),
            "GitHub Since": github.get("createdAt"), "Contact": portfolio}
    return {
        "rows": [[key, value or keys.get(key) or "Unavailable"] for key, value in config["rows"]],
        "stats": [["Public repositories", github.get("repositories")], ["Contributions", graph.get("total")],
                  ["Total stars", github.get("stars")], ["Followers", github.get("followers")],
                  ["Active days", graph.get("activeDays")]],
        "portfolio": portfolio,
    }


def write_public(output, identity, cfg, current, tracks, graph, values, avatar):
    base = {"schemaVersion":1,"developer":identity["name"],"github":identity["username"]}
    pages = {
        "latest-repositories": {**base,"lastSuccessfulAt":current,"selection":"Public owned non-forks, newest created first",
                                "repositories":tracks},
        "contribution-calendar": {**base,"scope":"Trailing 365 UTC dates for totals; latest 364 dates for 52 seven-day bins",
                                  **graph},
        "developer-passport": {**base,"emblem":"BK","creativeIdentity":"Beyond the Code","rows":cfg["passport"],
                               "stamps":["Think","Create","Evolve"]},
        "engineering-mindset": {**base,"modules":[dict(zip(("category","heading","accent","philosophy","description","process"),m))
                                                 for m in cfg["modules"]]},
        "developer-identity": {**base,**values,"avatarSource":avatar["source"] if avatar else None,
                              "avatarSha256":avatar["sha256"] if avatar else None},
    }
    for name,page in pages.items():
        write_asset(output/f"data/public/{name}.json",encoded(page))

    def write(name, lines):
        write_asset(output/f"documentation/seo/{name}.md",("\n".join(lines)+"\n").encode())

    playlist=["# Brajesh Kumar’s latest created repositories","",
              f"{len(tracks)} eligible repositories. Newest creation date first. Private, archived, disabled, forked and configured exclusions are omitted.",
              f"\nLast successful GitHub refresh {current or 'unavailable'}.",""]
    for i,repo in enumerate(tracks,1):
        description=escape(repo["description"] or "No repository description supplied.").replace("[","&#91;").replace("]","&#93;")
        playlist.extend((f'{i}. [{escape(repo["name"])}]({repo["url"]}) · {repo["createdAt"][:10]} · '
                         f'{repo["language"] or "Language unlisted"} · {repo["stars"]:,} stars',f"   {description}"))
    write("latest-repositories",playlist)
    write("developer-passport",["# Developer Passport","",f'{identity["name"]} · Beyond the Code · Creator ID BK',"",
                                *[f"- **{k}** · {v}" for k,v in cfg["passport"]],
                                "", "Think · Create · Evolve. Create without limits."])
    write("engineering-philosophy",["# Engineering Mindset","",
                                    *[f"## {m[1]}\n\n**{m[3]}** {m[4]}\n\n{m[5]}\n" for m in cfg["modules"]],
                                    "Think beyond boundaries. Build with purpose.","",
                                    "Explore continuously. Create fearlessly. Evolve endlessly."])
    write("contribution-activity",["# GitHub contribution activity","",
                                    f'Trailing window {graph.get("from","unavailable")} through {graph.get("to","unavailable")}.',
                                    f'Total contributions {graph.get("total","unavailable")}. Active days {graph.get("activeDays","unavailable")}.',
                                    "", "The cassette shows the most recent 52 consecutive seven-day bins, including the current UTC date.",
                                    f'Weekly data {"available" if graph.get("weekly") is not None else "unavailable"}.',
                                    "", "[Weekly counts and scope](../../data/public/contribution-calendar.json)"])


def generate(update_avatar=False):
    cfg = load_config(SYSTEM/LAYOUT)
    identity_cfg = load_config(SYSTEM/"config/identity/developer.json")
    sources = load_config(SYSTEM/SNAPSHOT)["sources"]
    github = sources["github"]["data"] or {}
    graph = sources["graphql"]["data"] or {}
    cache = SYSTEM/CACHE
    avatar = load_config(cache) if cache.exists() else None
    if update_avatar:
        avatar = refresh(github.get("avatarUrl"), avatar)
        if avatar:
            write_asset(cache, encoded(avatar))
    current = sources["github"]["lastSuccessfulAt"]
    year= (current or "2026")[:4]
    values = presentation(cfg,identity_cfg,github,graph)
    tracks = github.get("latestCreated", [])
    logos=load_config(SYSTEM/"resources/icons/platforms/about-languages.json")
    manifest = load_config(SYSTEM/"ASSET_MANIFEST.json")
    records = [r for r in manifest["assets"] if r.get("enhancement") != "E04"]
    pairs=[]
    links=load_config(SYSTEM/LINKS)["about"]
    layouts={
        "developer-identity":lambda t,d: art.identity(cfg,t,avatar,identity_cfg,values,d),
        "developer-passport":lambda t,d: art.passport(cfg,t,d),
        "developer-mixtape":lambda t,d: mixtape.render(cfg,t,avatar,identity_cfg,tracks,graph,year,d,logos),
        "engineering-mindset":lambda t,d: mindset.render(cfg,t,d),
    }
    alts=[
        f'{identity_cfg["name"]}, Developer Identity Studio. '+". ".join(f'{k} {v if v is not None else "Unavailable"}' for k,v in values["stats"]) + ".",
        "Developer Passport. Beyond the Code. Think, Create, Evolve.",
        f'Developer Mixtape. {len(tracks)} latest-created public repositories: '+", ".join(x["name"] for x in tracks)+".",
        "Engineering Mindset. Explore, Engineer, Create, Evolve.",
    ]

    def save(component, name, dimensions, theme, blob, inputs):
        path=f"generated/about/{component}/{theme}/{name}.svg"
        write_asset(SYSTEM/path,blob)
        validate_svg(SYSTEM/path)
        records.append({"id":f'about.{component.replace("/",".")}.{theme}',"enhancement":"E04","section":"about",
                        "subsection":component.split("/")[0],
                        "component":component,"theme":theme,"path":path,"generator":"generators/sections/about/generate.py",
                        "configuration":[LAYOUT, f"config/themes/{theme}.json"],"dataDependencies":inputs,
                        "format":"svg","dimensions":{"width":dimensions[0],"height":dimensions[1]},
                        "animation":["CSS"],"accessibility":["title","description","reduced-motion"],
                        "external_runtime_dependencies":[],"status":"implemented"})

    for index,(component,name,w,h) in enumerate(cfg["components"]):
        divider_id, seconds = cfg["dividers"][index]
        for theme in ("dark","light"):
            style = load_config(SYSTEM/f"config/themes/{theme}.json")["header_e03"]
            inputs = [SNAPSHOT] if index in (0,2) else []
            if inputs and avatar:
                inputs.append(CACHE)
            save(component,name,(w,h),theme,layouts[component](style,(w,h)),inputs)
            save(f"decorations/{divider_id}","divider",(840,32),theme,divider(index,seconds,style),[])
        dest=links[component]
        if not dest.startswith("https://"):
            dest="./profile-system/documentation/seo/"+dest
        graphic=picture_at(component,name+".svg",alts[index])
        decorative=picture_at(f"decorations/{divider_id}","divider.svg","")
        # Mixtape and its divider are generated here but displayed with the E07 repository collection.
        if component != "developer-mixtape":
            pairs.extend((f'<p align="center">{link(dest,graphic)}</p>',f'<p align="center">{decorative}</p>'))
    readme = SYSTEM.parent/"README.md"
    replacement="\n\n".join(["## 👨🏻‍💻 About Me", "### 🚀 Executive Summary", *cfg["summary"], *pairs])
    write_asset(readme,replace_about(readme.read_bytes(),replacement))
    manifest["assets"]=records
    write_asset(SYSTEM/"ASSET_MANIFEST.json",encoded(manifest))
    write_public(SYSTEM,identity_cfg,cfg,current,tracks,graph,values,avatar)


def picture_at(component, filename, alt):
    return picture(component, filename, alt).replace("/generated/header/","/generated/about/")


if __name__ == "__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--refresh-avatar",action="store_true")
    generate(parser.parse_args().refresh_avatar)
