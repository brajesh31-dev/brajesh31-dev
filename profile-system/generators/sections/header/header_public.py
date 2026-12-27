"""One publication model for SVG text, alt descriptions, JSON, and Markdown."""

from datetime import date, timedelta
from html import escape

from header_cards import display_value
from header_readme import source_state

SOURCES = {
    "followers": "github", "repositories": "github", "profile-views": "views",
    "total-stars": "github", "contributions": "graphql", "pull-requests": "pullRequests",
    "wakatime": "wakatime", "github-since": "github", "github-time": "githubTime",
    "hackathon-awards": "achievements", "hackathons": "achievements",
    "npm-packages": "registry", "npm-downloads": "downloads",
}
URLS = {
    "graphql": "https://docs.github.com/en/graphql/reference/objects#contributionscollection",
    "pullRequests": "https://github.com/search?q=author%3Abrajesh31-dev+is%3Apr+is%3Apublic&type=pullrequests",
    "registry": "https://registry.npmjs.org/-/v1/search?text=maintainer%3Abrajesh31",
    "downloads": "https://docs.npmjs.com/about-the-public-npm-registry",
}
PAGES = {"github": "github-statistics", "developer-activity": "developer-activity", "achievements": "achievements"}


def build(config, snapshot, view):
    identity = config["identity"]
    latest = max((r["lastAttemptedAt"] for r in snapshot["sources"].values() if r["lastAttemptedAt"]), default=None)
    freshness = timedelta(hours=config["header"]["freshHours"])
    evidence = {**URLS, "github": f'https://api.github.com/users/{identity["username"]}',
                "wakatime": config["waka"].get("profileUrl", f'https://wakatime.com/@{config["waka"]["account"]}')}

    def row(key, label, value, scope, source, entry=None):
        provider = snapshot["sources"][source]
        provider_data = provider["data"] or {}
        entry = entry or {}
        status = source_state(provider, latest, freshness) if latest else provider["status"]
        if source == "downloads" and provider_data:
            packages = (snapshot["sources"]["registry"]["data"] or {}).get("packages")
            if packages is not None and sorted(p["name"] for p in packages) != provider_data.get("packages"):
                status = "stale"
        measurement = entry.get("measurementPeriod")
        if measurement is None and "from" in provider_data:
            start = provider_data["from"]
            if source == "downloads":
                last = date.fromisoformat(provider_data["to"])
                start = str(last - timedelta(days=config["npm"]["primaryWindow"] - 1))
            measurement = {"from": start, "through": provider_data.get("to", provider_data.get("through"))}
        verification = entry.get("verificationStatus", "verified" if value is not None else "pending")
        if source == "achievements":
            verification = "developer-supplied"
        if source == "views" or (key == "wakatime" and value is None):
            presentation = "Live badge" if source == "views" else "Official badge"
            verification = "official-badge"
            status = "live_badge"
        else:
            presentation = entry.get("displayValue") or display_value(value)
        if key == "github-time":
            if value is None:
                presentation = "Tracking unavailable" if status == "failed" else "Not configured"
            else:
                presentation = view["values"][key]
        if key == "wakatime" and value is not None:
            presentation = view["values"][key]
        return {"metricId": key, "label": label, "value": value, "displayValue": presentation,
                "unit": entry.get("unit", {"wakatime": "seconds", "github-time": "seconds",
                                          "github-since": "date"}.get(key, "count")),
                "source": entry.get("source", provider["source"]), "scope": scope,
                "measurementPeriod": measurement, "lastSuccessfulAt": provider["lastSuccessfulAt"],
                "lastAttemptedAt": provider["lastAttemptedAt"],
                "verificationStatus": verification, "status": status,
                "evidenceUrl": entry.get("evidenceUrl") or evidence.get(source)}

    def page(title, **content):
        return {"schemaVersion": 1, "title": title, "developer": identity["name"],
                "github": identity["username"], **content}

    pages = {
        "developer-profile": page("Brajesh Kumar developer profile", identity=identity,
                                  portfolio=config["links"][0][3],
                                  introduction=config["header"]["introduction"],
                                  recentRepositories=view["recent"],
                                  professionalLinks=[{"platform": item[1], "identity": item[2], "url": item[3]}
                                                     for item in config["links"]]),
    }
    github = snapshot["sources"]["github"]["data"] or {}
    pages["developer-profile"]["avatarUrl"] = github.get("avatarUrl")
    pages["developer-profile"]["languages"] = github.get("languages", [])
    pages["developer-profile"]["githubSince"] = github.get("createdAt")
    titles = ("GitHub & Open-Source Activity", "Developer Experience & Activity", "Achievements & Developer Ecosystem")
    metrics = {}
    for (group, specs), title in zip(config["statistics"].items(), titles, strict=True):
        items = []
        for key, label, default, _ in specs:
            source = SOURCES[key]
            value = view["values"][key]
            if key in ("wakatime", "github-time"):
                value = (snapshot["sources"][source]["data"] or {}).get("seconds")
            if key == "profile-views":
                value = None
            record = row(key, label, value, view["descriptions"].get(key, default), source)
            metrics[key] = record
            items.append(record)
        pages[PAGES[group]] = page(title, metrics=items)
    pages["developer-profile"]["sourceStatus"] = {
        key: {field: value for field, value in source.items() if field != "data"}
        for key, source in snapshot["sources"].items()
    }
    pages["achievements"]["events"] = [event for event in config["achievements"]["events"]
                                         if event["publicationStatus"] == "publish"]

    panel_sources = dict(zip(
        ("award-distribution", "event-distribution", "package-activity", "download-trend"),
        ("achievements", "achievements", "registry", "downloads"), strict=True))
    dashboards = {}
    for key, _, title, panels in config["dashboards"]["dashboards"]:
        items = []
        for panel_id, label, scope, _, _ in panels:
            reported = config["dashboards"].get("researchMetrics", {}) if key == "impact-in-production" else config["dashboards"].get("reportedProjectMetrics", {}) if key == "project-performance" else {}
            entry = view["panels"].get(panel_id, {"value": None, "samples": []})
            if entry["value"] is None and panel_id in reported:
                entry = reported[panel_id]
            source = panel_sources.get(panel_id, "production" if key == "impact-in-production" else "project")
            if panel_id == "traffic-classes":
                scope = "Dataset only · Normal + 9 attack families"
            item = row(panel_id, label, entry["value"], entry.get("description", scope), source, entry)
            if panel_id == "traffic-classes" and item["value"] is not None:
                item["scope"] = scope
                item["status"] = "dataset_reference"
            if entry.get("verificationStatus") in {"developer-supplied", "developer-stated-target"}:
                item["status"] = "developer_supplied" if entry["verificationStatus"] == "developer-supplied" else "target_not_measured"
            item["samples"] = entry["samples"]
            items.append(item)
        status = {"engineering-impact": "Profile metrics" if all(
            item["status"] in {"developer_supplied", "current"} for item in items
        ) else "Partial data", "impact-in-production": "Supplied research data", "project-performance": "Reported / dataset / target" if not any(
            item["verificationStatus"] == "verified" for item in items
        ) else "Project metrics"}[key]
        result = page(title if key != "engineering-impact" else "Engineering Impact",
                      metrics=items, visualStatus=status)
        if key == "project-performance":
            result["project"] = view["projectName"]
        if key == "engineering-impact":
            result["packages"] = (snapshot["sources"]["registry"]["data"] or {}).get("packages", [])
            result["events"] = pages["achievements"]["events"]
        filename = "research-signals" if key == "impact-in-production" else key
        pages[filename] = dashboards[key] = result
    return pages, metrics, dashboards


