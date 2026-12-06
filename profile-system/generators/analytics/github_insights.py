"""E10 supplemental public signals; reuse shared inventory, calendar and caches."""
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from datetime import date, datetime, timedelta, timezone
import os
import re
from urllib.parse import quote, urlencode
from urllib.request import Request, build_opener
from generators.analytics.header_sources import request, github_headers, integer, tracked, SourceError, NoRedirect, contribution_detail

CHECKS=("README","License","CI workflows","Test indicators","Security policy")
def tree_checks(paths):
    return [any(re.match(pattern,p,re.I) for p in paths) for pattern in (
        r"^readme(\.|$)",r"^licen[sc]e(\.|$)",r"^\.github/workflows/[^/]+\.ya?ml$",
        r"(?:^|.*/)(?:tests?|__tests__)(?:/|$)|.*\.(?:test|spec)\.[^.]+$|(?:^|.*/)(?:pytest\.ini|jest\.config\.[^.]+|vitest\.config\.[^.]+)$",
        r"^(?:\.github/)?security\.md$")]
def scan_health(repos,old,token,fetch=request):
    prior={r["id"]:r for r in (old or [])}
    def scan(r):
        signature=[r["pushedAt"],r["defaultBranch"],r["fullName"]]
        previous=prior.get(r["id"])
        if previous and previous["signature"]==signature and previous["checks"] is not None:return previous
        result={"id":r["id"],"name":r["name"],"signature":signature,"checks":None}
        try:
            tree=fetch("https://api.github.com/repos/"+quote(r["fullName"],safe="/")+"/git/trees/"+quote(r["defaultBranch"],safe="")+"?recursive=1",github_headers(token))
            if tree["truncated"] is not False:raise SourceError("truncated_tree")
            result["checks"]=tree_checks([x["path"] for x in tree["tree"]])
        except (SourceError,KeyError,TypeError,ValueError):pass
        return result
    with ThreadPoolExecutor(max_workers=4) as executor:return list(executor.map(scan,repos))

def contribution_series(username,days,token,today,fetch=request):
    start=today-timedelta(days=days-1)
    query="""query($login:String!,$from:DateTime!,$to:DateTime!){
      user(login:$login){contributionsCollection(from:$from,to:$to){
        restrictedContributionsCount totalCommitContributions totalPullRequestContributions
        totalIssueContributions totalPullRequestReviewContributions totalRepositoryContributions
        contributionCalendar{totalContributions weeks{contributionDays{date contributionCount}}}
      }}
    }"""
    reply=fetch("https://api.github.com/graphql",github_headers(token),{"query":query,"variables":{"login":username,"from":f"{start}T00:00:00Z","to":f"{today}T23:59:59Z"}})
    if reply.get("errors"):raise SourceError("graphql_error")
    collection=reply["data"]["user"]["contributionsCollection"]
    if integer(collection["restrictedContributionsCount"]):raise SourceError("restricted_calendar")
    cal=collection["contributionCalendar"]
    data=contribution_detail({"total":integer(cal["totalContributions"]),"from":str(start),"to":str(today)},cal["weeks"],start,today)
    data["daily"]=sorted([{"date":d["date"],"count":integer(d["contributionCount"])} for w in cal["weeks"] for d in w["contributionDays"] if str(start)<=d["date"]<=str(today)],key=lambda d:d["date"])
    data["categories"]={k:integer(collection[v]) for k,v in (("Commits","totalCommitContributions"),("Pull requests","totalPullRequestContributions"),("Issues","totalIssueContributions"),("Reviews","totalPullRequestReviewContributions"),("Repositories","totalRepositoryContributions"))}
    return data

def external(username,token,fetch=request):
    # Search public issues and PRs outside this account; reviewed PRs are not review counts.
    base=f"is:public -user:{username}"
    specs={"pullRequests":f"author:{username} is:pr","issues":f"author:{username} is:issue","reviewedPRs":f"reviewed-by:{username} is:pr","mergedPRs":f"author:{username} is:pr is:merged"}
    counts={};repos=set();complete=True;examples={}
    for name,query in specs.items():
        seen=set();total=None
        for page in range(1,11):
            url="https://api.github.com/search/issues?"+urlencode({"q":base+" "+query,"per_page":100,"page":page})
            reply=fetch(url,github_headers(token))
            if reply["incomplete_results"] is not False:raise SourceError("incomplete_search")
            count=integer(reply["total_count"])
            if total is None:total=count
            if total!=count:raise SourceError("changing_search")
            for item in reply["items"]:
                full=item["repository_url"].removeprefix("https://api.github.com/repos/")
                if not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+",full) or full.split("/")[0].casefold()==username.casefold():raise SourceError("external_scope_mismatch")
                repos.add(full);seen.add(integer(item["id"]))
                examples[item["id"]]={"repository":full,"url":item["html_url"],"date":item["updated_at"]}
            if len(seen)>=total or len(reply["items"])<100:break
        counts[name]=total
        if len(seen)!=total:complete=False
    return {"counts":counts,"repositoryCount":len(repos) if complete else None,"repositories":sorted(repos),"completeRepositoryInventory":complete,"recent":sorted(examples.values(),key=lambda x:x["date"],reverse=True)[:5],"scope":"All-time public issue/PR search for current account, excluding owned repositories; reviewed PRs, not review events; commits excluded."}
def provider_available(url):
    # Existing provider only. Never publish or trust arbitrary remote SVG contents.
    try:
        with build_opener(NoRedirect).open(Request(url,headers={"User-Agent":"profile-insights-refresh","Accept":"image/svg+xml"}),timeout=8) as resp:
            return resp.status==200 and resp.headers.get_content_type()=="image/svg+xml" and b"<svg" in resp.read(4096)
    except (OSError,ValueError):return False
def collect(inventory,old,live,awesome_url):
    now=datetime.now(timezone.utc);when=now.isoformat(timespec="seconds")
    repos=[r for r in inventory["repositories"] if r["visibility"]=="public" and not any(r[k] for k in ("archived","disabled","fork"))]
    if not live:return old
    user=inventory["username"];token=os.getenv("GITHUB_TOKEN");graph=os.getenv("PROFILE_GITHUB_READ_TOKEN") or token
    # Use public unauthenticated requests for cross-repository search if no public read token is configured.
    search_token=os.getenv("PROFILE_GITHUB_READ_TOKEN") or token
    out={}
    for key,label,operation in (
        ("daily","GitHub GraphQL contribution detail",lambda:contribution_series(user,365,graph,now.date()) if graph else (_ for _ in ()).throw(SourceError("not_configured"))),
        ("external","GitHub public issue/PR search",lambda:external(user,search_token)),
        ("health","GitHub default-branch tree checks",lambda:scan_health(repos,old.get("health",{}).get("data"),token)),
        ("awesome","Existing Awesome GitHub Stats provider",lambda:provider_available(awesome_url))):
        out[key]=tracked(old.get(key,{}),when,operation,source=label)
    return out
