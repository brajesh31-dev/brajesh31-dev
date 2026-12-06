"""Collect bounded public aggregates for the native profile header."""

import base64
from collections import Counter
import json
import math
import os
import re
import time
from datetime import date, datetime, timedelta, timezone
from urllib.error import HTTPError, URLError
from urllib.parse import quote, urlencode, urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener

from generators.core.svg.builder import load_config


class SourceError(Exception):
    pass


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


def request(url, headers=None, payload=None):
    if urlsplit(url).scheme != "https":
        raise SourceError("invalid_endpoint")
    opener = build_opener(NoRedirect)
    headers = {"User-Agent": "profile-header-refresh", "Accept": "application/json", **(headers or {})}
    body = None
    if payload is not None:
        headers["Content-Type"] = "application/json"
        body = json.dumps(payload).encode()
    for attempt in range(3):
        try:
            with opener.open(Request(url, data=body, headers=headers), timeout=12) as response:
                if response.status == 202:
                    raise SourceError("pending_provider")
                raw = response.read(8_000_001)
                if len(raw) > 8_000_000:
                    raise SourceError("oversize_response")
                return json.loads(raw)
        except HTTPError as error:
            limited = error.code == 429 or (
                error.code == 403 and (error.headers.get("X-RateLimit-Remaining") == "0"
                                       or error.headers.get("Retry-After"))
            )
            if limited:
                category = "rate_limited"
            elif error.code in (401, 403):
                raise SourceError("authentication") from None
            elif error.code >= 500:
                category = "upstream_unavailable"
            else:
                raise SourceError(f"http_{error.code}") from None
            retry = error.headers.get("Retry-After", "")
            if retry.isdecimal() and int(retry) > 8:
                raise SourceError(category) from None
        except (URLError, TimeoutError, OSError):
            category, retry = "network", ""
        except (UnicodeError, json.JSONDecodeError):
            raise SourceError("invalid_json") from None
        if attempt < 2:
            time.sleep(max(2 ** attempt, int(retry) if retry.isdecimal() else 0))
    raise SourceError(category)


def integer(value):
    if type(value) is not int or value < 0:
        raise SourceError("unexpected_schema")
    return value


def clean(text, limit):
    return " ".join(str(text or "").split())[:limit]


def duration(value):
    if type(value) not in (int, float) or not math.isfinite(value) or value < 0:
        raise SourceError("unexpected_schema")
    return int(value)


def github_headers(token):
    return {"Authorization": f"Bearer {token}"} if token else {}


def github_rest(identity, config, token, today, fetch=request):
    username = identity["username"]
    base = "https://api.github.com"
    headers = {"X-GitHub-Api-Version": "2022-11-28", **github_headers(token)}
    user = fetch(f"{base}/users/{quote(username)}", headers)
    if user["login"].casefold() != username.casefold():
        raise SourceError("identity_mismatch")
    repos = {}
    for page in range(1, 101):
        batch = fetch(f"{base}/users/{quote(username)}/repos?type=owner&per_page=100&page={page}", headers)
        if not isinstance(batch, list):
            raise SourceError("unexpected_schema")
        for repo in batch:
            if repo["private"] is not False or repo["owner"]["login"].casefold() != username.casefold():
                continue
            repos[integer(repo["id"])] = repo
        if len(batch) < 100:
            break
    else:
        raise SourceError("pagination_limit")
    public = integer(user["public_repos"])
    if len(repos) != public:
        raise SourceError("repository_count_mismatch")
    owned = [repo for repo in repos.values() if not repo["fork"]]
    candidates = repos.values() if config["includeForks"] else owned
    exclusions = {name.casefold() for name in config["excludedRepositories"]}
    recent = []
    for repo in candidates:
        name = repo["name"]
        if (name.casefold() in exclusions or repo["archived"] or repo["disabled"]
                or not repo["pushed_at"] or repo["size"] <= 0
                or not clean(repo["description"], 1) or not re.fullmatch(r"[A-Za-z0-9_.-]+", name)):
            continue
        recent.append({
            "name": name, "url": f"https://github.com/{username}/{quote(name)}",
            "description": clean(repo["description"], 220), "language": clean(repo["language"], 28),
            "pushedAt": datetime.fromisoformat(repo["pushed_at"].replace("Z", "+00:00")).isoformat(),
            "stars": integer(repo["stargazers_count"]),
        })
    recent.sort(key=lambda repo: (repo["pushedAt"], repo["name"].casefold()), reverse=True)
    created = [
        {"id": repo["id"], "name": repo["name"], "url": f'https://github.com/{username}/{quote(repo["name"])}',
         "description": clean(repo["description"], 220), "language": clean(repo["language"], 28),
         "createdAt": datetime.fromisoformat(repo["created_at"].replace("Z", "+00:00")).isoformat(),
         "stars": integer(repo["stargazers_count"])}
        for repo in owned
        if repo["name"].casefold() not in exclusions and not repo["archived"] and not repo["disabled"]
        and repo.get("created_at") and re.fullmatch(r"[A-Za-z0-9_.-]+", repo["name"])
    ]
    created.sort(key=lambda repo: (repo["createdAt"], repo["id"]), reverse=True)
    languages = Counter(repo["language"] for repo in owned if repo["language"])
    return {
        "followers": integer(user["followers"]), "repositories": public,
        "stars": sum(integer(repo["stargazers_count"]) for repo in owned),
        "createdAt": date.fromisoformat(user["created_at"][:10]).isoformat(),
        "recent": recent[:3],
        "latestCreated": created[:10],
        "releaseRepositories": sorted(
            repo["name"] for repo in owned if not repo["archived"] and not repo["disabled"]
            and re.fullmatch(r"[A-Za-z0-9_.-]+", repo["name"])
        ),
        "languages": [{"name": name, "repositories": languages[name]}
                      for name in sorted(languages, key=lambda name: (-languages[name], name.casefold()))],
        "avatarUrl": user.get("avatar_url"),
    }


