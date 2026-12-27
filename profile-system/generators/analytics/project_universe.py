"""Collect and normalize a complete public repository inventory for E07."""
from collections import Counter
from datetime import datetime, timedelta, timezone
import os
import re
from urllib.parse import quote, urlsplit

from generators.analytics.header_sources import SourceError, clean, github_headers, integer, request


def timestamp(value, optional=False):
    if value is None and optional:
        return None
    if not isinstance(value, str):
        raise SourceError("invalid_repository_timestamp")
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError as exc:
        raise SourceError("invalid_repository_timestamp") from exc
    if parsed.tzinfo is None:
        raise SourceError("invalid_repository_timestamp")
    return parsed.astimezone(timezone.utc).isoformat(timespec="seconds")


def collect(username, previous, fetch=request):
    base = "https://api.github.com"
    headers = github_headers(os.getenv("PROFILE_GITHUB_READ_TOKEN") or os.getenv("GITHUB_TOKEN"))
    user = fetch(f"{base}/users/{quote(username)}", headers)
    if user["login"].casefold() != username.casefold():
        raise SourceError("identity_mismatch")
    records = {}
    now = datetime.now(timezone.utc).replace(microsecond=0)
    old = {r["id"]: r for r in previous.get("repositories", [])}
    for page in range(1, 101):
        batch = fetch(f"{base}/users/{quote(username)}/repos?type=owner&sort=full_name&per_page=100&page={page}", headers)
        if not isinstance(batch, list):
            raise SourceError("unexpected_schema")
        for item in batch:
            if (item["private"] is not False or item.get("visibility", "public") != "public"
                    or item["owner"]["login"].casefold() != username.casefold()):
                continue
            repo_id = integer(item["id"])
            name = item["name"]
            if repo_id in records or not re.fullmatch(r"[A-Za-z0-9_.-]+", name):
                raise SourceError("unstable_repository_listing")
            push = timestamp(item["pushed_at"], optional=True)
            cached = old.get(repo_id, {})
            checked = cached.get("languageCheckedAt")
            cache_age_valid = checked and now - datetime.fromisoformat(checked) < timedelta(days=7)
            if (not item["disabled"] and cache_age_valid and not cached.get("disabled")
                    and timestamp(cached.get("pushedAt"), optional=True) == push
                    and cached.get("language") == item["language"] and cached.get("defaultBranch") == item["default_branch"]):
                languages = cached["languages"]
            elif item["disabled"]:
                languages = {}
                checked = None
            else:
                result = fetch(f"{base}/repos/{quote(username)}/{quote(name)}/languages", headers)
                if not isinstance(result, dict):
                    raise SourceError("unexpected_language_schema")
                languages = {k: integer(v) for k, v in sorted(result.items())}
                checked = now.isoformat()
            homepage = clean(item.get("homepage"), 500)
            parts = urlsplit(homepage)
            records[repo_id] = {
                "id": repo_id, "name": name, "fullName": f"{username}/{name}",
                "url": f"https://github.com/{username}/{quote(name)}",
                "description": clean(item.get("description"), 220),
                "homepage": homepage if parts.scheme in {"http", "https"} and parts.hostname and not parts.username else None,
                "createdAt": timestamp(item["created_at"]), "updatedAt": timestamp(item["updated_at"]), "pushedAt": push,
                "language": item["language"], "languages": languages,
                "languageCheckedAt": checked,
                "stars": integer(item["stargazers_count"]), "forks": integer(item["forks_count"]),
                "topics": sorted(item.get("topics", [])), "archived": item["archived"], "fork": item["fork"],
                "disabled": item["disabled"], "visibility": "public", "defaultBranch": item["default_branch"],
            }
        if len(batch) < 100:
            break
    else:
        raise SourceError("pagination_limit")
    if len(records) != integer(user["public_repos"]):
        raise SourceError("repository_count_mismatch")
    snapshot = {
        "version": 1, "username": username, "displayName": clean(user["name"] or username, 80),
        "profileUrl": f"https://github.com/{username}",
        "avatarUrl": user.get("avatar_url") or previous.get("avatarUrl"),
        "publicRepositoryCount": user["public_repos"], "repositories": sorted(records.values(), key=lambda r: r["id"]),
    }
    changed = any(previous.get(k) != v for k, v in snapshot.items())
    snapshot["generatedAt"] = now.isoformat() if changed else previous["generatedAt"]
    snapshot["lastSuccessfulRefresh"] = (now.isoformat() if changed or previous.get("cached")
                                         else previous.get("lastSuccessfulRefresh", now.isoformat()))
    snapshot["cached"] = False
    return snapshot


def selections(snapshot, limits):
    eligible = [r for r in snapshot["repositories"] if not (r["fork"] or r["archived"] or r["disabled"])]
    newest = sorted(eligible, key=lambda r: (r["createdAt"], r["id"]), reverse=True)
    pushes = sorted((r for r in eligible if r["pushedAt"]), key=lambda r: (r["pushedAt"], r["id"]), reverse=True)
    totals = Counter()
    for repo in eligible:
        totals.update(repo["languages"])
    return {
        **{key: (newest if limits[key] == "all" else newest[:limits[key]]) for key in ("constellation", "launch", "galaxy", "moons", "metro", "map")},
        "comets": pushes[:limits["comets"]],
        "languages": sorted(totals.items(), key=lambda pair: (-pair[1], pair[0].casefold())),
        "stars": sum(r["stars"] for r in eligible), "count": len(eligible),
    }
