"""Generate E08 observatory art, public data, companion text and the README block."""
import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

SYSTEM=Path(__file__).resolve().parents[3]
ROOT=SYSTEM.parent
sys.path.insert(0,str(SYSTEM))

from generators.analytics.coding_activity import HOURLY_SOURCE, SCOPE, WEEKLY_SOURCE, next_snapshot
from generators.core.svg.builder import load_config, write_asset
from generators.sections.coding_activity import commit_clock, commit_weather, readme
from generators.sections.coding_activity.layout import Instrument
from validation.checks.validate_svg import validate_svg

CONFIG="config/layout/coding-activity/observatory.json"
PUBLIC="data/public/coding-activity.json"
DOC="documentation/seo/coding-activity.md"
FOLDER="generated/coding-activity"


def encode(data):
    return (json.dumps(data,ensure_ascii=False,indent=2,allow_nan=False)+"\n").encode()


def divider(theme,palette,config):
    card=Instrument(theme,palette,{"width":1040,"height":28},"Coding Activity divider",
                    "Two cyan signals travel toward a central diamond.")
    seconds=config["dividerSeconds"]
    card.styles.append("""
        @keyframes line-left{0%{transform:translateX(0);opacity:0}13%,82%{opacity:1}100%{transform:translateX(488px);opacity:0}}
        @keyframes line-right{0%{transform:translateX(0);opacity:0}13%,82%{opacity:1}100%{transform:translateX(-488px);opacity:0}}
    """)
    card.path("M16 14H504 M536 14H1024","cyan",1.3,'opacity=".58"')
    card.path("M520 6L528 14L520 22L512 14Z","cyan",1.5)
    for x,way in ((16,"left"),(1024,"right")):
        card.circle(x,14,2.8,"cyan",extra=f'class="motion" style="animation:line-{way} {seconds}s linear infinite"')
    return card.render()


def wakatime_profile(theme,palette):
    card=Instrument(theme,palette,{"width":520,"height":220},"WakaTime profile",
                    "Open the original WakaTime profile; no unverified coding statistics are shown.")
    card.rect(.75,.75,518.5,218.5,"instrumentSurface",10,f'stroke="{card.color("border")}"')
    card.circle(47,48,21,"none","cyan",'stroke-width="2"')
    card.path("M36 48L43 55L58 39","cyan",2.2,'stroke-linecap="round" stroke-linejoin="round"')
    card.text(81,43,"WAKATIME / SOURCE PROFILE",11,"cyan",mono=True)
    card.text(81,66,"Coding activity",24,"primaryText",weight=700)
    card.path("M28 84H492","border",1.2)
    card.text(29,112,"Brajesh Kumar · @Brajesh31",17,"primaryText",weight=700)
    card.text(29,138,"Visit WakaTime for the available public statistics.",12,"secondaryText")
    card.text(29,158,"No estimated language or time totals are displayed.",11,"secondaryText")
    card.rect(28,175,464,28,"instrumentSurface",5,f'stroke="{card.color("cyan")}"')
    card.text(260,193,"OPEN ORIGINAL WAKATIME PROFILE",10,"cyan","middle",mono=True)
    return card.render()


