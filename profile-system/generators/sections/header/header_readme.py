"""Native GitHub README presentation for the controlled E03 block."""

from datetime import date, datetime, timedelta
from html import escape
import re
from header_cards import dashboard_description, metric_description, repository_description
from urllib.parse import urlencode, urlsplit

START = b"<!-- PROFILE-SYSTEM:HEADER-E03:START -->"
END = b"<!-- PROFILE-SYSTEM:HEADER-E03:END -->"


def replace_header(original, text):
    if original.count(START) != 1 or original.count(END) != 1:
        raise ValueError("Expected exactly one E03 start and end marker")
    before, tail = original.split(START, 1)
    between, end, after = tail.partition(END)
    if not end or not between.startswith((b"\n", b"\r\n")) or not between.endswith(b"\n"):
        raise ValueError("Misordered or malformed E03 markers")
    eol = b"\r\n" if between.startswith(b"\r\n") else b"\n"
    return before + START + eol + eol + text.strip().encode().replace(b"\n", eol) + eol + eol + END + after


def link(url, inner):
    parts = urlsplit(url)
    local = re.fullmatch(r"\./profile-system/documentation/[a-z0-9_/-]+\.md(?:#[a-z0-9_-]+)?", url)
    if not local and (parts.scheme != "https" or not parts.hostname or parts.username or parts.password):
        raise ValueError("Expected a public HTTPS link")
    return f'<a href="{escape(url, quote=True)}">{inner}</a>'


def picture(component, filename, alt="", width="100%"):
    base = f"./profile-system/generated/header/{component}"
    return (f'<picture><source media="(prefers-color-scheme: dark)" srcset="{base}/dark/{filename}">'
            f'<source media="(prefers-color-scheme: light)" srcset="{base}/light/{filename}">'
            f'<img src="{base}/dark/{filename}" width="{width}" alt="{escape(alt, quote=True)}"></picture>')


def external_badge(url, alt):
    return f'<img src="{escape(url, quote=True)}" alt="{escape(alt, quote=True)}">'


