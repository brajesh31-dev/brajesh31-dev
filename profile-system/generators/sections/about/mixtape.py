"""Animated cassette, twenty-six-sided reel details, and data-driven playlist."""

from textwrap import shorten, wrap

from generators.core.svg.builder import node, serialize
from generators.sections.about.about_art import (
    CSS, MONO, SANS, circle, frame, grid, label, line, panel, photo, rect,
)


def reel(root, x, y, accent, speed, reverse=False):
    outer = node(root, "g", class_="rotate reverse" if reverse else "rotate", style=f"--speed:{speed}s")
    circle(outer,x,y,53,"#14191f","#78818d",stroke_width=2)
    circle(outer,x,y,45,"#302b27","#65574e",stroke_width=6)
    for radius in (39,41,43,47):
        circle(outer,x,y,radius,"none","#8d6d50",opacity=.45)
    circle(outer,x,y,30,"#31383e","#afb6bd",stroke_width=2)
    for degree in range(0,360,45):
        line(outer,f"M{x} {y-10}v-19","#c4cacf",7,transform=f"rotate({degree} {x} {y})")
        circle(outer,x,y-36,2,accent,transform=f"rotate({degree} {x} {y})")
    circle(outer,x,y,10,"#0b0f14",accent,stroke_width=2)


