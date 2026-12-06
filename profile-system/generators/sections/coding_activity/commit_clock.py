"""Render the reference chronograph and synchronize its four hourly signals."""
import math

from .layout import Instrument


def peak_hour(hours):
    if hours and max(hours):
        return hours.index(max(hours))
    return None


def description(record, config):
    data = record.get("data")
    if data is None:
        return "Commit Clock. Verified hourly commit data unavailable."
    hours = data["hours"]
    peak = peak_hour(hours)
    return (f'Commit Clock. {sum(hours):,} authored commits across {sum(v>0 for v in hours)} active hourly buckets. '
            f'Peak hour: {f"{peak:02d}:00" if peak is not None else "none"}. '
            f'{data["from"]} through {data["to"]} in {config["timezone"]}. '
            f'Hourly counts from 00 to 23: {", ".join(map(str,hours))}.'
            + (" Cached observation." if record["status"] == "cached" else ""))


def radial(card, hour, size, color, width, opacity=1):
    card.path(f"M260 176V{176-size:.4f}", color, width,
              f'transform="rotate({hour*15} 260 260)" opacity="{opacity:g}"')


def geometry(hour, value, maximum):
    return 32+hour*19.15, max(1.5, 47*value/maximum if maximum else 0), 4+(43*value/maximum if maximum else 0)


def frame_animation(card, hour, start_hour, seconds):
    relative = (hour-start_hour)%24
    start, end = relative*100/24, (relative+1)*100/24
    keyframes = ("0%{opacity:0}" if relative else "") + f"{start:.9f}%{{opacity:1}}{end:.9f}%{{opacity:0}}"
    if relative < 23:
        keyframes += "100%{opacity:0}"
    card.styles.append(f"@keyframes bucket{hour}{{{keyframes}}}")
    return f'opacity="{int(relative==0)}" class="motion" style="animation:bucket{hour} {seconds}s steps(1,end) infinite"'


def render(theme, palette, config, record):
    card = Instrument(theme,palette,config,"Commit Clock",description(record, config))
    data = record.get("data")
    hours = data["hours"] if data else None
    peak = peak_hour(hours)
    maximum = max(hours) if hours else 0
    initial = peak if peak is not None else 0
    duration = config["scanSeconds"]
    card.begin("clockBackground","CHRONOGRAPH / 01","The rhythm of my commits",config["timezoneLabel"])
    cyan, blue = (palette[k] for k in ("cyan","blue"))
    card.definitions.extend((
        f'<radialGradient id="ambient"><stop stop-color="{cyan}" stop-opacity=".12"/><stop offset="1" stop-color="{cyan}" stop-opacity="0"/></radialGradient>',
        f'<linearGradient id="activity" x1="260" y1="129" x2="260" y2="176" gradientUnits="userSpaceOnUse"><stop stop-color="{blue}"/><stop offset="1" stop-color="{cyan}"/></linearGradient>',
    ))
    card.circle(260,260,165,"url(#ambient)")
    for r, extra in ((148,'stroke-width="1.4"'),(132,'stroke-dasharray="2 6"'),(111,'opacity=".45"'),(83,'opacity=".6"')):
        card.circle(260,260,r,stroke="instrumentGrid",extra=extra)
    for tick in range(96):
        major = tick%4==0
        card.path(f"M260 118V{110 if major else 116}","secondaryText",1.4 if major else .6,
                  f'data-tick="{tick}" transform="rotate({tick*3.75:g} 260 260)" opacity=".6"')
    for hour in range(0,24,3):
        angle = hour*math.pi/12
        card.text(260+166*math.sin(angle),264-166*math.cos(angle),f"{hour:02d}",11,anchor="middle",mono=True)
    card.separators()
    card.text(31,461,"24-HOUR ACTIVITY TRACE",10,mono=True)
    colors = ["gold" if hour==peak else "cyan" for hour in range(24)]
    for hour, value in enumerate(hours if hours is not None else [0]*24):
        x, bar, segment = geometry(hour,value,maximum)
        color = colors[hour]
        radial(card,hour,segment,"url(#activity)" if color=="cyan" and value else color,10,.86 if value else .14)
        card.rect(x,520-bar,12,bar,color,1.6, f'data-bar="{hour}" opacity="{.82 if value else .12}"')
    for label,x,anchor in (("00:00",31,"start"),("12:00",260,"middle"),("23:59",489,"end")):
        card.text(x,537,label,9,anchor=anchor,mono=True)
    card.circle(260,260,73,"instrumentSurface","border", 'stroke-width="1.4"')
    card.circle(260,260,66,stroke="instrumentGrid",extra='stroke-dasharray="2 4"')
    card.text(260,228,"HOUR SCAN",9,anchor="middle",mono=True)
    card.text(260,300,"COMMITS",9,anchor="middle",mono=True)
    if hours is None:
        card.text(260,252,"—",22,"cyan","middle",700)
        card.text(260,281,"UNAVAILABLE",12,"primaryText","middle",700,True)
    else:
        angle = initial*15
        card.styles.append("@keyframes sweep{from{transform:rotate(0deg)}to{transform:rotate(360deg)}}")
        card.add(f'<g transform="rotate({angle} 260 260)"><g class="motion" style="transform-origin:260px 260px;animation:sweep {duration}s linear infinite;transform:rotate(0deg)">')
        card.path("M260 184V116","cyan",1.6, 'data-scanner="true" opacity=".78"')
        card.add("</g></g>")
        for hour,value in enumerate(hours):
            x, bar, segment = geometry(hour,value,maximum)
            frame = frame_animation(card,hour,initial,duration)
            card.add(f'<g data-hour="{hour}" {frame}>')
            color = colors[hour]
            radial(card,hour,segment,color,11)
            card.rect(x-1,520-bar-1,14,bar+2,color,1.6,
                      f'fill-opacity=".45" stroke="{card.color(color)}" stroke-width="1"')
            card.text(260,253,f"{hour:02d}:00",22,"cyan","middle",700)
            card.text(260,283,f"{value:,}",31,"primaryText","middle",700,limit=122)
            card.add("</g>")
    card.path("M198 560V592 M359 560V592","border",1.4)
    values = (f"{peak:02d}:00–{peak:02d}:59" if peak is not None else "—",
              f"{sum(hours):,}" if hours is not None else "—",
              f"{sum(v>0 for v in hours)}/24" if hours is not None else "—")
    for i,(x,label,value) in enumerate(zip((31,214,375),("PEAK HOUR","TOTAL COMMITS","ACTIVE HOURS"),values)):
        card.text(x,569,label,9,"gold" if i==0 else "secondaryText",mono=True)
        card.text(x,592,value,17 if i==0 else 19,"primaryText",weight=700,limit=111 if i==2 else 149)
    return card.render()