def github_pull_requests(username, days, token, today, fetch=request):
    start = today - timedelta(days=days - 1)
    query = urlencode({"q": f"author:{username} is:pr is:public created:{start}..{today}", "per_page": 1})
    result = fetch(f"https://api.github.com/search/issues?{query}", github_headers(token))
    if result["incomplete_results"] is not False:
        raise SourceError("incomplete_search")
    return {"total": integer(result["total_count"]), "from": str(start), "to": str(today)}


def github_calendar(username, days, token, today, fetch=request):
    start = today - timedelta(days=days - 1)
    query = """query($login:String!,$from:DateTime!,$to:DateTime!) {
      user(login:$login) {
        contributionsCollection(from:$from,to:$to) {
          contributionCalendar { totalContributions weeks { contributionDays { date contributionCount } } }
          restrictedContributionsCount
        }
      }
    }"""
    reply = fetch("https://api.github.com/graphql", github_headers(token), {
        "query": query, "variables": {"login": username, "from": f"{start}T00:00:00Z",
                                      "to": f"{today}T23:59:59Z"},
    })
    if reply.get("errors"):
        raise SourceError("graphql_error")
    collection = reply["data"]["user"]["contributionsCollection"]
    if integer(collection["restrictedContributionsCount"]):
        raise SourceError("restricted_calendar")
    calendar = collection["contributionCalendar"]
    result = {"total": integer(calendar["totalContributions"]), "from": str(start), "to": str(today)}
    return contribution_detail(result, calendar["weeks"], start, today) if "weeks" in calendar else result


def contribution_detail(result, weeks, start, today):
    daily = {}
    for week in weeks:
        for day in week["contributionDays"]:
            when = date.fromisoformat(day["date"])
            if start <= when <= today:
                if when in daily:
                    raise SourceError("duplicate_contribution_day")
                daily[when] = integer(day["contributionCount"])
    extent = (today - start).days + 1
    if len(daily) != extent or sum(daily.values()) != result["total"]:
        raise SourceError("incomplete_contribution_calendar")
    result["activeDays"] = sum(count > 0 for count in daily.values())
    monday = start + timedelta(days=(-start.weekday()) % 7)
    result["calendarWeeks"] = [
        {"from": str(first), "to": str(first + timedelta(days=6)),
         "count": sum(daily[first + timedelta(days=day)] for day in range(7))}
        for first in (monday + timedelta(days=offset) for offset in range(0, (today-monday).days-5, 7))
    ]
    if extent >= 364:
        first = today - timedelta(days=363)
        result.update(weeklyFrom=str(first), weeklyTo=str(today), weekly=[
            sum(daily[first + timedelta(days=week*7 + day)] for day in range(7))
            for week in range(52)
        ])
    return result


def wakatime(account, key, fetch=request):
    auth = base64.b64encode(key.encode()).decode()
    headers = {"Authorization": f"Basic {auth}"}
    base = "https://wakatime.com/api/v1/users"
    if fetch(f"{base}/current", headers)["data"]["id"] != account:
        raise SourceError("identity_mismatch")
    result = fetch(f"{base}/current/all_time_since_today", headers)["data"]
    if result["is_up_to_date"] is not True:
        raise SourceError("pending_provider")
    return {"seconds": duration(result["total_seconds"]), "scope": "WakaTime account all-time"}