def render(cfg, theme, avatar, profile, tracks, graph, year, dimensions, logos):
    root, defs = frame(dimensions, "Developer Mixtape — Latest Releases",
                       f'{profile["name"]}: '+", ".join(r["name"] for r in tracks)+
                       ". Animated repository playlist and 52-week public GitHub activity.", theme)
    p, muted, cyan = (theme[k] for k in ("primary","muted","cyan"))
    duration = cfg["motion"]["trackSeconds"]
    total = duration * max(1, len(tracks))
    styles = [CSS]
    grid(root,24,70,1152,578,theme["blue"])
    label(root, f'{profile["username"]} / developer-mixtape', 27, 38, 24, p, 770)
    label(root, f"LATEST RELEASES · VOL. {year}", 28, 60, 12, cyan, 690)
    circle(root, 1023, 32, 5, theme["green"], class_="glow")
    label(root, "NOW PLAYING", 1039, 38, 15, theme["green"], 780)

    panel(root, 24, 79, 611, 374, theme)
    rect(root,40,96,579,253,"#21262d","#717a85",23,stroke_width=2)
    rect(root,53,110,553,226,"#303841","#101419",15,stroke_width=2)
    for x in (62,597):
        for y in (121,325):
            circle(root,x,y,5,"#13181e","#a4aab0")
            line(root,f"M{x-2.5} {y}h5m-2.5 -2.5v5","#92979e",.8)
    rect(root,78,124,503,72,"#f0e9d6","#cbbf9e",7)
    label(root,profile["name"],95,151,24,"#222730",820,SANS)
    label(root,f"Latest releases, {year}",96,174,13,"#3e4855",680)
    photo(root,defs,avatar,543,160,23,cyan)
    rect(root,109,204,441,118,"#141a21","#85909b",15,stroke_width=2)
    rect(root,130,217,400,91,"#070c11","#464f59",19)
    line(root,"M170 238C260 222 401 222 492 238M170 279C260 294 401 294 492 279","#ae855e",5)
    line(root,"M170 238C260 222 401 222 492 238M170 279C260 294 401 294 492 279","#edbc80",1.8,
         class_="signal",style=f'--speed:{cfg["motion"]["tape"]}s')
    reel(root,184,263,cyan,cfg["motion"]["leftReel"])
    reel(root,475,263,theme["purple"],cfg["motion"]["rightReel"],True)
    panel(root,654,79,522,374,theme)
    label(root,"TRACKLIST",677,108,15,p,750)
    label(root,"CREATED UTC    ★",1150,108,11,muted,650,text_anchor="end")
    line(root,"M674 119H1156",theme["border"])
    for i,repo in enumerate(tracks):
        y=140+i*29
        accent=theme[cfg["language"].get(repo["language"],"muted")]
        label(root,f"{i+1:02}",681,y,12,muted,680)
        key={"Python":"python","JavaScript":"javascript","TypeScript":"typescript",
             "HTML":"html5","CSS":"css3","Go":"go","Rust":"rust"}.get(repo["language"])
        if key in logos:
            node(root,"path",d=logos[key],fill=accent,transform=f"translate(713 {y-11}) scale(.48)")
        else:
            circle(root,719,y-4,3,accent)
        label(root,shorten(repo["name"],width=30,placeholder="…") if " " in repo["name"]
              else repo["name"][:29]+("…" if len(repo["name"])>29 else ""),735,y,13,p,650)
        label(root,repo["createdAt"][:10],1083,y,11,muted,text_anchor="end")
        label(root,f'{repo["stars"]:,}',1150,y,11,muted,text_anchor="end")
    if not tracks:
        label(root,"Public repository playlist unavailable",678,154,15,muted)

    label(root,"TRACK INFORMATION",46,375,12,muted,730)
    panel(root,24,471,1152,174,theme)
    label(root,"CONTRIBUTION EQUALIZER",46,501,15,p,760)
    bars = graph.get("weekly")
    if bars is not None:
        label(root,f'52 × 7 DAYS · {graph["weeklyFrom"]} → {graph["weeklyTo"]} · {sum(bars):,} CONTRIBUTIONS',
              1150,501,11,muted,650,text_anchor="end")
    else:
        label(root,"WEEKLY CONTRIBUTION HISTORY UNAVAILABLE",1150,501,11,muted,650,text_anchor="end")
    line(root,"M46 618H1150",theme["border"])

    for i,repo in enumerate(tracks):
        start=i*100/len(tracks)
        end=(i+1)*100/len(tracks)
        start_state="0%{visibility:hidden}" if i else ""
        # A negative progress phase is unnecessary. Each visible slot spans one exact repeat.
        styles.append(f"@keyframes track-{i}{{{start_state}{start:.8f}%{{visibility:visible}}"
                      f"{end:.8f}%{{visibility:hidden}}100%{{visibility:hidden}}}}")
        styles.append(f".track-{i}{{animation:track-{i} {total}s steps(1,end) infinite}}")
        group=node(root,"g",class_=f"track-{i}",visibility="visible" if i==0 else "hidden",
                   id=f"track-{i+1}", style=f"--duration:{duration}s")
        accent=theme[cfg["language"].get(repo["language"],"muted")]
        language=repo["language"] or "Language unlisted"
        side="A" if i<5 else "B"
        rect(group,93,181,475,14,accent,radius=2)
        rect(group,95,180,222,16,"#181e27",radius=2)
        label(group,f"SIDE {side} · {language.upper()}",103,192,10,"#ffffff",760)
        y=139+i*29
        rect(group,673,y-16,483,22,accent,radius=4,opacity=.13)
        line(group,f"M674 {y-15}v20",accent,2)
        node(group,"polygon",points=f"699,{y-9} 706,{y-5} 699,{y-1}",fill=accent)
        label(group,repo["name"][:29]+("…" if len(repo["name"])>29 else ""),735,y+1,13,accent,650)
        label(group,repo["name"][:42]+("…" if len(repo["name"])>42 else ""),46,399,22,p,790,SANS)
        desc=repo["description"] or "No repository description supplied."
        for j,row in enumerate(wrap(desc, width=79,max_lines=1,placeholder="…")):
            label(group,row,46,420+j*11,11,muted,550)
        label(group,f'{language}  ·  ★ {repo["stars"]:,}  ·  {repo["createdAt"][:10]}',
              46,439,11,accent,700)
        key={"Python":"python","JavaScript":"javascript","TypeScript":"typescript",
             "HTML":"html5","CSS":"css3","Go":"go","Rust":"rust"}.get(repo["language"])
        if key in logos:
            node(group,"path",d=logos[key],fill=accent,transform="translate(592 384) scale(.72)")
        else:
            circle(group,600,392,5,accent)
        label(group,f'TRACK {i+1:02} / {len(tracks):02}',614,438,11,accent,750,text_anchor="end")
        rect(group,357,364,250,5,theme["border"],radius=2)
        rect(group,357,364,250,5,accent,radius=2,class_="progress")
        if bars is not None:
            ceiling=max(1,max(bars))
            for j,value in enumerate(bars):
                bar=1 if not value else 85*value/ceiling
                rect(group,48+j*21.1,618-bar,14,bar,accent,radius=1.6,
                     class_="reveal",opacity=.87,style=f"--delay:{j*.025:.3f}s")
    if bars is None:
        for index in range(52):
            rect(root,48+index*21.1,617,14,1,theme["border"],radius=0)
    label(root,"CONTINUOUS PLAY · 6 S PER TRACK",24,665,11,muted,700)
    label(root,"PUBLIC REPOSITORIES · LATEST CREATED",1174,665,11,muted,650,text_anchor="end")
    node(defs,"style","\n".join(styles))
    return serialize(root)
