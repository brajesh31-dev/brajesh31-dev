"""Native GitHub README presentation for the controlled E03 block."""

from datetime import date, datetime, timedelta
from html import escape
import re
from urllib.parse import urlsplit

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
    if parts.scheme != "https" or not parts.hostname or parts.username or parts.password:
        raise ValueError("Expected a public HTTPS link")
    return f'<a href="{escape(url, quote=True)}">{inner}</a>'


def picture(component, filename, alt="", width="100%"):
    base = f"./profile-system/generated/header/{component}"
    return (f'<picture><source media="(prefers-color-scheme: dark)" srcset="{base}/dark/{filename}">'
            f'<source media="(prefers-color-scheme: light)" srcset="{base}/light/{filename}">'
            f'<img src="{base}/dark/{filename}" width="{width}" alt="{escape(alt, quote=True)}"></picture>')


def external_badge(url, alt):
    return f'<img src="{escape(url, quote=True)}" alt="{escape(alt, quote=True)}">'


def compact_text(value):
    # GitHub tables use min-content sizing inside a scroll container.
    # Optional breaks let long labels wrap without widening the columns.
    pieces = re.split(r"([A-Za-z]{8,})", value)
    for index in range(1, len(pieces), 2):
        word = pieces[index]
        pieces[index] = "&#8203;".join(word[i:i+5] for i in range(0, len(word), 5))
    return "".join(piece if index % 2 else escape(piece) for index, piece in enumerate(pieces))


def table(rows):
    result = ['<table width="100%">']
    for row in rows:
        result.append("  <tr>")
        result.extend(f'    <td width="{100//len(row)}%" align="center" valign="top">{cell}</td>' for cell in row)
        result.append("  </tr>")
    return "\n".join(result + ["</table>"])