def github_time(config, token, fetch=request):
    result = fetch(config["endpoint"], github_headers(token))
    start = date.fromisoformat(config["trackingStart"])
    if (result["domain"] != config["domain"] or result["from"] != str(start)
            or date.fromisoformat(result["through"]) < start):
        raise SourceError("aggregate_scope_mismatch")
    return {"seconds": duration(result["seconds"]), "from": str(start),
            "through": result["through"], "domain": config["domain"]}


def package_registry(config, fetch=request):
    verified = []
    seen = set()
    for package in config["packages"]:
        name = package["name"]
        if name in seen:
            continue
        seen.add(name)
        result = fetch(f"https://registry.npmjs.org/{quote(name, safe='')}/latest")
        repository = result["repository"]["url"].removeprefix("git+https://").removesuffix(".git").rstrip("/")
        if (result["name"] != name or repository.casefold() != package["repository"].casefold()
                or package["maintainer"] not in {maintainer["name"] for maintainer in result["maintainers"]}):
            raise SourceError("package_ownership_mismatch")
        verified.append({"name": name, "evidence": package["evidence"]})
    return {"packages": sorted(verified, key=lambda item: item["name"])}


def npm_downloads(registry, windows, today, fetch=request):
    end = today - timedelta(days=1)
    start = end - timedelta(days=max(windows) - 1)
    ticks = [(start + timedelta(days=i)).isoformat() for i in range(max(windows))]
    totals = dict.fromkeys(ticks, 0)
    packages = sorted({item["name"] for item in registry["packages"]})
    for name in packages:
        result = fetch(f"https://api.npmjs.org/downloads/range/{start}:{end}/{quote(name, safe='')}")
        rows = result["downloads"]
        days = {row["day"]: integer(row["downloads"]) for row in rows}
        if (result["package"] != name or len(rows) != len(days) or set(days) != set(totals)):
            raise SourceError("incomplete_download_history")
        for day, count in days.items():
            totals[day] += count
    return {"from": str(start), "to": str(end), "packages": packages, "daily": list(totals.values()),
            "totals": {str(days): sum(list(totals.values())[-days:]) for days in windows}}


def tracked(previous, when, operation=None, fallback="not_configured", source=None):
    record = {"source": source, "status": fallback, "lastAttemptedAt": previous.get("lastAttemptedAt"),
              "lastSuccessfulAt": previous.get("lastSuccessfulAt"), "errorCategory": None,
              "data": previous.get("data")}
    if operation is None:
        return record
    record["lastAttemptedAt"] = when
    try:
        record.update(data=operation(), status="current", lastSuccessfulAt=when)
    except (SourceError, KeyError, ValueError, TypeError, AttributeError, OverflowError) as error:
        category = str(error) if isinstance(error, SourceError) else "unexpected_schema"
        record.update(status="failed", errorCategory=category)
        print(f"{source}: {category}; retained last valid snapshot when available")
    return record


def collect(root, previous, now=None):
    now = now or datetime.now(timezone.utc)
    when, today = now.isoformat(timespec="seconds"), now.date()
    cfg = root / "config"
    identity = load_config(cfg / "identity/developer.json")
    integration = {key: load_config(cfg / f"integrations/{key}.json")
                   for key in ("github", "wakatime", "github-time", "npm")}
    github = integration["github"]
    username, days = identity["username"], github["periodDays"]
    token = os.getenv("GITHUB_TOKEN")
    graphql = os.getenv(github["readTokenEnv"]) or token
    waka = os.getenv("WAKATIME_API_KEY")
    activity = os.getenv("GITHUB_TIME_API_TOKEN")
    activity_config = integration["github-time"]
    old = previous.get("sources", {})
    sources = {}

    def update(key, label, operation=None, fallback="not_configured"):
        sources[key] = tracked(old.get(key, {}), when, operation, fallback, label)

    update("github", "GitHub REST", lambda: github_rest(identity, github, token, today))
    update("pullRequests", "GitHub public PR search", lambda: github_pull_requests(username, days, token, today))
    update("graphql", "GitHub GraphQL", (lambda: github_calendar(username, days, graphql, today)) if graphql else None,
           "pending_setup")
    update("wakatime", "WakaTime", (lambda: wakatime(integration["wakatime"]["account"], waka)) if waka else None,
           "pending_setup")
    update("githubTime", "GitHub Time", (lambda: github_time(activity_config, activity))
           if activity and activity_config["endpoint"] and activity_config["trackingStart"] else None)
    update("views", "Profile views", fallback="live_badge")
    update("registry", "npm Registry", lambda: package_registry(load_config(root / "data/packages/registry.json")))
    registry = sources["registry"]["data"]
    update("downloads", "npm Downloads", (lambda: npm_downloads(registry, integration["npm"]["windows"], today))
           if sources["registry"]["status"] == "current" and registry and registry["packages"] else None,
           "unavailable")
    return {"version": 1, "sources": sources}