def hour_minutes(seconds):
    hours, minutes = divmod(seconds // 60, 60)
    return f"{hours:,} h {minutes:02d} min"


def elapsed(start, end):
    months = (end.year - start.year)*12 + end.month - start.month - (end.day < start.day)
    years, months = divmod(max(months, 0), 12)
    return f"{years} y {months} mo"


def source_state(record, at, fresh):
    status = record["status"]
    last = record["lastSuccessfulAt"]
    if last and (status == "failed" or datetime.fromisoformat(at)-datetime.fromisoformat(last) > fresh):
        return "stale"
    return status


def component_destination(config, metric, record):
    target = config["componentLinks"]["metrics"][metric]
    username = config["identity"]["username"]
    if target.startswith("?"):
        return config["identity"]["github_url"] + target
    if target == "wakatime":
        return config["waka"].get("profileUrl", "https://wakatime.com/@" + config["waka"]["account"])
    if target == "pull-requests":
        query = f"author:{username} is:pr is:public"
        period = record["measurementPeriod"]
        if period:
            query += f' created:{period["from"]}..{period["through"]}'
        return "https://github.com/search?" + urlencode({"q": query, "type": "pullrequests"})
    return "./profile-system/documentation/seo/" + target


def render_header(config, presentation, metrics, dashboards):
    identity, settings, links = (config[key] for key in ("identity", "header", "links"))
    sections = [f'# Hey, I\'m {identity["name"]} 👋',
                "\n>\n".join(f"> {line}" for line in settings["introduction"])]

    def center(items):
        return '<p align="center">\n  ' + "\n  ".join(items) + '\n</p>'

    def divider(key):
        return center([picture(f"decorations/{key}-divider", "divider.svg")])

    buttons = [link(url, picture(f"professional-buttons/{key}", "button.svg", f"{label} · {handle}", "32%"))
               for key, label, handle, url, _, _ in links]
    sections.extend(center(buttons[i:i+3]) for i in range(0, len(buttons), 3))
    sections.append(divider("diamond"))
    headings = ("GitHub & Open-Source Activity", "Developer Experience & Activity",
                "Achievements & Developer Ecosystem")
    for (group, specs), title in zip(config["statistics"].items(), headings, strict=True):
        sections.append(f"## {title}")
        # The engineering-impact dashboard presents the same four achievement metrics.
        if group == "achievements":
            continue
        columns = 3
        width = "24%" if columns == 4 else "32%"
        cards = [link(component_destination(config, key, metrics[key]),
                      picture(f"statistics-badges/{group}/{key}", "card.svg", metric_description(metrics[key]), width))
                 for key, *_ in specs]
        sections.extend(center(cards[i:i+columns]) for i in range(0, len(cards), columns))
        if group == "github":
            sections.append(center([link(identity["github_url"], external_badge(
                config["views"]["badge"], "Live Komarev profile badge requests"))]))
        if group == "developer-activity" and metrics["wakatime"]["value"] is None:
            waka_url = config["waka"].get("profileUrl", "https://wakatime.com/@" + config["waka"]["account"])
            badge = "https://wakatime.com/badge/user/" + config["waka"]["account"] + ".svg"
            sections.append(center([link(waka_url, external_badge(badge, "Official WakaTime accumulated coding duration"))]))
    sections.append(divider("circuit"))
    for key, _, _, _ in config["dashboards"]["dashboards"]:
        dest = "./profile-system/documentation/seo/" + config["componentLinks"]["dashboards"][key]
        art = picture(f"dashboards/{key}", "dashboard.svg",
                      dashboard_description(identity, dashboards[key]))
        sections.append(center([link(dest, art) if key == "engineering-impact" else art]))

    sections.extend((divider("pulse"), "## Recently Updated Projects"))
    recent = presentation["recent"][:config["recent"]["limit"]]
    if recent:
        cards = [link(repo["url"], picture(f"recent-activity/repository-cards/slot-{index}", "repository.svg",
                                         repository_description(repo), "32%"))
                 for index, repo in enumerate(recent, 1)]
        sections.append(center(cards))
    sections.append(center([link(identity["github_url"] + "?tab=repositories", "Explore all repositories")]))
    sections.extend((divider("signal"),
                     center([picture("typing-animation", "typing.svg",
                                     "Think · Build · Innovate · Ship. " + config["typing"]["statements"][0])])))
    return "\n\n".join(sections)
def present(config, snapshot, achievements, project, production):
    sources = snapshot["sources"]

    def data(key):
        return sources[key]["data"] or {}

    github = data("github")
    pull = data("pullRequests")
    graph = data("graphql")
    waka = data("wakatime")
    active = data("githubTime")
    packages = data("registry").get("packages")
    downloads = data("downloads")
    # Keep the last complete verified total, but never describe its inventory as current.
    download_mismatch = bool(downloads and packages is not None and
                             sorted(p["name"] for p in packages) != downloads.get("packages"))
    events = [event for event in achievements["events"] if event["publicationStatus"] == "publish"]
    awards = [event["awardCategory"] for event in events if event["achievementType"] == "award"]
    wins = awards.count("win") + awards.count("track-win")
    runners, thirds = awards.count("runner-up"), awards.count("third")
    participation = len(events)-len(awards)
    window = config["npm"]["primaryWindow"]
    npm_total = downloads.get("totals", {}).get(str(window))
    waka_value = (hour_minutes(waka["seconds"]) if waka else
                  "Official badge")
    latest = sources["github"]["lastSuccessfulAt"]
    date_label = github.get("createdAt")
    values = {
        "followers": github.get("followers"), "repositories": github.get("repositories"),
        "profile-views": None,
        "total-stars": github.get("stars"), "contributions": graph.get("total"),
        "pull-requests": pull.get("total"), "wakatime": waka_value, "github-since": date_label,
        "github-time": hour_minutes(active["seconds"]) if active else
        ("Tracking unavailable" if sources["githubTime"]["status"] == "failed" else "Tracking not configured"),
        "hackathon-awards": len(awards), "hackathons": len(events),
        "npm-packages": len(packages) if packages is not None else None, "npm-downloads": npm_total,
    }
    descriptions = {}
    if date_label and latest:
        descriptions["github-since"] = "Current account · " + elapsed(date.fromisoformat(date_label), date.fromisoformat(latest[:10]))
    if waka:
        descriptions["wakatime"] = "All-time · tracking since " + config["waka"]["trackingStart"]
    if active:
        descriptions["github-time"] = f'Active github.com time · {active["from"]} to {active["through"]}'
    if packages is not None:
        org_count = sum(package.get("ownership") == "organization" for package in packages)
        descriptions["npm-packages"] = f"{len(packages) - org_count} personal · {org_count} organization"
    if downloads:
        descriptions["npm-downloads"] = (f'Both · {window} days through {downloads["to"]}'
                                         + (f' · cached {len(downloads.get("packages", []))} packages' if download_mismatch else ""))
    if not graph:
        descriptions["contributions"] = "Public 365-day calendar · collection pending"
    for key, source in {"followers": "github", "repositories": "github", "total-stars": "github",
                        "github-since": "github", "contributions": "graphql", "pull-requests": "pullRequests",
                        "wakatime": "wakatime", "github-time": "githubTime", "npm-packages": "registry",
                        "npm-downloads": "downloads"}.items():
        record = sources[source]
        attempts = [entry["lastAttemptedAt"] for entry in sources.values() if entry["lastAttemptedAt"]]
        if record["data"] and attempts and source_state(record, max(attempts), timedelta(hours=config["header"]["freshHours"])) == "stale":
            default = next(item[2] for metrics in config["statistics"].values() for item in metrics if item[0] == key)
            if "cached" not in descriptions.get(key, default):
                descriptions[key] = descriptions.get(key, default) + " · cached"
    panels = {
        "award-distribution": {"value": len(awards), "samples": [wins, runners, thirds],
                               "description": f"Wins · Runner-ups · Third: {wins} / {runners} / {thirds}"},
        "event-distribution": {"value": len(events), "samples": [len(awards), participation],
                               "description": f"Awards & participation · {len(awards)} / {participation}"},
        "package-activity": {"value": values["npm-packages"], "samples": [len(packages)] if packages else [],
                             "description": descriptions.get("npm-packages", "Personal + organization"),
                             "evidenceUrl": packages[0]["evidence"] if packages and len(packages) == 1 else None},
        "download-trend": {"value": npm_total, "samples": downloads.get("daily", [])[-window:],
                           "description": descriptions.get("npm-downloads", f"Both accounts · {window} days")},
    }
    selected = project["projects"][project["activeProject"]]
    for key, metric in {**production["metrics"], **selected["metrics"]}.items():
        panels[key] = metric if metric and metric["verificationStatus"] in {"verified", "dataset-verified"} else {
            "value": None, "samples": [],
        }
    current = not download_mismatch and all(sources[key]["status"] == "current" for key in ("registry", "downloads"))
    attempts = [record["lastAttemptedAt"] for record in sources.values() if record["lastAttemptedAt"]]
    github_status = "🟠 Partial data" if github and attempts and source_state(
        sources["github"], max(attempts), timedelta(hours=config["header"]["freshHours"])
    ) == "stale" else ""
    dashboard_status = {
        "engineering-impact": "🟢 Registry and downloads current · awards developer-supplied"
        if current else "🟠 Partial data · awards developer-supplied",
        "impact-in-production": "⚪ Measurements unavailable" if not any(
            panels[key]["value"] is not None for key in production["metrics"]) else "Measured scope shown per panel",
        "project-performance": "Measured project scope shown per panel" if any(
            metric.get("verificationStatus") == "verified" for key, metric in panels.items()
            if key in selected["metrics"]
        ) else "⚪ Dataset taxonomy only · benchmark evidence pending",
    }
    if github_status:
        descriptions["followers"] = "Current account · cached"
    return {"values": values, "descriptions": descriptions, "panels": panels, "dashboardStatus": dashboard_status,
            "recent": github.get("recent", []), "projectName": selected["name"]}
