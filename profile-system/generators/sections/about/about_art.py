"""Original technical illustrations for the About Me graphics."""

from textwrap import shorten, wrap

from generators.core.svg.builder import local_ref, node, serialize
from generators.components.gradients.stops import gradient
from generators.sections.header.header_art import svg

MONO = "ui-monospace, Consolas, monospace"
SANS = "system-ui, Helvetica, sans-serif"
CSS = """
@keyframes spin {to{transform:rotate(360deg)}}
@keyframes breathe {0%,100%{opacity:.48}50%{opacity:1}}
@keyframes scan {0%{transform:translateY(0);opacity:0}10%,90%{opacity:.8}100%{transform:translateY(var(--travel));opacity:0}}
@keyframes sweep {0%{transform:translateX(0);opacity:0}12%,88%{opacity:.62}100%{transform:translateX(var(--travel));opacity:0}}
@keyframes signal {to{stroke-dashoffset:-68}}
@keyframes reveal {0%{opacity:.32}35%,100%{opacity:1}}
@keyframes grow {from{transform:scaleX(0)}to{transform:scaleX(1)}}
.rotate{transform-box:fill-box;transform-origin:center;animation:spin var(--speed,18s) linear infinite}
.reverse{animation-direction:reverse}
.glow{animation:breathe var(--speed,4s) ease-in-out infinite;animation-delay:var(--delay,0s)}
.scan{animation:scan var(--speed,6s) ease-in-out infinite}
.sweep{animation:sweep var(--speed,9s) linear infinite}
.signal{stroke-dasharray:5 12;animation:signal var(--speed,1.6s) linear infinite}
.reveal{animation:reveal 4.8s ease both;animation-delay:var(--delay,0s)}
.progress{transform-box:fill-box;transform-origin:left;animation:grow var(--duration) linear infinite}
@media(prefers-reduced-motion:reduce){*{animation:none!important}.scan,.sweep,.progress{display:none}}
"""


def label(root, content, x, y, size, fill, weight=500, font=MONO, **attrs):
    return node(root, "text", str(content), x=x, y=y, font_size=size, fill=fill,
                font_weight=weight, font_family=font, **attrs)


def rect(root, x, y, width, height, fill, border="none", radius=10, **attrs):
    return node(root, "rect", x=x, y=y, width=width, height=height, rx=radius, fill=fill,
                stroke=border, **attrs)


def line(root, shape, color, size=1, **attrs):
    return node(root, "path", d=shape, fill="none", stroke=color, stroke_width=size,
                stroke_linecap="round", stroke_linejoin="round", **attrs)


def circle(root, x, y, r, fill="none", stroke="none", **attrs):
    return node(root, "circle", cx=x, cy=y, r=r, fill=fill, stroke=stroke, **attrs)


def panel(root, x, y, width, height, theme):
    return rect(root, x, y, width, height, theme["inner"], theme["border"], 11)


def frame(dimensions, title, desc, theme):
    w, h = dimensions
    root = svg(w, h, title, desc)
    defs = node(root, "defs")
    gradient(defs, "linearGradient", "edge", (0, .55, 1), [theme[k] for k in ("cyan", "blue", "purple")],
             x1="0%", y1="0%", x2="100%", y2="100%")
    gradient(defs, "linearGradient", "face", (0, 1), [theme["inner"], theme["surface"]],
             x1="0%", y1="0%", x2="100%", y2="100%")
    gradient(defs, "radialGradient", "radial", (0, 1), [theme["blue"], theme["inner"]])
    gradient(defs, "linearGradient", "ascii", (0, .52, 1), [theme[k] for k in ("cyan", "blue", "green")],
             x1="0%", y1="0%", x2="100%", y2="100%")
    rect(root, 1, 1, w-2, h-2, local_ref("face"), local_ref("edge"), 15, stroke_width=1.4)
    return root, defs