def markdown(page):
    def cell(value):
        return escape(str(value)).replace("|", "&#124;").replace("[", "&#91;").replace("]", "&#93;").replace("\n", " ")

    lines = [f'# {page["title"]}', "", f'Public profile information for {page["developer"]} (`{page["github"]}`).', ""]
    if "metrics" in page:
        if page.get("project"):
            lines.extend((page["project"], ""))
        lines.extend(("| Metric | Value | Unit | Scope | Period | Source | Verification and status | Last successful collection |",
                      "| --- | --- | --- | --- | --- | --- | --- | --- |"))
        for m in page["metrics"]:
            period = m["measurementPeriod"]
            period_label = f'{period["from"]} through {period["through"]}' if period else "—"
            source = cell(m["source"])
            if m["evidenceUrl"]:
                source = f'[{source}](<{m["evidenceUrl"]}>)'
            columns = [cell(m["label"]), cell(m["displayValue"]), cell(m["unit"]), cell(m["scope"]),
                       cell(period_label), source, cell(m["verificationStatus"] + " · " + m["status"]),
                       cell(m["lastSuccessfulAt"] or "—")]
            lines.append("| " + " | ".join(columns) + " |")
        lines.extend(("", "The companion JSON preserves raw normalized values, chart samples when available, and source fields. "
                      "A live badge is delivered independently. A missing observation has a null raw value."))
    if "identity" in page:
        identity = page["identity"]
        lines.extend((f'Current GitHub account is [{identity["username"]}]({identity["github_url"]}). '
                      f'The previous identity was `{identity["previous_username"]}`. '
                      f'The portfolio is [{page["portfolio"]}]({page["portfolio"]}).', ""))
        lines.extend(line + "\n" for line in page["introduction"])
        lines.extend(("Brajesh’s public work includes applied machine learning, AI agents, full-stack "
                      "engineering, developer tooling, DevOps, automation, and research prototypes.", "",
                      "## Projects", ""))
        for repo in page["recentRepositories"]:
            lines.append(f'- [{cell(repo["name"])}](<{repo["url"]}>) · {cell(repo["description"])}')
        lines.extend(("", "See [achievements](achievements.md) and [published package statistics](engineering-impact.md)."))
    if "events" in page:
        lines.extend(("", "## Events", ""))
        for event in page["events"]:
            lines.append(f'- **{cell(event["event"])}** · {cell(event["result"])} ({cell(event["verificationStatus"])})')
    if "packages" in page:
        lines.extend(("", "## Published packages", ""))
        for owner, heading in (("personal", "Personal (brajesh31)"),
                               ("organization", "Organization (@brajesh31-dev)")):
            catalog = [package for package in page["packages"] if package.get("ownership", "personal") == owner]
            if catalog:
                lines.extend((f"### {heading}", ""))
            for package in catalog:
                lines.append(f'- [{cell(package["name"])}](https://www.npmjs.com/package/{package["name"]})')
            if catalog:
                lines.append("")
        lines.append("Download totals cover both lists through the date shown. A package’s first real release must fall inside or before the window to contribute; staged placeholders are not releases.")
    if any(metric["metricId"] == "contributions" for metric in page.get("metrics", [])):
        lines.extend(("", "## Contributions", "",
                      "See the contribution calendar on the GitHub profile for day-by-day activity. "
                      "The table above records the trailing 365-day reporting window."))
    lines.extend(("", "See the [public documentation index](README.md) and [data sources](data-sources.md).", ""))
    return "\n".join(lines)
