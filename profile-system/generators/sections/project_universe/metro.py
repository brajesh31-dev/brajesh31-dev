"""The reference central interchange and actual language-based stations."""
from collections import defaultdict
from .canvas import luminance, rgb


def height(data):
    return max(445,160+84*len({repo["language"] for repo in data["metro"]}))


def draw(c,snapshot,data):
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

