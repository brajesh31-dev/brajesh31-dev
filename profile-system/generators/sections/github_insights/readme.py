"""E10: narrow migration and full-width paired SVG presentation."""
import re
from html import escape
AFTER=b"<!-- PROFILE-SYSTEM:LANGUAGE-ANALYTICS-E09:END -->"
START=b"<!-- PROFILE-SYSTEM:GITHUB-INSIGHTS-E10:START -->"
END=b"<!-- PROFILE-SYSTEM:GITHUB-INSIGHTS-E10:END -->"
HEADING="## 📊 GitHub Statistics & Insights"
FOLDER="generated/github-insights"
DOC="documentation/seo/github-insights.md"
KEYS=("overview","rhythm","summary","productive-time","activity-field-guide","breakdown","monthly","chronicle","contribution-dna","fingerprint","pulse","growth","freshness","engineering-health","open-source","release-timeline","packages","workflows","milestones","impact","divider")
ORIGINALS=(
("https://github-readme-stats-fast.vercel.app/api?username=brajesh31-dev&include_all_commits=true&show=reviews,discussions_started,discussions_answered,prs_merged,prs_merged_percentage&rank_icon=default&theme=github_dark&hide_border=true&show_icons=true&number_format=long&disable_animations=true","Original GitHub Overview"),
("https://streak-stats.demolab.com/?user=brajesh31-dev&theme=neon&hide_border=true&date_format=j%20M%5B%20Y%5D&border_radius=10&background=0D1117&ring=00C7FF&fire=00C7FF&currStreakNum=00C7FF&sideNums=00C7FF&sideLabels=C9D1D9&dates=8B949E&stroke=30363D&cache=latest","Original GitHub Streak"),
("https://github-profile-summary-cards.vercel.app/api/cards/stats?username=brajesh31-dev&theme=github_dark","Original GitHub Summary Stats"),
("https://github.com/brajesh31-dev/brajesh31-dev/blob/7c8cb67465cbdbe6185932aa00d5046c8b46d054/profile-system/generated/coding-activity/productive-time/productive-time.svg","Original Commit Hour Chart"),
("https://user-images.githubusercontent.com/74038190/212741999-016fddbd-617a-4448-8042-0ecf907aea25.gif","Original Octocat Activity GIF"),
("https://awesome-github-stats.azurewebsites.net/user-stats/brajesh31-dev?cardType=level-alternate&theme=tokyonight&preferLogin=true","Original Awesome GitHub Stats"),
("https://github-trophies.vercel.app/?username=brajesh31-dev&theme=darkhub&no-frame=true&no-bg=true&margin-w=8&row=2&column=6&cache=latest1","Original GitHub Trophies"),
("https://github-profile-summary-cards.vercel.app/api/cards/profile-details?username=brajesh31-dev&theme=github_dark","Original Contribution Activity"))
def remove_legacy(document):
    if document.count(AFTER)!=1: raise ValueError("Missing E09 boundary")
    prefix,tail=document.split(AFTER,1)
    pattern=rb"^### [^\r\n]*GitHub Stats\r?\n\r?\n### [^\r\n]*GitHub Overview\r?\n.*?(?=^## [^\r\n]*Developer Terminal\r?$)"
    matches=list(re.finditer(pattern,tail,re.M|re.S))
    if matches:
        if len(matches)!=1: raise ValueError("Ambiguous legacy statistics")
        block=matches[0].group()
        for marker in (b"github-readme-stats-fast.vercel.app",b"streak-stats.demolab.com",b"assets/productive-time.svg",b"github-trophies.vercel.app",b"awesome-github-stats.azurewebsites.net",b"cards/profile-details",b"assets/impact-dashboard.svg",b"212741999-016fddbd-617a-4448-8042-0ecf907aea25.gif"):
            if marker not in block: raise ValueError("Unexpected legacy statistics inventory")
        tail=tail[:matches[0].start()]+tail[matches[0].end():]
    # Only remove the known commented duplicate, not surrounding social content.
    tail=re.sub(rb"^# [^\r\n]*GitHub Stats :\r?\n!\[\]\(https://github-readme-stats\.vercel\.app/api\?username=brajesh31-dev&theme=radical[^\r\n]*\r?\n!\[\]\(https://github-readme-streak-stats\.herokuapp\.com/[^\r\n]*\r?\n\r?\n## [^\r\n]*GitHub Trophies\r?\n!\[\]\(\)\r?\n",b"",tail,flags=re.M)
    return prefix+AFTER+tail
