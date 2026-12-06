"""Reference Thunderstorm artwork and five compatible atmospheric states."""
import math
from random import Random

# Original cloud silhouettes and storm bolt from the supplied Version 2 artwork.
CLOUD_BACK = "M45 123C28 123 25 103 40 97C38 82 59 75 71 87C80 70 104 72 111 86C131 79 144 95 139 109C150 122 135 126 126 126Z"
CLOUD_FRONT = "M39 133C18 133 20 110 35 105C32 86 59 76 71 94C81 76 106 78 116 95C135 88 151 102 145 117C161 125 149 138 134 138H41Z"
STORM_BOLT = "M85.5 133L75.5 153L88 151L78.5 174L106 143L92 144.5L99 133Z"


def clouds(card, partly=False):
    transform = "translate(46 35) scale(1.68)" if partly else "scale(2)"
    edge = "#82b2c5" if card.theme=="dark" else "#63829a"
    card.add(f'<g transform="{transform}"><g class="motion" style="animation:cloud-back 14s ease-in-out infinite">')
    card.add(f'<path d="{CLOUD_BACK}" fill="url(#cloud-deep)"/>')
    card.add('</g><g class="motion" style="animation:cloud-front 11s ease-in-out infinite">')
    card.add(f'<path d="{CLOUD_FRONT}" fill="url(#cloud-front)" stroke="{edge}" stroke-width=".65"/>')
    card.add("</g></g>")


