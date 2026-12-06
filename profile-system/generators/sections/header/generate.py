"""Collect or render the public E03 profile header from one validated snapshot."""

import argparse
import json
import sys
from datetime import datetime
from pathlib import Path

SYSTEM = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(SYSTEM))

import header_art as art
import header_cards as cards
import header_public as publication
from header_readme import present, render_header, replace_header
from generators.analytics.header_sources import collect
from generators.core.svg.builder import load_config, write_asset
from validation.checks.validate_svg import validate_svg

SNAPSHOT = "data/analytics/status/header-snapshot.json"
SOURCES = {"github", "pullRequests", "graphql", "wakatime", "githubTime", "views", "registry", "downloads"}
STATES = {"current", "failed", "pending_setup", "not_configured", "unavailable", "live_badge"}
GROUPS = ("buttons", "statistics", "dashboards", "decorations", "typing", "recent", "public", "readme")
SOURCE = "generators/sections/header/generate.py"
CONFIG_PATHS = {
    "identity": "config/identity/developer.json",
    "links": "config/identity/professional-links.json",
    "header": "config/layout/header/header.json",
    "buttons": "config/layout/header/professional-buttons.json",
    "statistics": "config/layout/header/statistics.json",
    "dashboards": "config/layout/header/dashboards.json",
    "recent": "config/layout/header/recent-activity.json",
    "typing": "config/animations/typing-animation.json",
    "dividers": "config/animations/header-dividers.json",
    "waka": "config/integrations/wakatime.json",
    "views": "config/integrations/profile-views.json",
    "componentLinks": "config/integrations/component-links.json",
    "npm": "config/integrations/npm.json",
    "achievements": "data/achievements/hackathons.json",
    "project": "data/projects/engineering-performance.json",
    "production": "data/projects/production-metrics.json",
    "logos": "resources/icons/platforms/simple-icons.json",
}


def read_settings():
    config = {key: load_config(SYSTEM / rel) for key, rel in CONFIG_PATHS.items()}
    links = config["links"]["links"]
    ids = [link[0] for link in links]
    if len(ids) != 9 or len(set(ids)) != 9 or len(config["typing"]["statements"]) != 20:
        raise ValueError("E03 requires nine buttons and twenty typing statements")
    if (len(config["header"]["introduction"]) != 4 or len(config["dividers"]) != 4
            or len(config["dashboards"]["dashboards"]) != 3
            or any(len(dashboard[3]) != 4 for dashboard in config["dashboards"]["dashboards"])
            or [len(group) for group in config["statistics"].values()] != [6, 3, 4]):
        raise ValueError("Unexpected header component counts")
    if any(len(line) > 58 or not line for line in config["typing"]["statements"]):
        raise ValueError("Typing statements exceed the fixed viewport")
    identity = config["identity"]
    for link in links:
        key = link[0]
        if key == "github":
            link[2:4] = [identity["username"], identity["github_url"]]
        elif key == "linkedin":
            link[2] = identity["name"]
        elif key == "ai-atlas":
            link[2] = link[3].rsplit("/", 1)[1]
        elif key == "wakatime":
            link[3] = f'https://wakatime.com/@{config["waka"]["account"]}'
    config["links"] = links
    for key in ("achievements", "project", "production", "waka", "views", "npm"):
        if config[key]["version"] != 1:
            raise ValueError(f"Unsupported input schema: {key}")
    return config


def validate_snapshot(snapshot):
    if snapshot["version"] != 1 or set(snapshot["sources"]) != SOURCES:
        raise ValueError("Unexpected snapshot version or source inventory")
    fields = {"source", "status", "lastAttemptedAt", "lastSuccessfulAt", "errorCategory", "data"}
    for record in snapshot["sources"].values():
        if set(record) != fields or record["status"] not in STATES:
            raise ValueError("Invalid source record")
        for key in ("lastSuccessfulAt", "lastAttemptedAt"):
            if record[key] and datetime.fromisoformat(record[key]).utcoffset() is None:
                raise ValueError("Source timestamps must include a UTC offset")
        if record["status"] == "current" and (not record["lastSuccessfulAt"] or not isinstance(record["data"], dict)):
            raise ValueError("Successful sources require data and a timestamp")


def local_records(config, snapshot):
    sources = dict(snapshot["sources"])
    labels = {
        "achievements": ("Achievement records", "developer_supplied"),
        "project": ("Project benchmarks", "unavailable"),
        "production": ("Production metrics", "unavailable"),
    }
    for key, (label, status) in labels.items():
        if key == "production" and any(config[key]["metrics"].values()):
            status = "developer_supplied"
        if key == "project" and any(
            metric and metric["verificationStatus"] == "verified"
            for project in config[key]["projects"].values() for metric in project["metrics"].values()
        ):
            status = "developer_supplied"
        sources[key] = {"source": label, "status": status, "lastAttemptedAt": None,
                        "lastSuccessfulAt": None, "errorCategory": None, "data": None}
    return {"version": snapshot["version"], "sources": sources}