def outside_block(document):
    if any(document.count(k)!=1 for k in (AFTER,START,END)): raise ValueError("E10 markers must be unique")
    prefix,rest=document.split(START,1)
    _,suffix=rest.split(END,1)
    _,gap=prefix.split(AFTER,1)
    if gap not in (b"\n\n",b"\r\n\r\n"): raise ValueError("E10 must follow E09")
    return prefix[:-len(gap)]+suffix
def replace(document,section):
    clean=outside_block(document) if START in document or END in document else remove_legacy(document)
    before,after=clean.split(AFTER,1)
    nl=b"\r\n" if after.startswith(b"\r\n") else b"\n"
    result=before+AFTER+nl*2+START+nl*2+section.strip().encode().replace(b"\n",nl)+nl*2+END+after
    if outside_block(result)!=clean: raise ValueError("E10 scope mismatch")
    return result
def picture(key,alt,width=100,href=None):
    p=f"./profile-system/{FOLDER}/{key}"
    img=f'<picture><source media="(prefers-color-scheme: dark)" srcset="{p}/dark/visual.svg"><source media="(prefers-color-scheme: light)" srcset="{p}/light/visual.svg"><img src="{p}/dark/visual.svg" width="{width}%" alt="{escape(alt,quote=True)}"></picture>'
    return img if key=="divider" else f'<a href="{escape(href or ("./profile-system/"+DOC+"#"+key),quote=True)}">{img}</a>'
def render(desc,awesome_available=False):
    def orig(i,width):
        url,alt=ORIGINALS[i]
        if i==5 and not awesome_available:return picture("awesome-fallback","Developer Statistics — original Awesome GitHub Stats provider unavailable",width,url)
        href=url if i in (4,5) else "https://github.com/brajesh31-dev"
        return f'<a href="{escape(href,quote=True)}"><img src="{escape(url,quote=True)}" alt="{escape(alt,quote=True)}" width="{width}%"></a>'
    def row(*arts):return '<p align="center">'+''.join(arts)+'</p>'
    def art(k,w=100):return picture(k,desc[k],w)
    def pair(a,b):return row(art(a,50),art(b,50))
    parts=[HEADING,
           "### GitHub Overview & Account Activity",row(orig(0,50),orig(1,50)),pair("overview","rhythm"),
           "### Coding Statistics & Productivity",row(orig(2,50),art("summary",50)),row(orig(4,48),art("activity-field-guide",48)),pair("breakdown","monthly"),
           "### Contribution Activity",row(orig(7,100)),row(art("chronicle")),pair("contribution-dna","fingerprint"),row(art("pulse")),
           "### Repository Intelligence",pair("growth","freshness"),row(art("engineering-health")),row(art("open-source")),
           "### Releases, Milestones & Developer Impact",row(art("release-timeline")),row(art("packages")),
           '<p align="center"><a href="./profile-system/documentation/engineering/package-catalog.md"><strong>Browse the package catalog</strong></a> · <a href="https://github.com/brajesh31-dev?tab=packages&amp;visibility=public">Live GitHub Packages directory</a><br><sub>The download chart tracks npmjs.com only.</sub></p>',
           row(art("workflows")),row(orig(6,100)),row(art("milestones")),row(art("impact")),row(art("divider"))]
    return "\n\n".join(parts)+"\n"
