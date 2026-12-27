"""The reference central interchange and actual language-based stations."""
from collections import defaultdict
from html import escape
import math
from .canvas import luminance, rgb


def reference_height(data):
    return max(445,160+84*len({repo["language"] for repo in data["metro"]}))


def draw_reference(c,snapshot,data):
    c.title("C O M M I T  M E T R O","Every line is a language, every stop a project",color=c.green)
    groups=defaultdict(list)
    for repo in data["metro"]:
        groups[repo["language"]].append(repo)
    ordered=sorted(groups,key=lambda name:(-len(groups[name]),name or ""))
    cx,cy=520,c.height/2+20
    for i,language in enumerate(ordered):
        repos=groups[language]
        y=133+i*84
        color=c.paint(language)
        slope=(cy-y)/124
        side=(cy-y)/130
        # Small quadratic bends preserve the reference spokes while steering the train smoothly.
        route=(f"M190 {y}H389Q396 {y} 403 {y+7*slope:.1f}"
               f"L513 {cy-7*slope:.1f}Q520 {cy:.1f} 527 {cy-7*side:.1f}"
               f"L643 {y+7*side:.1f}Q650 {y} 657 {y}H1001")
        c.path(route,color,9,'stroke-linejoin="round" stroke-linecap="round"')
        c.add(f'<rect x="31" y="{y-14}" width="142" height="28" rx="14" fill="{color}"/>')
        ink="#182035" if luminance(rgb(color))>.19 else "#ffffff"
        c.text(102,y+4,(language or "Unclassified").upper(),11,ink,"middle",fit=126,weight=700)
        split=(len(repos)+1)//2
        for j,repo in enumerate(repos):
            if j<split:
                x=195+(j+1)*190/(split+1)
                fit=min(182,2*190/(split+1)-9)
            else:
                x=660+(j-split+1)*330/(len(repos)-split+1)
                fit=min(182,2*330/(len(repos)-split+1)-9)
            c.circle(x,y,9,c.bg,color,'stroke-width="4" data-station="true"')
            c.text(x,y+(27 if j%2 else -17),repo["name"],12,anchor="middle",fit=fit,weight=700,outline=True)
        period=14+i*3
        c.moving(route,period,-i*.55,rest=13,orientation="auto",fade=True)
        c.add(f'<rect x="-17" y="-7" width="34" height="14" rx="5" fill="#eef6ff" stroke="{color}" stroke-width="2"/>',
              f'<rect x="-12" y="-4" width="10" height="8" rx="2" fill="{color}"/>',
              f'<rect x="2" y="-4" width="10" height="8" rx="2" fill="{color}"/>')
        c.add("</g>")
    c.avatar_at(cx,cy,33,c.wire)
    c.add(f'<rect x="437" y="{cy+39:g}" width="166" height="23" rx="11" fill="{c.bg}"/>')
    c.text(cx,cy+55,"@"+snapshot["username"],13,anchor="middle",weight=700)


STATIONS=7
ROW_HEIGHT=66

def lines(data):
    groups=defaultdict(list)
    for repo in data["metro"]:
        groups[repo["language"]].append(repo)
    return sorted(groups.items(),key=lambda pair:(-len(pair[1]),pair[0] or ""))

def height(data):
    return (reference_height(data) if len(data["metro"])<=10 else
            147+sum(30+ROW_HEIGHT*math.ceil(len(repos)/STATIONS) for _,repos in lines(data)))

def draw(c,snapshot,data):
    if len(data["metro"])<=10:
        return draw_reference(c,snapshot,data)
    c.title("C O M M I T  M E T R O","Every line is a language, every stop a project",
            "Latest repositories · additional rows keep all station names readable.",c.green)
    c.avatar_at(48,119,17,c.wire)
    c.text(75,123,"@"+snapshot["username"],12,weight=700)
    c.text(1003,123,f'{len(data["metro"]):,} stations',12,c.muted,"end",True)
    c.path(f"M48 140V{c.height-20}",c.wire,5,'stroke-linecap="round"')
    y=145
    station=0
    for language,repos in lines(data):
        color=c.paint(language)
        c.add(f'<rect x="72" y="{y}" width="156" height="24" rx="12" fill="{color}"/>')
        ink="#182035" if luminance(rgb(color))>.19 else "#ffffff"
        c.text(150,y+16,(language or "Unclassified").upper(),11,ink,"middle",fit=144,weight=700)
        c.text(1004,y+16,f'{len(repos)} stops',11,c.muted,"end",True)
        y+=30
        for start in range(0,len(repos),STATIONS):
            row=repos[start:start+STATIONS]
            cy=y+13
            xs=[145+j*127 for j in range(len(row))]
            route=f"M48 {cy}H{max(xs[-1]+35,230)}"
            c.path(route,color,6,'stroke-linecap="round"')
            for repo,x in zip(row,xs):
                c.add(f'<g><title>{escape(repo["name"])}</title>')
                c.circle(x,cy,8,c.bg,color,'stroke-width="3.5" data-station="true"')
                c.text(x,cy+25,repo["name"],11,anchor="middle",fit=120,weight=700,outline=True)
                c.add("</g>")
                station+=1
            if start==0:
                c.moving(route,13+station%7,-station*.1,rest=13,orientation="auto",fade=True)
                c.add(f'<rect x="-13" y="-6" width="26" height="12" rx="4" fill="#eef6ff" stroke="{color}" stroke-width="2"/>',
                      f'<rect x="-8" y="-3" width="6" height="6" rx="2" fill="{color}"/>',
                      f'<rect x="2" y="-3" width="6" height="6" rx="2" fill="{color}"/>',"</g>")
            y+=ROW_HEIGHT
    c.text(1004,c.height-12,f'{station} real public stations',11,c.muted,"end",True)