def encoded(value):
    return (json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n").encode()


def render_assets(config, view, metrics, dashboards, output, only):
    records = []
    for theme in ("dark", "light"):
        theme_file = f"config/themes/{theme}.json"
        palette = load_config(SYSTEM / theme_file)["header_e03"]

        def save(component, filename, blob, dimensions, inputs, animation=False, dependencies=()):
            path = f"generated/header/{component}/{theme}/{filename}.svg"
            write_asset(output / path, blob)
            validate_svg(output / path)
            records.append({
                "id": f'header.{component.replace("/", ".")}.{theme}' + (".compact" if filename == "dashboard-compact" else ""), "enhancement": "E03",
                "section": "header", "subsection": component.split("/")[0], "component": component,
                "theme": theme, "path": path, "generator": SOURCE,
                "configuration": [theme_file, *(CONFIG_PATHS[key] for key in inputs)],
                "format": "svg", "dimensions": dict(zip(("width", "height"), dimensions, strict=True)),
                "animation": ["CSS"] if animation else [],
                "accessibility": ["title", "description", *(["reduced-motion"] if animation else [])],
                "dataDependencies": list(dependencies), "external_runtime_dependencies": [],
                "verificationStatus": "validated-svg", "status": "implemented",
            })

        if only in (None, "buttons"):
            layout = config["buttons"]
            for link in config["links"]:
                save(f"professional-buttons/{link[0]}", "button", art.button(link, palette, layout, config["logos"]),
                     (layout["width"], layout["height"]), ("identity", "links", "buttons", "logos", "waka"))
        if only in (None, "statistics"):
            for group, specs in config["statistics"].items():
                dimensions = config["header"]["metricDimensions"][group]
                for spec in specs:
                    key = spec[0]
                    save(f"statistics-badges/{group}/{key}", "card", cards.metric_card(
                        group, spec, metrics[key], palette, dimensions, config["logos"]),
                        dimensions, ("statistics", "header", "logos"),
                        dependencies=(SNAPSHOT, CONFIG_PATHS["achievements"]))
        if only in (None, "dashboards"):
            layout = config["dashboards"]
            for spec in layout["dashboards"]:
                key = spec[0]
                dependencies = {
                    "engineering-impact": (CONFIG_PATHS["achievements"], SNAPSHOT),
                    "impact-in-production": (CONFIG_PATHS["production"],),
                    "project-performance": (CONFIG_PATHS["project"],),
                }[key]
                save(f"dashboards/{key}", "dashboard", cards.dashboard(
                    spec, dashboards[key], config["identity"], palette, layout),
                    layout["canvas"], ("dashboards", "identity"), dependencies=dependencies)
                compact = layout["compact"]
                save(f"dashboards/{key}", "dashboard-compact", cards.dashboard(
                    spec, dashboards[key], config["identity"], palette, compact),
                    compact["canvas"], ("dashboards", "identity"), dependencies=dependencies)
        if only in (None, "recent"):
            layout = config["recent"]
            for index, repo in enumerate(view["recent"][:layout["limit"]], 1):
                save(f"recent-activity/repository-cards/slot-{index}", "repository",
                     cards.repository_card(repo, palette, layout), layout["canvas"], ("recent",),
                     dependencies=(SNAPSHOT,))
        if only in (None, "decorations"):
            for name, seconds in config["dividers"].items():
                save(f"decorations/{name}-divider", "divider", art.divider(name, seconds, palette),
                     (840, 24), ("dividers",), animation=True)
        if only in (None, "typing"):
            save("typing-animation", "typing", art.typing(config["typing"], palette),
                 (840, 61), ("typing",), animation=True)
    return records


def generate(*, live=False, only=None, output=SYSTEM, fixture=None):
    config = read_settings()
    snapshot_path = SYSTEM / SNAPSHOT
    if fixture and (live or output.resolve() == SYSTEM.resolve()):
        raise ValueError("Fixtures require a separate output directory and offline mode")
    snapshot = load_config(fixture or snapshot_path) if (fixture or snapshot_path.exists()) else {}
    if live:
        snapshot = collect(SYSTEM, snapshot)
    validate_snapshot(snapshot)
    public = local_records(config, snapshot)
    view = present(config, public, config["achievements"], config["project"], config["production"])
    pages, metrics, dashboards = publication.build(config, public, view)
    if only in (None, "public"):
        for name, page in pages.items():
            write_asset(output / f"data/public/{name}.json", encoded(page))
            write_asset(output / f"documentation/seo/{name}.md", publication.markdown(page).encode())
    readme_path = SYSTEM.parent / "README.md"
    readme = None
    if only in (None, "readme"):
        readme = replace_header(readme_path.read_bytes(), render_header(config, view, metrics, dashboards))
    records = render_assets(config, view, metrics, dashboards, output, only)
    if only is None:
        manifest = load_config(SYSTEM / "ASSET_MANIFEST.json")
        manifest["assets"] = [asset for asset in manifest["assets"] if asset.get("enhancement") != "E03"] + records
        write_asset(output / "ASSET_MANIFEST.json", encoded(manifest))
    if readme is not None:
        destination = readme_path if output.resolve() == SYSTEM.resolve() else output / "README.md"
        write_asset(destination, readme)
    if live:
        write_asset(output / SNAPSHOT, encoded(snapshot))
        for record in snapshot["sources"].values():
            print(f'{record["source"]}: {record["status"]}')


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live", action="store_true", help="Refresh the public snapshot before rendering")
    parser.add_argument("--only", choices=(*GROUPS, "data"), help="Select a rendering group or only collect data")
    parser.add_argument("--output", type=Path, default=SYSTEM, help="Write to a separate directory for previews")
    parser.add_argument("--fixture", type=Path, help="Use a fixture in an isolated preview build")
    args = parser.parse_args()
    if args.only == "data" and not args.live:
        parser.error("--only data requires --live")
    generate(live=args.live, only=args.only, output=args.output, fixture=args.fixture)