def docs(data,config):
    clock,weather=data["clock"],data["weather"]
    lines=[
        "# Coding Activity", "",
        "The Developer Activity Observatory shows Brajesh Kumar’s GitHub activity through Commit Clock and Commit Weather.", "",
        "[Brajesh Kumar on GitHub](https://github.com/brajesh31-dev) (brajesh31-dev, previously brajesh31) · [Portfolio](https://brajesh31.com/) · [Public activity data](../../data/public/coding-activity.json)", "",
        "## Commit Clock", "", commit_clock.description(clock,config),"",
        f"- Source: {HOURLY_SOURCE}. Scope: {SCOPE}.",
        "- The REST author filter and the returned GitHub author account must match the profile. The clock buckets the commit’s committer timestamp in Asia/Kolkata and deduplicates commit SHAs across the selected repositories.",
        f'- The reporting window contains the preceding {config["commitDays"]} complete local days. Last successful collection: {clock.get("lastSuccessfulAt","unavailable")}. State: {clock["status"]}.',
        "- Active hours count occupied hourly buckets. Equal peak counts highlight the earliest local hour.",
        "- The former daily Productive Time integration is retained in Git history; current hourly graphics use the shared E08 activity data.",
        "", "## Commit Weather","",commit_weather.description(weather),"",
        f'- Source: {WEEKLY_SOURCE}. Last successful calendar collection: {weather.get("lastSuccessfulAt","unavailable")}. State: {weather["status"]}.',
        "- Weeks use GitHub’s contribution date labels, Monday through Sunday. A week ending on or after the snapshot’s UTC date is excluded because its final day may still be incomplete.",
        "- The comparison uses counts from the latest two complete weeks. Relative change is unavailable when the previous count is zero.",
        f'- The state uses up to {config["baselineWeeks"]} weeks. The baseline is the median of earlier positive weeks, with a lower bound of one. The elevated threshold is the larger of the upper quartile and {config["weather"]["elevatedRatio"]} times the median.',
        f'- Zero activity is Quiet. Insufficient history or an isolated first positive week defaults to Clear. Two sustained high weeks are Aurora. A {config["weather"]["surgeRatio"]}× increase above both the prior week and elevated threshold is Thunderstorm. Elevated activity is Rain, near-baseline activity is Partly Cloudy, and other light positive activity is Clear.',
        "- Weather represents contribution patterns. GitHub contributions can include activity beyond commits. Rankings, coding duration and software quality use different measures.",
        "", "## Refresh and accessibility","",
        "- The profile refresh runs every six hours. A failed or invalid source preserves the last valid observation where available.",
        "- Each graphic provides theme-specific artwork, a static frame, a reduced-motion mode and text descriptions. The public JSON provides the full hourly counts and weekly dates.",
        f'- Original integrations: [WakaTime]({readme.WAKA_PROFILE}) and [Git Ranker]({readme.RANKER_PROFILE}).',
        "- The unavailable third-party WakaTime summary widget is replaced by a theme-aware link to the original profile. The existing official WakaTime activity chart is retained; no unverified totals are inferred.", "",
    ]
    return "\n".join(lines).encode()


def generate(live=False):
    config=load_config(SYSTEM/CONFIG)
    inventory=load_config(SYSTEM/"data/public/project-universe.json")
    identity=load_config(SYSTEM/"config/identity/developer.json")
    if inventory["username"]!=identity["username"]:
        raise ValueError("Coding Activity inventory identity mismatch")
    public_path=SYSTEM/PUBLIC
    previous=load_config(public_path) if public_path.exists() else {}
    graph=load_config(SYSTEM/"data/analytics/status/header-snapshot.json")["sources"].get("graphql",{})
    data=next_snapshot(previous,inventory,graph,config,datetime.now(timezone.utc),live)
    data["sources"]={"clock":HOURLY_SOURCE,"weather":WEEKLY_SOURCE}
    clock,weather=data["clock"],data["weather"]
    readme_path=ROOT/"README.md"
    manifest_path=SYSTEM/"ASSET_MANIFEST.json"
    manifest=load_config(manifest_path)
    entries=[a for a in manifest["assets"] if not a["path"].startswith(FOLDER+"/")]
    output={}
    with TemporaryDirectory() as temp:
        candidate=Path(temp)/"visual.svg"
        for theme in ("dark","light"):
            theme_file=f"config/themes/{theme}.json"
            palette=load_config(SYSTEM/theme_file)["coding_activity"]
            assets={
                "commit-clock":commit_clock.render(theme,palette,config,clock),
                "commit-weather":commit_weather.render(theme,palette,config,weather),
                "divider":divider(theme,palette,config),
                "wakatime-profile":wakatime_profile(theme,palette),
            }
            for name,content in assets.items():
                candidate.write_bytes(content)
                validate_svg(candidate)
                if len(content)>config["assetSizeLimit"]:
                    raise ValueError(f"Coding Activity asset exceeds size budget: {name}")
                path=f"{FOLDER}/{name}/{theme}/visual.svg"
                output[SYSTEM/path]=content
                width,height=(1040,28) if name=="divider" else (520,220) if name=="wakatime-profile" else (config["width"],config["height"])
                entries.append({"id":f"coding-activity-{name}-{theme}","name":name.replace("-"," ").title(),"path":path,
                                "theme":theme,"enhancement":"E08","subsection":f"coding-activity-{name}","format":"svg",
                                "generator":"generators/sections/coding_activity/generate.py","configuration":[CONFIG,theme_file],
                                "dimensions":{"width":width,"height":height},"animation":[] if name=="wakatime-profile" else ["CSS"],
                                "accessibility":["title","description","reduced-motion"],
                                "external_runtime_dependencies":[],"status":"implemented"})
    manifest["assets"]=entries
    content=readme.render(commit_clock.description(clock,config),commit_weather.description(weather))
    output[public_path]=encode(data)
    output[SYSTEM/DOC]=docs(data,config)
    output[manifest_path]=encode(manifest)
    output[readme_path]=readme.replace(readme_path.read_bytes(),content)
    for path,payload in output.items():
        write_asset(path,payload)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live",action="store_true")
    generate(parser.parse_args().live)