def photo(root, defs, avatar, x, y, radius, accent):
    circle(root, x, y, radius+3, "none", accent, stroke_width=1.6)
    if avatar:
        clip = node(defs, "clipPath", id="avatar-crop")
        circle(clip, x, y, radius)
        node(root, "image", x=x-radius, y=y-radius, width=radius*2, height=radius*2,
             preserveAspectRatio="xMidYMid slice", href="data:image/jpeg;base64," + avatar["image"],
             clip_path=local_ref("avatar-crop"))
    else:
        circle(root, x, y, radius, "none", accent, stroke_dasharray="2 4")


def grid(root, x, y, w, h, color):
    d = "".join(f"M{a} {y}v{h}" for a in range(x, x+w+1, 24))
    d += "".join(f"M{x} {b}h{w}" for b in range(y, y+h+1, 24))
    line(root, d, color, opacity=.28)


def orbit(root, x, y, radius, color, speed=18):
    group = node(root, "g", class_="rotate", style=f"--speed:{speed}s")
    circle(group, x, y, radius, "none", color, stroke_dasharray="5 8", opacity=.65)
    circle(group, x+radius, y, 4, color)
    circle(group, x-radius, y, 2.5, color)
    return group


def identity(cfg, theme, avatar, profile, values, dimensions):
    root, defs = frame(dimensions, "Developer Identity Studio",
                       f'{profile["name"]}, {profile["username"]}. Avatar-based ASCII portrait, twelve identity rows and GitHub activity statistics.',
                       theme)
    p, muted, cyan = (theme[k] for k in ("primary", "muted", "cyan"))
    node(defs, "style", CSS + "\n.portrait{animation:portrait-glow 10s ease-in-out infinite}"
         "\n@keyframes portrait-glow{0%,100%{opacity:.89}50%{opacity:1}}")
    for i, tone in enumerate(("red","amber","green")):
        circle(root, 28+i*22, 30, 5, theme[tone])
    label(root, f'{profile["username"]}@github ~ $ ./developer-identity --scan', 105, 36, 15, p, 650)
    circle(root, 1052, 30, 4, cyan, class_="glow")
    label(root, "IDENTITY", 1064, 36, 14, cyan, 740)
    line(root, "M20 53H1180", theme["border"])
    panel(root, 25, 70, 505, 464, theme)
    panel(root, 550, 70, 625, 464, theme)
    label(root, "VISUAL.IDENTITY / ASCII", 43, 98, 14, cyan, 760)
    grid(root, 45, 112, 456, 380, theme["blue"])
    circle(root, 271, 304, 182, local_ref("radial"), opacity=.15)
    for radius in (75, 125, 178):
        circle(root, 271, 303, radius, "none", theme["blue"], opacity=.28)
    orbit(root, 271, 303, 176, cyan, cfg["motion"]["radar"])
    line(root, "M66 303H481M271 118V487", theme["blue"], opacity=.4, stroke_dasharray="2 6")
    line(root, "M52 146v-24h24m401 0h24v24M52 466v24h24m401 0h24v-24", cyan, 2)
    if avatar:
        art = node(root, "g", class_="portrait")
        for i, row in enumerate(avatar["rows"]):
            label(art, row, 58, 139+10.75*i, 11, local_ref("ascii"), 650,
                  textLength=405, lengthAdjust="spacingAndGlyphs", class_="reveal",
                  style=f"--delay:{i*.035:.3f}s", **{"xml:space": "preserve"})
    else:
        label(root, "Avatar unavailable", 66, 280, 19, muted)
    line(root, "M52 132H502", theme["green"], 2, class_="scan",
         style=f'--travel:348px;--speed:{cfg["motion"]["scan"]}s')
    photo(root, defs, avatar, 464, 458, 27, cyan)
    label(root, "DEVELOPER PORTRAIT", 43, 516, 12, cyan, 690)

    label(root, "DEVELOPER / IDENTITY PROFILE", 572, 99, 14, cyan, 740)
    label(root, profile["name"], 572, 150, 43, p, 820, SANS)
    label(root, "@"+profile["username"], 575, 178, 17, theme["blue"], 650)
    label(root, profile["designation"]+" | "+profile["specialization"], 575, 205, 17, p, 640, SANS)
    line(root, "M572 222H1150", theme["border"])
    for i, (key, value) in enumerate(values["rows"]):
        y = 247+i*23.5
        label(root, key.upper(), 574, y, 12, muted, 690)
        line(root, f"M685 {y-3}H716", theme["border"], stroke_dasharray="2 4")
        label(root, value, 728, y, 13, p)
    for i, (key, value) in enumerate(values["stats"]):
        x = 25+i*231
        panel(root, x, 547, 220, 53, theme)
        label(root, key.upper(), x+12, 568, 10.5, muted, 680)
        label(root, f"{value:,}" if type(value) is int else "Unavailable", x+12, 589, 17, cyan, 760)
    for i, (word, tone) in enumerate(zip(("THINK","BUILD","INNOVATE","SHIP"), ("cyan","blue","purple","green"))):
        x = 612+i*140
        circle(root, x, 621, 3, theme[tone], class_="glow", style=f"--delay:{i*.45}s")
        label(root, word, x+10, 626, 11, theme[tone], 740)
    label(root, f'IDENTITY CORE / {profile["username"].upper()}', 27, 625, 11, cyan, 700)
    label(root, "CONTRIBUTIONS · TRAILING 365 DAYS", 27, 643, 10, muted)
    label(root, values["portfolio"], 1171, 643, 10, muted, text_anchor="end")
    return serialize(root)


