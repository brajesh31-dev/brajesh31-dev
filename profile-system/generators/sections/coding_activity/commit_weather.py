"""Render the atmospheric scene and bounded complete-week charts."""
from datetime import date
from .layout import Instrument
from .weather_states import scene


def date_range(week, year=True):
    start,end = (date.fromisoformat(week[key]) for key in ("from","to"))
    left = f"{start:%b} {start.day}" + (f", {start.year}" if start.year!=end.year else "")
    right = str(end.day) if start.month==end.month and start.year==end.year else f"{end:%b} {end.day}"
    return f"{left} – {right}" + (f", {end.year}" if year else "")


def direction(delta):
    if delta is None:
        return "Unavailable"
    if delta>0:
        return "Increased activity"
    return "Lower activity" if delta<0 else "Steady activity"


def description(record):
    data = record.get("data")
    if not data:
        return "Commit Weather. Complete weekly contribution history is unavailable."
    previous,current = data["weeks"][-2:]
    return (f'Commit Weather. {data["state"]} metaphor. {current["count"]:,} contributions for {date_range(current)}, '
            f'compared with {previous["count"]:,} for {date_range(previous)}. {direction(data["change"])}.'
            + (" Cached observation." if record["status"] == "cached" else ""))


def history_geometry(weeks):
    limit = max((w["count"] for w in weeks),default=0)
    width = (457-7*8)/8
    for index,week in enumerate(weeks,start=8-len(weeks)):
        height = max(1.2,48*(week["count"]/limit)) if limit else 1.2
        yield index,32+index*(width+8),width,height


def render(theme,palette,config,record):
    card = Instrument(theme,palette,config,"Commit Weather",description(record))
    data = record.get("data")
    state = data["state"] if data else "Unavailable"
    delta = data["change"] if data else None
    previous,latest = data["weeks"][-2:] if data else (None,None)
    card.begin("weatherBackground","ATMOSPHERE / 02","The intensity of my contributions","WEEKLY DATA")
    scene(card,state)
    label = {"Quiet":"QUIET", "Clear":"CLEAR", "Partly Cloudy":"PARTLY CLOUDY", "Rain":"ELEVATED ACTIVITY",
             "Thunderstorm":"ACTIVITY SURGE", "Aurora":"SUSTAINED HIGH ACTIVITY", "Unavailable":"DATA UNAVAILABLE"}[state]
    card.text(478,137,label,9.6,"green","end",700,True,limit=146)
    card.text(478,180,f'{latest["count"]:,}' if latest else "—",40,"primaryText","end",700,limit=146)
    card.text(478,200,"contributions",12,anchor="end")
    card.text(478,217,date_range(latest) if latest else "No complete reporting period",10,anchor="end",limit=146)
    card.path("M346 239H478","border",1.2)
    card.text(478,261,"PREVIOUS WEEK",10,anchor="end",mono=True)
    card.text(478,287,f'{previous["count"]:,}' if previous else "—",25,"primaryText","end",700,limit=146)
    card.text(478,304,date_range(previous,False) if previous else "—",10,anchor="end",limit=146)
    accent = "green" if delta is not None and delta>0 else "blue"
    text = "↑ HIGHER ACTIVITY" if accent=="green" else "↓ LOWER ACTIVITY" if delta is not None and delta<0 else "STEADY ACTIVITY" if delta==0 else "UNAVAILABLE"
    ink = card.color(accent)
    card.rect(346,333,132,29,accent,5,f'fill-opacity=".10" stroke="{ink}" stroke-opacity=".5"')
    card.text(412,351,text,10,accent,"middle",700,True,limit=121)
    card.text(33,410,"ACTIVITY METAPHOR",9,mono=True)
    card.separators()
    card.text(31,461,"8-WEEK CONTRIBUTION HISTORY",10,mono=True)
    weeks = data["weeks"] if data else []
    for index,x,width,height in history_geometry(weeks):
        week = weeks[index-(8-len(weeks))]
        card.rect(x,474,width,48,"instrumentSurface",3)
        card.rect(x,522-height,width,height,"green" if index==7 else "blue",2,
                  f'data-week="{index}" opacity="{.90 if week["count"] else .20}"')
    if not weeks:
        card.text(31,508,"Verified weekly history unavailable",12)
    else:
        first,end = date.fromisoformat(weeks[0]["from"]),date.fromisoformat(weeks[-1]["to"])
        card.text(31,537,f"{first:%b} {first.day}".upper(),9,mono=True)
        card.text(489,537,f"{end:%b} {end.day}".upper(),9,anchor="end",mono=True)
    card.path("M211 560V592","border",1.4)
    card.text(31,569,"WEEKLY CHANGE",9,mono=True)
    card.text(31,592,f"{delta:+,}" if delta else "0" if delta==0 else "—",20,accent,weight=700,limit=160)
    card.text(229,569,"CONTRIBUTION SIGNAL",9,mono=True)
    card.text(229,592,direction(delta),17,"primaryText",weight=700,limit=247)
    return card.render()

