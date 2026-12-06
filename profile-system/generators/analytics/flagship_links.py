"""Verify only approved flagship destinations, retaining last-known-good outcomes."""

import os
from urllib.error import HTTPError, URLError
from urllib.parse import quote, urlsplit
from urllib.request import Request, urlopen

from generators.analytics.header_sources import SourceError, github_headers, request


def website_ok(url):
    given=urlsplit(url)
    if given.scheme!="https" or not given.hostname or given.username or given.password:
        raise ValueError("invalid website")
    req=Request(url,headers={"User-Agent":"Mozilla/5.0 (compatible; FlagshipProfileLinkCheck)"})
    try:
        with urlopen(req,timeout=12) as response:
            final=urlsplit(response.geturl())
            if response.status!=200 or final.scheme!="https" or not final.hostname:
                return False
            if final.hostname.removeprefix("www.")!=given.hostname.removeprefix("www."):
                return False
            return final.path.rstrip("/").casefold() not in {"/login","/signin","/auth"}
    except HTTPError as error:
        if error.code in (404,410):
            return False
        raise


def repository_ok(url, token, fetch=request):
    parsed=urlsplit(url)
    fields=parsed.path.strip("/").split("/")
    if parsed.scheme!="https" or parsed.netloc!="github.com" or len(fields)!=2:
        raise ValueError("invalid repository")
    identifier="/".join(quote(i,safe="") for i in fields)
    try:
        meta=fetch("https://api.github.com/repos/"+identifier,github_headers(token))
    except SourceError as error:
        if str(error) in {"http_404","http_410"}:
            return False
        raise
    return (meta["private"] is False and meta.get("disabled") is not True
            and meta["full_name"].casefold()=="/".join(fields).casefold()
            and meta["html_url"].casefold()==url.rstrip("/").casefold())


def verify(projects, previous, web=website_ok, repo=repository_ok):
    result={}
    token=os.getenv("GITHUB_TOKEN")
    for project in projects:
        key=project["id"]
        checks={}
        for kind in ("website","repository"):
            target=project.get(kind)
            if not target:
                continue
            old=previous.get(key,{}).get(kind,{})
            try:
                valid=(web(target) if kind=="website" else repo(target,token))
                checks[kind]={"url":target,"valid":valid,"status":"verified" if valid else "not_public"}
            except (HTTPError,URLError,OSError,ValueError,KeyError,SourceError):
                known=old.get("url")==target and old.get("valid") is True
                checks[kind]={"url":target,"valid":known,"status":"cached" if known else "unverified"}
        result[key]=checks
    return result


def destination(project, checks):
    for key in ("website","repository"):
        result=checks.get(project["id"],{}).get(key,{})
        if result.get("valid") is True and result.get("url")==project.get(key):
            return key,result["url"]
    return "documentation","./profile-system/"+project["documentation"]
