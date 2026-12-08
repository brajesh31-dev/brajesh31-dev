"""Migrate the original Coding Activity block and maintain its controlled section."""
from html import escape

AFTER = b"<!-- PROFILE-SYSTEM:PROJECT-UNIVERSE-E07:END -->"
START = b"<!-- PROFILE-SYSTEM:CODING-ACTIVITY-E08:START -->"
END = b"<!-- PROFILE-SYSTEM:CODING-ACTIVITY-E08:END -->"
HEADING = "## ⏱️ Coding Activity"
GIF = "./assets/code-mode.gif"
WAKA_PROFILE = "https://wakatime.com/@Brajesh31"
WAKA_CHART = "https://wakatime.com/share/@Brajesh31/a6325579-60a8-4beb-ab7a-7d680bdbfbac.svg"
WAKA_STATS = "https://github-readme-stats.vercel.app/api/wakatime?username=brajesh31&theme=dracula&layout=compact"
RANKER_BADGE = "https://www.git-ranker.com/api/v1/badges/U_kgDOC7jPUA"
RANKER_PROFILE = "https://www.git-ranker.com/ko/users/brajesh31-dev"
CAPTION = "Tracking the hours behind the code."


def remove_legacy(document):
    title = HEADING.encode()
    if document.count(title) != 1:
        raise ValueError("Expected one original Coding Activity heading")
    first = document.index(title)
    if AFTER not in document[:first]:
        raise ValueError("Expected Coding Activity after E07")
    city = document.index("Contribution City</h3>".encode(), first)
    end = document.rindex(b'<table width="100%">', first, city)
    old = document[first:end]
    required = (GIF, f'href="{WAKA_PROFILE}"', WAKA_CHART, escape(WAKA_STATS), RANKER_BADGE, RANKER_PROFILE,
                CAPTION, "./assets/commit-clock.svg", "./assets/commit-weather.svg")
    if any(old.count(item.encode()) != 1 for item in required):
        raise ValueError("Original Coding Activity integrations are incomplete or duplicated")
    if old.count(b"<table ") != 3 or b"Contribution City" in old:
        raise ValueError("Unexpected legacy Coding Activity structure")
    return document[:first] + document[end:]


def outside_block(document):
    if document.count(START)!=1 or document.count(END)!=1 or document.count(AFTER)!=1:
        raise ValueError("Expected unique E07 and E08 boundaries")
    prefix, drop = document.split(START,1)
    _, suffix = drop.split(END,1)
    _, gap = prefix.split(AFTER,1)
    if gap not in (b"\n\n", b"\r\n\r\n"):
        raise ValueError("E08 must immediately follow E07")
    return prefix[:len(prefix)-len(gap)] + suffix


def replace(document, section):
    if START in document or END in document:
        clean = outside_block(document)
    else:
        clean = remove_legacy(document)
    if clean.count(AFTER)!=1:
        raise ValueError("Expected unique E07 closing marker")
    prefix,suffix = clean.split(AFTER,1)
    eol = b"\r\n" if suffix.startswith(b"\r\n") else b"\n"
    block = section.strip().encode().replace(b"\n",eol)
    updated = prefix+AFTER+eol*2+START+eol*2+block+eol*2+END+suffix
    if outside_block(updated)!=clean or updated.count(HEADING.encode())!=1:
        raise ValueError("Coding Activity migration changed unrelated README content")
    return updated


def picture(component, alt):
    base = f"./profile-system/generated/coding-activity/{component}"
    return (f'<picture><source media="(prefers-color-scheme: dark)" srcset="{base}/dark/visual.svg">'
            f'<source media="(prefers-color-scheme: light)" srcset="{base}/light/visual.svg">'
            f'<img src="{base}/dark/visual.svg" width="100%" alt="{escape(alt,quote=True)}"></picture>')


def render(clock_alt,weather_alt):
    return f"""{HEADING}

<table width="100%">
  <tr>
    <td width="60%" align="center" valign="middle">
      <a href="{WAKA_PROFILE}">
        <img src="{WAKA_CHART}" alt="Brajesh Kumar's WakaTime Coding Activity" width="100%" />
      </a>
    </td>
    <td width="40%" align="center" valign="middle">
      <img src="{GIF}" alt="Coding mode" width="100%" />
    </td>
  </tr>
</table>

<p align="center">
  <i>{CAPTION}</i>
</p>

<table width="100%">
  <tr>
    <td width="50%" align="center">{picture("commit-clock",clock_alt)}</td>
    <td width="50%" align="center">{picture("commit-weather",weather_alt)}</td>
  </tr>
</table>

<p align="center"><a href="./profile-system/documentation/seo/github-insights.md#productive-time"><picture><source media="(prefers-color-scheme: dark)" srcset="./profile-system/generated/github-insights/productive-time/dark/visual.svg"><source media="(prefers-color-scheme: light)" srcset="./profile-system/generated/github-insights/productive-time/light/visual.svg"><img src="./profile-system/generated/github-insights/productive-time/dark/visual.svg" width="100%" alt="Productive Time: Commits by hour · IST (UTC+05:30)"></picture></a></p>

<table width="100%">
  <tr>
    <th width="50%" align="center">Git Ranker</th>
    <th width="50%" align="center">WakaTime Statistics</th>
  </tr>
  <tr>
    <td width="50%" align="center" valign="middle">
      <a href="{RANKER_PROFILE}">
        <img src="{RANKER_BADGE}" alt="Git Ranker badge for brajesh31-dev" width="100%" />
      </a>
    </td>
    <td width="50%" align="center" valign="middle">
      <a href="{WAKA_PROFILE}">{picture("wakatime-profile","WakaTime coding statistics — public profile and source availability")}</a>
    </td>
  </tr>
</table>

<p align="center">{picture("divider","")}</p>
"""