def passport(cfg, theme, dimensions):
    root, defs = frame(dimensions, "Developer Passport", "Brajesh Kumar’s creative identity. Beyond the Code. Think, Create, Evolve.", theme)
    node(defs, "style", CSS)
    p, cyan, muted = (theme[k] for k in ("primary", "cyan", "muted"))
    grid(root, 18, 18, 1144, 252, theme["purple"])
    label(root, "DEVELOPER PASSPORT", 28, 38, 21, p, 770)
    label(root, "PERSONAL EDITION / BK", 1150, 36, 13, cyan, 710, text_anchor="end")
    for x,w in ((26,265),(306,481),(802,352)):
        panel(root, x, 56, w, 201, theme)
    orbit(root, 159, 149, 70, cyan, 26)
    circle(root,159,149,54,"none",theme["blue"],stroke_dasharray="2 4")
    line(root, "M159 101l42 24v48l-42 24-42-24v-48Z", cyan, 2.5)
    label(root, "BK", 159, 162, 34, cyan, 820, SANS, text_anchor="middle")
    label(root, "CREATOR ID", 159, 239, 12, cyan, 720, text_anchor="middle")
    label(root, "CREATIVE IDENTITY", 329, 85, 12, cyan, 700)
    label(root, "Beyond the Code", 329, 128, 35, p, 800, SANS)
    for i,(key,val) in enumerate(cfg["passport"]):
        y=156+i*24
        label(root,key.upper(),329,y,11,muted,690)
        label(root,val,450,y,15,p,620,SANS)
    for i,(word,tone) in enumerate((("THINK","cyan"),("CREATE","amber"),("EVOLVE","purple"))):
        x=864+i*106
        group=node(root,"g",transform=f"rotate({[-9,7,-5][i]} {x} 133)")
        circle(group,x,133,40,"none",theme[tone],stroke_dasharray="6 3",stroke_width=1.5,
               class_="glow", style=f"--delay:{i*.65}s")
        circle(group,x,133,33,"none",theme[tone],opacity=.65)
        line(group,f"M{x-13} 113h26m-26 38h26",theme[tone])
        label(group,word,x,138,12,theme[tone],760,text_anchor="middle")
    for n in range(39):
        x=844+7*n
        rect(root,x,211,2+(n*7)%4,27 if n%3 else 21,muted,radius=0,opacity=.6)
    line(root,"M-220 57l100 199",cyan,30,opacity=.13,class_="sweep",style="--travel:1390px;--speed:10s")
    label(root,"CREATE WITHOUT LIMITS",1150,279,13,cyan,780,text_anchor="end")
    return serialize(root)
