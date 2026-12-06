"""Collect only public release and workflow evidence for E05."""

import os
from datetime import datetime, timezone
from urllib.parse import quote, urlsplit

from generators.analytics.header_sources import SourceError, clean, github_headers, request, tracked


def releases(username, repositories, headers, fetch=request):
    if repositories is None:
        raise SourceError("repository_inventory_pending")
    items = []
    for repository in repositories:
        api = f"https://api.github.com/repos/{quote(username)}/{quote(repository)}/releases"
        prefix = f"/{username}/{repository}/releases/tag/"
        for page in range(1, 21):
            rows = fetch(f"{api}?per_page=100&page={page}", headers)
            if not isinstance(rows, list):
                raise SourceError("unexpected_release_schema")
            for entry in rows:
                if entry["draft"] or not entry["published_at"]:
                    continue
                url = urlsplit(entry["html_url"])
                if url.scheme != "https" or url.netloc != "github.com" or not url.path.startswith(prefix):
                    raise SourceError("untrusted_release_link")
                items.append({"repository": repository, "tag": clean(entry["tag_name"], 120),
                              "name": clean(entry["name"], 150), "url": url.geturl(),
                              "publishedAt": entry["published_at"], "prerelease": bool(entry["prerelease"])})
            if len(rows) < 100:
                break
        else:
            raise SourceError("release_pagination_limit")
    return sorted(items, key=lambda item: (item["publishedAt"], item["repository"], item["tag"]), reverse=True)


def workflows(username, headers, fetch=request):
    path = f"/{username}/{username}/actions/runs/"
    result = fetch(f"https://api.github.com/repos/{quote(username)}/{quote(username)}/actions/runs?status=completed&branch=main&per_page=5", headers)
    rows = []
    for row in result["workflow_runs"]:
        url = urlsplit(row["html_url"])
        if url.scheme != "https" or url.netloc != "github.com" or not url.path.startswith(path):
            raise SourceError("untrusted_workflow_link")
        rows.append({"name": clean(row["name"], 100), "url": url.geturl(),
                     "conclusion": clean(row["conclusion"], 30), "updatedAt": row["updated_at"]})
    return rows


def collect(username, snapshot, previous):
    github = snapshot["sources"]["github"]["data"] or {}
    stamp = datetime.now(timezone.utc).isoformat(timespec="seconds")
    headers = github_headers(os.getenv("GITHUB_TOKEN"))
    candidates = github.get("releaseRepositories")
    if candidates is None and github.get("latestCreated"):
        union = github["latestCreated"] + github.get("recent", [])
        candidates = sorted({item["name"] for item in union} | {username})
    return {
        "releases": tracked(previous.get("releases", {}), stamp, lambda: releases(username,candidates,headers),
                            source="GitHub public releases"),
        "workflows": tracked(previous.get("workflows", {}), stamp, lambda: workflows(username,headers),
                             source="GitHub public workflow results"),
    }
