"""Generate and validate the E07 public data, SVGs, and controlled README section."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import sys
from tempfile import TemporaryDirectory

SYSTEM = Path(__file__).resolve().parents[3]
ROOT = SYSTEM.parent
sys.path[:0] = [str(SYSTEM), str(SYSTEM / "generators/sections/header")]

from generators.analytics.header_sources import SourceError
from generators.analytics.project_universe import collect, selections
from generators.core.svg.builder import load_config, write_asset
from generators.components.portraits.avatar import refresh
from generators.sections.project_universe import constellation, galaxy, launch, map, metro, solar
from generators.sections.project_universe.canvas import Canvas, TITLES, reference_design
from header_readme import link, picture
from validation.checks.validate_svg import validate_svg

START = b"<!-- PROFILE-SYSTEM:PROJECT-UNIVERSE-E07:START -->"
END = b"<!-- PROFILE-SYSTEM:PROJECT-UNIVERSE-E07:END -->"
AFTER = b"<!-- PROFILE-SYSTEM:FLAGSHIP-PROJECTS-E06:END -->"
FOLDER = "generated/project-universe"
PUBLIC = "data/public/project-universe.json"
DOC = "documentation/seo/project-universe.md"
CONFIG = "config/layout/project-universe/limits.json"
COMPONENTS = {"constellation": constellation, "launch": launch, "galaxy": galaxy,
              "solar": solar, "metro": metro, "map": map, "divider": None}
EXPLANATIONS = {
    "constellation": "The newest eligible repository sits in the center. Orbit rings and signals connect repositories owned by the same account.",
    "launch": "An animated timeline shows the selected repositories in creation order, oldest first.",
    "galaxy": "Repository stars rotate with colored language arms, and star size reflects GitHub stargazers.",
    "solar": "Language planets orbit the avatar, recent repositories appear as moons, and comets represent the latest pushes.",
    "metro": "Trains travel along primary-language routes with repository stations and a shared profile interchange.",
    "map": "One avatar-centered network of selected starred, recent and language-diverse repositories, using language icons, real star counts and genuine shared-language or topic links. The full inventory is available in the accompanying documentation.",
}


def encode(value):
    return (json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n").encode()


def replace(document, section):
    before, marker, after = document.partition(AFTER)
    if not marker or document.count(AFTER) != 1:
        raise ValueError("Missing unique E06 end marker")
    eol = b"\r\n" if after.startswith(b"\r\n") else b"\n"
    if START in document or END in document:
        if (document.count(START) != 1 or document.count(END) != 1
                or not after.lstrip().startswith(START) or END not in after.split(START, 1)[1]):
            raise ValueError("Invalid E07 section boundaries")
        after = after.split(END, 1)[1]
    else:
        for title, assets in (
            ("Developer DNA", (b"developer-dna.svg",)),
            ("GitHub Network Graph & Developer Activity Timeline", (b"github-network.svg", b"developer-activity-timeline.svg")),
        ):
            pattern = rb"(?m)^## [^\r\n]*" + re.escape(title.encode()) + rb"\r?\n.*?(?=^## |\Z)"
            matches = list(re.finditer(pattern, after, re.S))
            if matches:
                if len(matches) != 1 or not all(asset in matches[0].group() for asset in assets):
                    raise ValueError(f"Unexpected legacy {title} block")
                after = after[:matches[0].start()] + after[matches[0].end():]
        after = eol * 2 + after.lstrip(b"\r\n")
    block = section.strip().encode().replace(b"\n", eol)
    return before + marker + eol * 2 + START + eol * 2 + block + eol * 2 + END + after


def repository_rows(key, data):
    if key == "solar":
        return list({r["id"]: r for r in data["moons"] + data["comets"]}.values())
    return list(reversed(data[key])) if key == "launch" else data[key]


def descriptions(key, data):
    if key == "divider":
        return ""
    if key == "solar":
        return EXPLANATIONS[key] + " Source-code bytes by language: " + ", ".join(
            f"{name} ({size:,} bytes)" for name, size in data["languages"])
    if key == "map" and len(data[key]) > 10:
        selected=map.featured(data[key])
        languages=len({r["language"] for r in selected if r["language"]})
        return EXPLANATIONS[key] + f" {len(selected)} selected repositories across {languages} primary languages, from {len(data[key]):,} eligible repositories."
    if key == "metro" and len(data[key]) > 10:
        return EXPLANATIONS[key] + f" {len(data[key]):,} repositories; complete names and links in the accompanying documentation."
    return EXPLANATIONS[key] + " Repositories: " + ", ".join(r["name"] for r in repository_rows(key, data))


def readme(data):
    # The existing E04 artwork is refreshed before E07; display it here exactly once.
    tracks = load_config(SYSTEM / "data/public/latest-repositories.json")["repositories"]
    alt = f"Developer Mixtape. {len(tracks)} latest-created public repositories: " + ", ".join(x["name"] for x in tracks) + "."
    mixtape = picture("developer-mixtape", "mixtape.svg", alt).replace("/generated/header/", "/generated/about/")
    mixtape_divider = picture("decorations/signal-divider", "divider.svg", "").replace("/generated/header/", "/generated/about/")
    lines = ["## 🌌 My Project Universe", '<p align="center"><a href="https://brajesh31-dev.github.io/brajesh31-dev/"><img src="./assets/developer-world/universe-button.svg" width="100%" alt="Explore Brajesh Kumar\'s interactive Developer Universe" /></a></p>', f'<p align="center">{link("./profile-system/documentation/seo/latest-repositories.md", mixtape)}</p>', f'<p align="center">{mixtape_divider}</p>']
    for key in COMPONENTS:
        art = picture(key, "visual.svg", descriptions(key, data)).replace("/generated/header/", f"/{FOLDER}/")
        if key != "divider":
            art = link(f"./profile-system/{DOC}#{TITLES[key].lower().replace(' ', '-')}", art)
        lines.append(f'<p align="center">{art}</p>')
    return "\n\n".join(lines)


def documentation(snapshot, data):
    lines = ["# My Project Universe", "",
             f'Animated repository visualizations for [{snapshot["displayName"]}]({snapshot["profileUrl"]}) '
             f'({snapshot["username"]}, previously brajesh31).', "",
             f'{snapshot["publicRepositoryCount"]} public repositories on GitHub. The visualization inventory covers '
             f'{data["count"]} eligible repositories with {data["stars"]} stars.', "",
             "The inventory includes the profile repository when eligible. Recent views exclude forks, archived and disabled repositories. "
             "Newness follows repository creation time. Language totals sum GitHub language bytes across eligible repositories.", ""]
    refreshed = snapshot.get("lastSuccessfulRefresh", snapshot["generatedAt"])
    status = "Retained after a failed refresh." if snapshot.get("cached") else "Complete public snapshot."
    lines.extend((f'Published snapshot verified {refreshed}. {status} An unchanged check leaves the published timestamp intact.',
                  "The graphics respect reduced-motion preferences. The links and repository details below are available independently of the animations.", "",
                  "[Interactive profile on GitHub](https://github.com/brajesh31-dev) · "
                  "[Portfolio](https://brajesh31.com/) · "
                  "[Developer Universe archive](https://brajesh31-dev.github.io/brajesh31-dev/project-universe/)", ""))
    for key in COMPONENTS:
        if key == "divider":
            continue
        lines.extend((f"## {TITLES[key]}", "", descriptions(key, data), ""))
        for repo in repository_rows(key, data):
            lines.append(f'- [{repo["name"]}]({repo["url"]}) · {repo["createdAt"][:10]} · {repo["language"] or "Unclassified"} · {repo["stars"]} stars')
            if key == "launch" and repo["description"]:
                lines.append(f'  {repo["description"].rstrip()}')
        lines.append("")
    lines.extend(("## Public inventory", "", "[Machine-readable repository snapshot](../../data/public/project-universe.json)", ""))
    for repo in sorted(snapshot["repositories"], key=lambda r: (r["createdAt"], r["id"]), reverse=True):
        titles = ", ".join(repo["languages"]) or "No detected language bytes"
        description = f' — {repo["description"].rstrip()}' if repo["description"].strip() else ""
        lines.append(f'- [{repo["name"]}]({repo["url"]}) · {repo["createdAt"][:10]} · {titles}{description}')
    lines.extend(("", "Colors use [GitHub Linguist v9.3.0](https://github.com/github-linguist/linguist/blob/v9.3.0/lib/linguist/languages.yml) when available. "
                  "Other languages use a stable theme-adjusted color. Text initials identify languages without a bundled authentic icon.", ""))
    return "\n".join(lines).encode()


def divider(c):
    c.path("M15 15H504 M536 15H1025",c.blue,1,'opacity=".4"')
    c.path("M520 6L529 15L520 24L511 15Z",c.blue)
    c.signal("M15 15H504",c.blue,3)
    c.signal("M1025 15H536",c.blue,3)


def render_assets(snapshot, data, avatar, icons):
    heights = dict(reference_design()["heights"],solar=solar.height(data),metro=metro.height(data),map=map.height(data))
    for theme in ("dark","light"):
        for key,module in COMPONENTS.items():
            canvas=Canvas(key,theme,avatar,heights[key],icons)
            if module:
                module.draw(canvas,snapshot,data)
            else:
                divider(canvas)
            yield theme,key,canvas.width,canvas.height,canvas.image(descriptions(key,data) or "Animated section divider")


def generate(live=False):
    snapshot_path = SYSTEM / PUBLIC
    previous = load_config(snapshot_path) if snapshot_path.exists() else {}
    identity = load_config(SYSTEM / "config/identity/developer.json")
    snapshot = previous
    if live:
        try:
            snapshot = collect(identity["username"], previous)
        except (SourceError, KeyError, TypeError, ValueError) as exc:
            if not previous:
                raise
            snapshot = {**previous, "cached": True}
            print(f"E07 inventory refresh unavailable ({type(exc).__name__}); retaining the complete cached snapshot.")
    if not snapshot or snapshot["username"] != identity["username"]:
        raise ValueError("A verified public E07 snapshot is required")
    data = selections(snapshot, load_config(SYSTEM / CONFIG))
    snapshot["eligibleRepositoryCount"] = data["count"]
    snapshot["eligibleRepositoryStars"] = data["stars"]
    portrait = load_config(SYSTEM / "resources/identity/avatar.json")
    if live and snapshot["avatarUrl"] != portrait.get("source"):
        portrait = refresh(snapshot["avatarUrl"], portrait)
    avatar = portrait.get("image", "")
    icons = load_config(SYSTEM / "resources/icons/platforms/about-languages.json")
    original = (ROOT / "README.md").read_bytes()
    output = {ROOT / "README.md": replace(original, readme(data)),
              SYSTEM / DOC: documentation(snapshot, data)}
    manifest_path = SYSTEM / "ASSET_MANIFEST.json"
    manifest = load_config(manifest_path)
    original_entries=manifest["assets"]
    section_at=next((i for i,a in enumerate(original_entries) if a["path"].startswith(FOLDER+"/")),len(original_entries))
    other_entries=[a for a in original_entries if not a["path"].startswith(FOLDER+"/")]
    entries=[]
    artwork_digest = hashlib.sha256()
    with TemporaryDirectory() as tmp:
        candidate = Path(tmp) / "visual.svg"
        for theme,key,width,height,content in render_assets(snapshot,data,avatar,icons):
            candidate.write_bytes(content)
            validate_svg(candidate)
            if len(content) > (1_000_000 if key in ("map", "metro") else 140_000):
                raise ValueError(f"E07 asset exceeds size budget: {key}")
            path = f"{FOLDER}/{key}/{theme}/visual.svg"
            output[SYSTEM / path] = content
            artwork_digest.update(path.encode())
            artwork_digest.update(content)
            entries.append({"id": f"project-universe-{key}-{theme}", "name": TITLES[key], "path": path, "theme": theme,
                            "enhancement": "E07", "subsection": f"project-universe-{key}",
                            "generator": "generators/sections/project_universe/generate.py",
                            "configuration": [CONFIG, "config/layout/project-universe/design.json",
                                              "config/layout/project-universe/linguist-colors.json"], "format": "svg",
                            "dimensions": {"width": width, "height": height},
                            "animation": ["CSS"], "accessibility": ["title", "description", "reduced-motion"],
                            "external_runtime_dependencies": [], "status": "implemented"})
    manifest["assets"] = other_entries[:section_at]+entries+other_entries[section_at:]
    output[manifest_path] = encode(manifest)
    snapshot["artworkSha256"] = artwork_digest.hexdigest()
    output[snapshot_path] = encode(snapshot)
    for path, content in output.items():
        write_asset(path, content)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live", action="store_true")
    generate(parser.parse_args().live)

