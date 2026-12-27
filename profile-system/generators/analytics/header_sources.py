"""Collect bounded public aggregates for the native profile header."""

import base64
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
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


def request(url, headers=None, payload=None, *, rate_limit_wait=8):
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
            if retry.isdecimal() and int(retry) > rate_limit_wait:
                raise SourceError(category) from None
        except (URLError, TimeoutError, OSError):
            category, retry = "network", ""
        except (UnicodeError, json.JSONDecodeError):
            raise SourceError("invalid_json") from None
        if attempt < 2:
            cooldown = 15 if category == "rate_limited" and rate_limit_wait > 8 else 0
            time.sleep(max(2 ** attempt, cooldown, int(retry) if retry.isdecimal() else 0))
    raise SourceError(category)


def integer(value):
    if type(value) is not int or value < 0:
        raise SourceError("unexpected_schema")
    return value


def clean(text, limit):
    return " ".join(str(text or "").split())[:limit].rstrip()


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


def npm_packument(name, fetch):
    return fetch(f"https://registry.npmjs.org/{quote(name, safe='')}")


def npm_real_versions(document):
    return {version: package for version, package in document["versions"].items()
            if version != "0.0.0-stage"}


def npm_first_release(document, real):
    if not real:
        return None
    published = [document["time"][version] for version in real]
    return min(date.fromisoformat(value[:10]) for value in published).isoformat()


def npm_discover(config, fetch):
    # npm's scope text search is fuzzy; the maintainer filter supplies candidates,
    # not ownership evidence. Verify each candidate against its full packument.
    maintainer, scope = config["maintainer"], config["scope"]
    if not all(re.fullmatch(r"[a-z0-9][a-z0-9-]*", x) for x in (maintainer, scope)):
        raise SourceError("invalid_npm_discovery")
    size = 250
    names = set()
    for offset in range(0, 1000, size):
        query = urlencode({"text": f"maintainer:{maintainer}", "size": size, "from": offset})
        result = fetch(f"https://registry.npmjs.org/-/v1/search?{query}")
        rows = result["objects"]
        for row in rows:
            package = row["package"]
            name = package["name"]
            if re.fullmatch(rf"@{re.escape(scope)}/[a-z0-9][a-z0-9._-]*", name) or (
                    re.fullmatch(r"[a-z0-9][a-z0-9._-]*", name)
                    and package.get("publisher", {}).get("username") == maintainer):
                names.add(name)
        if offset + len(rows) >= integer(result["total"]):
            return sorted(names)
        if not rows:
            raise SourceError("incomplete_npm_search")
    raise SourceError("npm_inventory_limit")


def package_registry(config, fetch=request):
    verified = {}
    settings = config.get("discovery")
    for package in config["packages"]:
        name = package["name"]
        if name in verified:
            continue
        path = f"https://registry.npmjs.org/{quote(name, safe='')}"
        result = fetch(path + "/latest")
        repository = result["repository"]["url"].removeprefix("git+https://").removesuffix(".git").rstrip("/")
        if (result["name"] != name or repository.casefold() != package["repository"].casefold()
                or package["maintainer"] not in {maintainer["name"] for maintainer in result["maintainers"]}):
            raise SourceError("package_ownership_mismatch")
        if result.get("version") != "0.0.0-stage":
            verified[name] = {"name": name, "evidence": package["evidence"], "ownership": "personal"}
            if settings:
                document = npm_packument(name, fetch)
                verified[name]["firstPublicDate"] = npm_first_release(document, npm_real_versions(document))

    if settings:
        scope = settings["scope"]
        account = settings["maintainer"]
        owners = {owner.casefold() for owner in settings["repositoryOwners"]}

        def confirm(name):
            try:
                document = npm_packument(name, fetch)
            except SourceError as error:
                if str(error) == "http_404":
                    return None  # Search can temporarily index an unpublished package.
                raise
            if document["name"] != name or account not in {
                    person["name"] for person in document["maintainers"]}:
                raise SourceError("package_ownership_mismatch")
            real = npm_real_versions(document)
            if not real:
                return None
            is_org = name.startswith(f"@{scope}/")
            if not is_org:
                latest = real.get(document.get("dist-tags", {}).get("latest")) or next(iter(real.values()))
                remote = latest.get("repository") or document.get("repository") or {}
                url = remote if isinstance(remote, str) else remote.get("url", "")
                parsed = urlsplit(url.removeprefix("git+"))
                if parsed.hostname != "github.com" or parsed.path.lstrip("/").split("/", 1)[0].casefold() not in owners:
                    return None  # A maintainer may also contribute to someone else's package.
            return {"name": name, "ownership": "organization" if is_org else "personal",
                    "evidence": f"https://registry.npmjs.org/{quote(name, safe='')}",
                    "firstPublicDate": npm_first_release(document, real)}

        names = [name for name in npm_discover(settings, fetch) if name not in verified]
        with ThreadPoolExecutor(max_workers=5) as pool:
            verified.update({item["name"]: item for item in pool.map(confirm, names) if item})
    return {"packages": sorted(verified.values(), key=lambda item: item["name"])}


def npm_downloads(registry, windows, today, fetch=None):
    end = today - timedelta(days=1)
    start = end - timedelta(days=max(windows) - 1)
    ticks = [(start + timedelta(days=i)).isoformat() for i in range(max(windows))]
    totals = dict.fromkeys(ticks, 0)
    packages = {item["name"]: item for item in registry["packages"]}

    next_request_at = 0.0

    def read(item):
        nonlocal next_request_at
        first = item.get("firstPublicDate")
        eligible = [day for day in ticks if first is None or day >= first]
        if not eligible:
            return {}  # First real release is newer than the closed reporting window.
        name = item["name"]
        url = f"https://api.npmjs.org/downloads/range/{eligible[0]}:{end}/{quote(name, safe='')}"
        if fetch is None:
            # Scoped packages must be queried individually. Pace the live API,
            # and allow it to signal a longer cooldown without spinning.
            wait = next_request_at - time.monotonic()
            if wait > 0:
                time.sleep(wait)
            next_request_at = time.monotonic() + 2.5
            result = request(url, rate_limit_wait=120)
        else:
            result = fetch(url)
        rows = result["downloads"]
        days = {row["day"]: integer(row["downloads"]) for row in rows}
        if (result["package"] != name or len(rows) != len(days) or set(days) != set(eligible)):
            raise SourceError("incomplete_download_history")
        return days

    for item in packages.values():
        try:
            series = read(item)
        except SourceError as error:
            print(f"npm download history unavailable for {item['name']}: {error}; previous complete totals retained")
            raise
        for day, count in series.items():
            totals[day] += count
    return {"from": str(start), "to": str(end), "packages": sorted(packages), "daily": list(totals.values()),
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
