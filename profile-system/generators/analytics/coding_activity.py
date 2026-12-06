"""Build verified hourly commit and complete contribution-week observations."""
from datetime import date, datetime, timedelta, timezone
import os
import re
from statistics import median
from urllib.parse import quote, urlencode
from zoneinfo import ZoneInfo

from generators.analytics.header_sources import SourceError, github_headers, integer, request

SCOPE = "Public non-fork repositories owned by brajesh31-dev, current default branches"
HOURLY_SOURCE = "GitHub REST commit history"
WEEKLY_SOURCE = "GitHub GraphQL contribution calendar"


def timestamp(value):
    if not isinstance(value, str):
        raise SourceError("invalid_timestamp")
    try:
        result = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError as exc:
        raise SourceError("invalid_timestamp") from exc
    if not result.tzinfo:
        raise SourceError("invalid_timestamp")
    return result


def collect_hours(inventory, config, now, fetch=request):
    username = inventory["username"]
    zone = ZoneInfo(config["timezone"])
    end = now.astimezone(zone).replace(hour=0, minute=0, second=0, microsecond=0)
    start = end - timedelta(days=config["commitDays"])
    if inventory["publicRepositoryCount"] != len(inventory["repositories"]):
        raise SourceError("incomplete_repository_scope")
    headers = github_headers(os.getenv("GITHUB_TOKEN") or os.getenv("PROFILE_GITHUB_READ_TOKEN"))
    selected = [r for r in inventory["repositories"] if r["visibility"] == "public" and not r["disabled"] and not r["fork"]]
    hourly = [0] * 24
    seen = set()
    for repo in selected:
        if not re.fullmatch(r"[A-Za-z0-9_.-]+", repo["name"]):
            raise SourceError("invalid_repository_name")
        params = {
            "sha": repo["defaultBranch"], "author": username, "per_page": 100,
            "since": start.astimezone(timezone.utc).isoformat(), "until": end.astimezone(timezone.utc).isoformat(),
        }
        path = f'https://api.github.com/repos/{quote(username)}/{quote(repo["name"])}/commits'
        for page in range(1, 101):
            try:
                batch = fetch(f"{path}?{urlencode(dict(params, page=page))}", headers)
            except SourceError as exc:
                # GitHub returns conflict for an empty repository.
                if page == 1 and str(exc) == "http_409":
                    break
                raise
            if not isinstance(batch, list) or len(batch) > 100:
                raise SourceError("invalid_commit_page")
            for commit in batch:
                key = commit["sha"]
                if not re.fullmatch(r"[0-9a-f]{40}", key):
                    raise SourceError("invalid_commit_sha")
                author = commit.get("author")
                if not author or author.get("login", "").casefold() != username.casefold():
                    continue
                when = timestamp(commit["commit"]["committer"]["date"]).astimezone(zone)
                if key not in seen and start <= when < end:
                    hourly[when.hour] += 1
                    seen.add(key)
            if len(batch) < 100:
                break
        else:
            raise SourceError("commit_pagination_limit")
    return {"from": start.date().isoformat(), "to": (end.date() - timedelta(days=1)).isoformat(),
            "timezone": config["timezone"], "hours": hourly, "repositories": len(selected)}


def validated_weeks(record, config):
    data = record["data"]
    as_of = timestamp(record["lastSuccessfulAt"]).astimezone(timezone.utc).date()
    records = data.get("calendarWeeks")
    if records is None:
        first = date.fromisoformat(data["weeklyFrom"])
        last = date.fromisoformat(data["weeklyTo"])
        if first.weekday() or first + timedelta(days=len(data["weekly"])*7-1) != last:
            raise SourceError("unaligned_legacy_weeks")
        records = [
            {"from": (first+timedelta(days=i*7)).isoformat(),
             "to": (first+timedelta(days=i*7+6)).isoformat(), "count": count}
            for i, count in enumerate(data["weekly"])
        ]
    complete = []
    prior = None
    for item in records:
        start, end = (date.fromisoformat(item[key]) for key in ("from", "to"))
        if start.weekday() or end-start != timedelta(days=6) or prior and start-prior != timedelta(days=1):
            raise SourceError("invalid_calendar_weeks")
        count = integer(item["count"])
        if end < as_of:
            complete.append({"from": str(start), "to": str(end), "count": count})
        prior = end
    if len(complete) < 2:
        raise SourceError("incomplete_calendar_weeks")
    return complete[-config["baselineWeeks"]:]


def weather_state(weeks, rules):
    if not weeks:
        return "Unavailable"
    latest = weeks[-1]["count"]
    if latest == 0:
        return "Quiet"
    if len(weeks) < rules["minimumWeeks"]:
        return "Clear"
    previous = weeks[-2]["count"]
    historical = [item["count"] for item in weeks[:-2]]
    positive = sorted(v for v in historical if v > 0)
    if not positive and not previous:
        return "Clear"
    baseline = max(1, median(positive)) if positive else max(1, previous)
    percentile = positive[(len(positive)-1)*3//4] if positive else baseline
    elevated = max(percentile, baseline*rules["elevatedRatio"])
    if positive and latest >= elevated*rules["auroraRatio"] and previous >= elevated*rules["auroraRatio"]:
        return "Aurora"
    if latest >= max(elevated*rules["surgeRatio"], max(1,previous)*rules["surgeRatio"]):
        return "Thunderstorm"
    if latest >= elevated:
        return "Rain"
    return "Partly Cloudy" if positive and latest >= baseline*rules["steadyRatio"] else "Clear"


def next_snapshot(previous, inventory, graph, config, now, live):
    old_hourly = previous.get("clock", {"status": "unavailable", "data": None})
    clock = old_hourly
    if live:
        try:
            data = collect_hours(inventory, config, now)
            clock = {"status": "current", "lastSuccessfulAt": now.isoformat(timespec="seconds"), "data": data}
        except (SourceError, KeyError, TypeError, ValueError, OSError) as exc:
            clock = {**old_hourly, "status": "cached" if old_hourly.get("data") else "unavailable"}
            print(f"E08 Commit Clock retained previous observation ({type(exc).__name__}).")
    old_weather = previous.get("weather", {"status": "unavailable", "data": None})
    try:
        weeks = validated_weeks(graph, config)
        cached = graph["status"] != "current"
        prior, latest = (week["count"] for week in weeks[-2:])
        weather = {"status": "cached" if cached else "current", "lastSuccessfulAt": graph["lastSuccessfulAt"],
                   "data": {"weeks": weeks[-config["chartWeeks"]:], "state": weather_state(weeks, config["weather"]),
                            "change": latest-prior, "relativeChange": round((latest-prior)/prior, 5) if prior else None}}
    except (SourceError, KeyError, TypeError, ValueError):
        weather = {**old_weather, "status": "cached" if old_weather.get("data") else "unavailable"}
    return {"version": 1, "username": inventory["username"], "clock": clock, "weather": weather}