def hour_minutes(seconds):
    hours, minutes = divmod(seconds // 60, 60)
    return f"{hours:,} h {minutes:02d} min"


def elapsed(start, end):
    months = (end.year - start.year)*12 + end.month - start.month - (end.day < start.day)
    years, months = divmod(max(months, 0), 12)
    return f"{years} y {months} mo"


def displayed(value):
    if value is None:
        return "Unavailable"
    return f"{value:,}" if type(value) is int else escape(str(value))


def time_label(stamp):
    return datetime.fromisoformat(stamp).strftime("%Y-%m-%d %H:%M UTC") if stamp else "—"


def source_state(record, at, fresh):
    status = record["status"]
    last = record["lastSuccessfulAt"]
    if last and (status == "failed" or datetime.fromisoformat(at)-datetime.fromisoformat(last) > fresh):
        return "stale"
    return status


def status_strip(snapshot, settings):
    sources = snapshot["sources"]
    last = max((s["lastSuccessfulAt"] for s in sources.values() if s["lastSuccessfulAt"]), default=None)
    at = max((s["lastAttemptedAt"] for s in sources.values() if s["lastAttemptedAt"]), default=last)
    threshold = timedelta(hours=settings["freshHours"])
    states = {"current": "🟢 Current", "stale": "🟠 Stale (cached)", "pending_setup": "⚪ Pending setup",
              "not_configured": "⚪ Not configured", "failed": "🟠 Failed", "unavailable": "⚪ Unavailable",
              "live_badge": "⚪ Live badge requests", "developer_supplied": "⚪ Developer-supplied"}
    rows = []
    for name, entry in sources.items():
        state = source_state(entry, at, threshold)
        error = f' · {escape(entry["errorCategory"])}' if entry["errorCategory"] else ""
        rows.append(f'<li>{escape(entry["source"])} · {states[state]}{error} · '
                    f'last success {time_label(entry["lastSuccessfulAt"])} · '
                    f'last attempt {time_label(entry["lastAttemptedAt"])}</li>')
    return (f'**GitHub · WakaTime · npm** · Last successful sync: {time_label(last)}\n\n'
            "<details>\n<summary>Data source freshness</summary>\n<ul>\n" +
            "\n".join(rows) + "\n</ul>\n</details>")


def render_header(config, snapshot, presentation):
    identity, settings, links = (config[key] for key in ("identity", "header", "links"))
    values, descriptions, panels = (presentation[key] for key in ("values", "descriptions", "panels"))
    sections = [f'# Hey, I\'m {identity["name"]} 👋',
                "\n>\n".join(f"> {line}" for line in settings["introduction"])]
    buttons = [link(url, picture(f"professional-buttons/{key}", "button.svg", f"{label} · {handle}"))
               for key, label, handle, url, _, _ in links]
    sections.append(table([buttons[i:i+3] for i in range(0, len(buttons), 3)]))

    def divider(key):
        return f'<p align="center">{picture(f"decorations/{key}-divider", "divider.svg")}</p>'

    sections.append(divider("diamond"))
    headings = ("GitHub & Open-Source Activity", "Developer Experience & Activity",
                "Achievements & Developer Ecosystem")
    for (group, metrics), title in zip(config["statistics"].items(), headings, strict=True):
        sections.append(f"## {title}")
        cells = []
        for key, label, default, _ in metrics:
            description = descriptions.get(key, default)
            value = values[key] if key in ("profile-views", "wakatime") else displayed(values[key])
            icon = picture(f"statistics-badges/{group}/{key}", "icon.svg", width="36")
            label_text = compact_text(label.upper()) if group == "achievements" else escape(label.upper())
            desc_text = compact_text(description) if group == "achievements" else escape(description)
            cells.append(f'{icon}<br><sub>{label_text}</sub><br><strong>{value}</strong>'
                         f'<br><sub>{desc_text}</sub>')
        columns = 4 if group == "achievements" else 3
        sections.append(table([cells[i:i+columns] for i in range(0, len(cells), columns)]))
    sections.append(divider("circuit"))

    for key, title, label, specs in config["dashboards"]["dashboards"]:
        sections.append(f"## `{title}`")
        status = presentation["dashboardStatus"][key]
        sections.append(f'**{label}** · {status}')
        if key == "project-performance":
            sections.append(escape(presentation["projectName"]))
        cells = []
        for spec in specs:
            chart, name, default, _, _ = spec
            entry = panels[chart]
            desc = entry.get("description", default)
            value = displayed(entry.get("displayValue", entry["value"])) if entry["value"] is not None else "No data"
            if entry.get("evidenceUrl") and entry["value"] is not None:
                value = link(entry["evidenceUrl"], value)
            graphic = picture(f"dashboards/{key}/{chart}", "chart.svg")
            cells.append(f'<sub><strong>{compact_text(name)}</strong></sub><br><strong>{value}</strong>'
                         f'<br>{graphic}<br><sub>{compact_text(desc)}</sub>')
        sections.append(table([cells]))

    sections.extend((divider("pulse"), f'## `{identity["username"]} / recently-updated`'))
    sections.append("Most recently pushed eligible public repositories.")
    repos = presentation["recent"]
    if repos:
        colors = {"blue": "🔵", "amber": "🟡", "cyan": "🔹", "orange": "🟠", "purple": "🟣"}
        recent_cfg = config["recent"]
        cells = []
        for repo in repos[:recent_cfg["limit"]]:
            desc = repo["description"]
            if len(desc) > recent_cfg["descriptionLength"]:
                desc = desc[:recent_cfg["descriptionLength"]].rsplit(" ", 1)[0] + "…"
            language = repo["language"] or "Language unlisted"
            color = colors.get(recent_cfg["language"].get(language), "⚪")
            cells.append(f'<strong>{link(repo["url"], compact_text(repo["name"]))}</strong><br><sub>{compact_text(desc)}</sub>'
                         f'<br><sub>{color} {escape(language)} · {repo["pushedAt"][:10]} · ★ {repo["stars"]:,}</sub>')
        sections.append(table([cells]))
    else:
        sections.append("Repository activity unavailable.")
    sections.append(link(identity["github_url"] + "?tab=repositories", "Explore all repositories"))
    sections.extend((divider("signal"),
                     f'<p align="center">{picture("typing-animation", "typing.svg", "Think · Build · Innovate · Ship. " + config["typing"]["statements"][0])}</p>',
                     status_strip(snapshot, settings)))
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
    if packages is not None and sorted(p["name"] for p in packages) != downloads.get("packages"):
        downloads = {}
    events = [event for event in achievements["events"] if event["publicationStatus"] == "publish"]
    awards = [event["awardCategory"] for event in events if event["achievementType"] == "award"]
    wins = awards.count("win") + awards.count("track-win")
    runners, thirds = awards.count("runner-up"), awards.count("third")
    participation = len(events)-len(awards)
    window = config["npm"]["primaryWindow"]
    npm_total = downloads.get("totals", {}).get(str(window))
    waka_url = "https://wakatime.com/badge/user/" + config["waka"]["account"] + ".svg"
    waka_value = (hour_minutes(waka["seconds"]) if waka else
                  external_badge(waka_url, "Official WakaTime accumulated coding duration"))
    latest = sources["github"]["lastSuccessfulAt"]
    date_label = github.get("createdAt")
    values = {
        "followers": github.get("followers"), "repositories": github.get("repositories"),
        "profile-views": external_badge(config["views"]["badge"], "Live Komarev badge request count"),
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
    if downloads:
        descriptions["npm-downloads"] = f'{window} days through {downloads["to"]}'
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
            descriptions[key] = descriptions.get(key, default) + " · cached"
    panels = {
        "award-distribution": {"value": len(awards), "samples": [wins, runners, thirds],
                               "description": f"Wins · Runner-ups · Third: {wins} / {runners} / {thirds}"},
        "event-distribution": {"value": len(events), "samples": [len(awards), participation],
                               "description": f"Awards & participation · {len(awards)} / {participation}"},
        "package-activity": {"value": values["npm-packages"], "samples": [len(packages)] if packages else [],
                             "evidenceUrl": packages[0]["evidence"] if packages and len(packages) == 1 else None},
        "download-trend": {"value": npm_total, "samples": downloads.get("daily", [])[-window:],
                           "description": f"Package adoption · {window} days" +
                           (f' through {downloads["to"]}' if downloads else "")},
    }
    selected = project["projects"][project["activeProject"]]
    for key, metric in {**production["metrics"], **selected["metrics"]}.items():
        panels[key] = metric if metric and metric["verificationStatus"] in {"verified", "dataset-verified"} else {
            "value": None, "samples": [],
        }
    current = all(sources[key]["status"] == "current" for key in ("registry", "downloads"))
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
