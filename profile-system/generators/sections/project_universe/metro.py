"""Lay out metropolitan routes with stations on both sides of an interchange."""
from collections import defaultdict


def height(data):
    return 212+74*max(1,len({r["language"] for r in data["metro"]}))


def draw(c, snapshot, data):
    c.title("COMMIT METRO", "Every line is a language, every stop a project", color=c.green, size=33)
    groups = defaultdict(list)
    for repo in data["metro"]:
        groups[repo["language"]].append(repo)
    hub_y=(124+c.height-56)/2
    for i,(language,repos) in enumerate(groups.items()):
        y=136+i*74
        dest=y+31 if y<hub_y else y-31
        switch=420+((i%3)-1)*24
        route=f"M48 {y}H{switch}Q{switch+21} {y} {switch+35} {(y+dest)/2:.1f}Q{switch+52} {dest} {switch+74} {dest}H952"
        color=c.color(language)
        c.path(route,color,6,'stroke-linecap="round" stroke-linejoin="round"')
        c.badge(65,y,language,13)
        c.text(53,y-19,language or "Unclassified",15,color,fit=155,weight=650)
        c.circle(950,dest,7,c.bg,color,'stroke-width="3"')
        c.moving(route,10+i%6,-i*2.2,rest=14+(i*9)%68,orientation="auto",fade=True)
        c.add(f'<rect x="-13" y="-6" width="26" height="12" rx="4" fill="{c.ink}" stroke="{c.bg}" stroke-width="1.5"/>')
        c.path("M-7 0h4m3 0h4m3 0h3",color,2)
        c.add("</g>")
        sides=(repos[::2],repos[1::2]) if i%2==0 else (repos[1::2],repos[::2])
        for side,station_list in enumerate(sides):
            station_y=y if not side else dest
            lo,hi=(121,387) if not side else (575,920)
            for j,repo in enumerate(station_list):
                x=lo+(hi-lo)*(j+.45)/max(len(station_list),1)
                c.circle(x,station_y,6,c.bg,color,'stroke-width="3"')
                c.text(x,station_y+22,repo["name"],15,anchor="middle",
                       fit=min(190,(hi-lo)/max(len(station_list),1)-4),weight=630)
    if not groups:
        c.text(38,155,"No eligible public repositories",21,c.muted)
    c.avatar_at(504,hub_y,30,c.green)
    c.text(504,hub_y+58,f'@{snapshot["username"]}',15,c.muted,"middle",True,fit=157)