def rain(card, storm):
    rng = Random(208)
    count = 19 if storm else 13
    for idx in range(count):
        x = 69+(idx%7)*34+rng.uniform(-6,7)
        y = 285+(idx//7)*36+rng.uniform(-3,7)
        period = 2.4+rng.random()*.9
        card.add(f'<g data-rain="{idx}" class="motion" style="animation:rainfall {period:.2f}s linear {-rng.random()*period:.2f}s infinite">')
        card.path(f"M{x:.2f} {y:.2f}l-10 20","cyan",1.65, 'stroke-linecap="round" opacity=".69"')
        card.add("</g>")
    for i,(x,y,rx,ry) in enumerate(((88,390,18,4.4),(248,394,24,5),(179,401,15,4))):
        card.add(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="none" stroke="{card.color("cyan")}" opacity=".33" class="motion" style="transform-origin:{x}px {y}px;animation:ripple {3.7+i*.55}s ease-out {-i*1.2}s infinite"/>')
    if storm:
        energy = "#a8fff2" if card.theme=="dark" else card.color("cyan")
        card.add(f'<g transform="scale(2)"><path d="{STORM_BOLT}" fill="{energy}" opacity=".83" class="motion" style="animation:energy 7s ease-in-out infinite"/></g>')


def sun(card, partly):
    x,y = (122,226) if partly else (172,249)
    card.circle(x,y,96,"url(#solar-glow)")
    card.add(f'<g data-rays="true" class="motion" style="transform-origin:{x}px {y}px;animation:rays 34s linear infinite">')
    for i in range(20):
        a = i*math.tau/20
        r = 79 if i%2==0 else 70
        card.path(f"M{x+54*math.cos(a):.2f} {y+54*math.sin(a):.2f}L{x+r*math.cos(a):.2f} {y+r*math.sin(a):.2f}",
                  "gold",1.5 if i%2 else 2.1,'opacity=".65" stroke-linecap="round"')
    card.add("</g>")
    card.circle(x,y,43,"url(#sun-core)","gold",'stroke-opacity=".7"')
    card.path(f"M{x-33} {y+17}q33 19 66 0","gold",1,'opacity=".45"')


def stars(card):
    rng = Random(28)
    for i in range(23):
        x,y = rng.randrange(38,316),rng.randrange(137,359)
        pulse = 3.5+rng.random()*4
        card.circle(x,y,rng.choice((.8,1.1,1.4,1.8)),"blue",
                    extra=f'opacity=".54" class="motion" style="animation:star {pulse:.2f}s ease-in-out {-i*.63:.2f}s infinite"')


def moon(card):
    card.circle(165,246,93,"url(#atmosphere)",extra='class="motion" style="animation:energy 8.5s ease-in-out infinite"')
    card.add(f'<path d="M202 202a52 52 0 1 0 15 78c-36 9-69-30-50-62 8-13 20-18 35-16Z" fill="{card.color("primaryText")}" opacity=".9"/>')
    card.path("M39 354Q147 322 314 358 M40 374Q166 345 302 378","blue",1.1,'opacity=".28"')


def aurora(card):
    for i,(x,y) in enumerate(((0,0),(4,29),(-7,61))):
        card.add(f'<g transform="translate({x} {y})"><path d="M20 270Q89 174 153 240T340 176Q263 298 160 264T20 282Z" fill="url(#aurora)" opacity="{.58-i*.1:g}" class="motion" style="animation:aurora {7+i*1.8}s ease-in-out {-i*2}s infinite"/></g>')


def scene(card,state):
    pal = card.palette
    dark = card.theme=="dark"
    sky = ("#1c3548","#13242d") if dark else ("#dbeaf1","#f1f8fa")
    cloud = ("#63869e","#314d63","#203b52") if dark else ("#b4cedc","#7b9db3","#57788f")
    gold = pal["gold"]
    card.definitions.extend((
        '<clipPath id="scene"><rect x="20" y="110" width="480" height="312" rx="7"/></clipPath>',
        '<clipPath id="atmospheric-effects"><rect x="21" y="111" width="311" height="310" rx="7"/></clipPath>',
        f'<linearGradient id="sky" x2="0" y2="1"><stop stop-color="{sky[0]}"/><stop offset="1" stop-color="{sky[1]}"/></linearGradient>',
        f'<linearGradient id="cloud-front" x2="0" y2="1"><stop stop-color="{cloud[0]}"/><stop offset=".62" stop-color="{cloud[1]}"/><stop offset="1" stop-color="{cloud[2]}"/></linearGradient>',
        f'<linearGradient id="cloud-deep" x2="0" y2="1"><stop stop-color="{cloud[0]}"/><stop offset="1" stop-color="{cloud[1]}"/></linearGradient>',
        f'<radialGradient id="atmosphere"><stop stop-color="{pal["cyan"]}" stop-opacity=".23"/><stop offset="1" stop-color="{pal["cyan"]}" stop-opacity="0"/></radialGradient>',
        f'<radialGradient id="solar-glow"><stop stop-color="{gold}" stop-opacity=".44"/><stop offset="1" stop-color="{gold}" stop-opacity="0"/></radialGradient>',
        f'<radialGradient id="sun-core" cx=".42" cy=".32"><stop stop-color="{ "#fff2bf" if dark else "#fbe0a0"}"/><stop offset="1" stop-color="{gold}"/></radialGradient>',
        f'<linearGradient id="aurora"><stop stop-color="{pal["green"]}" stop-opacity=".25"/><stop offset=".44" stop-color="{pal["green"]}"/><stop offset="1" stop-color="{ "#c1a0f5" if dark else "#754bb2"}" stop-opacity=".56"/></linearGradient>',
    ))
    card.styles.append("""
      @keyframes cloud-back{0%,100%{transform:translate(0,0)}50%{transform:translate(2.8px,-1.3px)}}
      @keyframes cloud-front{0%,100%{transform:translate(0,0)}50%{transform:translate(-2px,1.2px)}}
      @keyframes rainfall{0%{transform:translate(4px,-20px);opacity:0}19%,77%{opacity:.9}100%{transform:translate(-11px,21px);opacity:0}}
      @keyframes ripple{0%{transform:scale(.35);opacity:0}22%{opacity:.58}100%{transform:scale(1.38);opacity:0}}
      @keyframes energy{0%,100%{opacity:.65}50%{opacity:.95}}
      @keyframes rays{to{transform:rotate(360deg)}}
      @keyframes star{0%,100%{opacity:.25}50%{opacity:.72}}
      @keyframes aurora{0%,100%{transform:translate(-6px,5px) skewY(-2deg)}50%{transform:translate(9px,-7px) skewY(2deg)}}
      @keyframes airflow{0%,100%{transform:translateX(-6px);opacity:.21}50%{transform:translateX(8px);opacity:.52}}
    """)
    card.rect(20,110,480,312,"url(#sky)",7,f'stroke="{pal["border"]}" stroke-width="1.2"')
    card.add('<g clip-path="url(#scene)">')
    card.path("M20 190H500 M20 250H500 M20 310H500 M20 370H500","instrumentGrid",1,
              'stroke-dasharray="4 8" opacity=".62"')
    card.add('<g clip-path="url(#atmospheric-effects)">')
    card.circle(172,245,108,"url(#atmosphere)")
    card.path("M22 397Q81 386 143 396T330 397","instrumentGrid",1.2,'opacity=".65"')
    if state in {"Quiet","Aurora"}:
        stars(card)
        moon(card) if state=="Quiet" else aurora(card)
    if state in {"Clear","Partly Cloudy"}:
        sun(card,state=="Partly Cloudy")
    if state in {"Partly Cloudy","Rain","Thunderstorm"}:
        if state in {"Rain","Thunderstorm"}:
            rain(card,state=="Thunderstorm")
        clouds(card,state=="Partly Cloudy")
    if state!="Unavailable":
        card.path("M32 350Q68 337 105 349M209 367Q262 351 326 369","blue",1,
                  'class="motion" style="animation:airflow 8s ease-in-out infinite" opacity=".31"')
    card.add("</g></g>")

