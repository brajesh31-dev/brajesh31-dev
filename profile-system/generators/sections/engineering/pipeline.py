"""A timed, illustrative serpentine GitOps delivery architecture."""

from math import pi

from generators.core.svg.builder import node, serialize
from generators.sections.about.about_art import CSS, SANS, circle, frame, grid, label, line, panel, rect

TRACK = "M30 211H1160A77 77 0 0 1 1160 365H99A77 77 0 0 0 99 519H443"
SUCCESS = "M443 519H507Q522 519 522 504V478Q522 468 534 468H551"
FAILURE = "M443 519H507Q522 519 522 534V555Q522 565 534 565H551"
RECOVERY = "M635 601V615Q635 627 647 627H721Q735 627 735 615V385Q735 375 748 375H784V365"
TRACK_LENGTH = (1160-30) + (1160-99) + 154*pi + (443-99)

FALLBACKS = {
    "lock": "M5 10h14v11H5ZM8 10V7a4 4 0 0 1 8 0v3m-4 4v3",
    "trivy": "M12 2 22 6v6c0 4-5 8-10 10C7 20 2 16 2 12V6Zm-5 9 3 3 7-7",
    "signature": "M4 18l4-1L20 5l-3-3L5 14Zm5 3h12",
    "kyverno": "M12 2l9 5v10l-9 5-9-5V7Zm0 7-4 3 4 3 4-3Z",
    "livekit": "M2 8h4v8H2Zm8-5h4v18h-4Zm8 4h4v10h-4Z",
}


def brand(root, key, x, y, size, tint, logos):
    group=node(root,"g",transform=f"translate({x:g} {y:g}) scale({size/24:g})",
               aria_hidden="true", **{"data-icon":key})
    if key in logos:
        node(group,"path",d=logos[key]["path"],fill=tint)
    else:
        line(group,FALLBACKS.get(key,FALLBACKS["signature"]),tint,1.7)


def block(root,x,y,w,h,color,theme):
    depth=10
    group=node(root,"g",transform=f"translate({x:g} {y:g})")
    node(group,"polygon",points=f"0,0 {depth},-{depth} {w+depth},-{depth} {w},0",
         fill=color,fill_opacity=.46,stroke=color,stroke_opacity=.65, **{"data-face":"top"})
    node(group,"polygon",points=f"{w},0 {w+depth},-{depth} {w+depth},{h-depth} {w},{h}",
         fill=color,fill_opacity=.22,stroke=color,stroke_opacity=.62, **{"data-face":"side"})
    rect(group,0,0,w,h,theme["inner"],theme["border"],3, **{"data-face":"front"})
    rect(group,0,1,3,h-2,color,radius=1)
    return group


def position(index):
    if index<7:
        x=35+169*index
        return x,117,x+71.5-30
    if index<14:
        x=35+169*(13-index)
        return x,271,(1160-30)+77*pi+1160-(x+71.5)
    x=35+169*(index-14)
    return x,425,(1160-30)+77*pi+1061+77*pi+x+71.5-99


def percentage(t,cycle):
    return f"{100*t/cycle:.7f}%"


def opacity_windows(name,windows,cycle):
    points={0:0,cycle:0}
    for start,end in windows:
        points[start]=0
        points[start+.13]=1
        points[max(start+.14,end-.14)]=1
        points[end]=0
    body="".join(f"{percentage(t,cycle)}{{opacity:{value}}}" for t,value in sorted(points.items()))
    return f"@keyframes {name}{{{body}}}"


def motion(root, css, name, path, start, end, cycle, color):
    reset=max(0,start-.015)
    after=min(cycle,end+.015)
    p=lambda value:percentage(value,cycle)
    css.append(f'@keyframes {name}{{0%,{p(reset)}{{offset-distance:0%;opacity:0}}'
               f'{p(start)}{{offset-distance:0%;opacity:1}}'
               f'{p(end)}{{offset-distance:100%;opacity:1}}'
               f'{p(after)},100%{{offset-distance:100%;opacity:0}}}}')
    css.append(f'.{name}{{offset-path:path("{path}");animation:{name} {cycle}s linear infinite}}')
    circle(root,0,0,4.5,color,class_=f"motion {name}",opacity=0)


def render(cfg,theme,logos,dimensions):
    root,defs=frame(dimensions,"Enterprise GitOps delivery reference",
                    "Sixteen three-dimensional stages across continuous integration, release and pull-based GitOps, and SLO verification, with illustrative promotion and rollback outcomes.",
                    theme)
    p,muted,cyan=(theme[k] for k in ("primary","muted","cyan"))
    cycle=cfg["scenarioSeconds"]*2
    travel=cfg["travelSeconds"]
    css=[CSS, "@media(prefers-reduced-motion:reduce){.motion,.timeline{display:none}}"]
    grid(root,22,64,1215,572,theme["border"])
    label(root,"pipeline / enterprise-gitops-delivery",25,33,24,p,800)
    label(root,"shift-left security · immutable digests · pull-based deploys · self-healing",
          1234,31,11,muted,650,text_anchor="end")
    label(root,"ILLUSTRATIVE REFERENCE ARCHITECTURE",26,57,10,cyan,730)
    phases=[(88,"01  CONTINUOUS INTEGRATION","every pull request is gated before it can merge"),
            (242,"02  RELEASE + GITOPS DELIVERY","Git is the source of truth; the cluster pulls, nothing pushes in"),
            (399,"03  VERIFY + SELF-HEAL","")]
    for y,title,caption in phases:
        label(root,title,76 if y==399 else 26,y,15,p,760)
        if caption:
            label(root,caption,1228 if y==88 else 1140,y,11,muted,620,text_anchor="end")
    line(root,TRACK,theme["border"],13,id="conveyor")
    line(root,TRACK,theme["surface"],8)
    line(root,TRACK,cyan,1,stroke_dasharray="4 9",opacity=.63)
    for i,(title,first,second,accent,key) in enumerate(cfg["stages"]):
        x,y,distance=position(i)
        color=theme[accent]
        t=distance/TRACK_LENGTH*travel
        d=f"M{x+71.5:g} {y+73}v21"
        line(root,d,color,1.6,opacity=.65)
        circle(root,x+71.5,y+94,3.1,color)
        group=block(root,x,y,143,73,color,theme)
        group.set("id",f"stage-{i+1:02}")
        group.set("data-stage",title)
        label(group,f"{i+1:02}",11,15,10,color,750)
        label(group,title,11,34,13,p,790,SANS)
        label(group,first,11,51,10.7,muted,570)
        label(group,second,11,66,10.5,muted)
        brand(group,key,109,6,21,color,logos)
        name=f"gate-{i+1}"
        css.append(opacity_windows(name,[(t-.26,t+.85),(t+cfg["scenarioSeconds"]-.26,t+cfg["scenarioSeconds"]+.85)],cycle))
        css.append(f".{name}{{animation:{name} {cycle}s linear infinite}}")
        rect(group,1,1,141,71,"none",color,3,stroke_width=2.2,class_=f"timeline {name}",opacity=0)
    motion(root,css,"flow-ci-release",TRACK,.001,travel,cycle,cyan)
    motion(root,css,"flow-recovery-scenario",TRACK,cfg["scenarioSeconds"],cfg["scenarioSeconds"]+travel,cycle,cyan)
    for outcome,d,color,y,icon,detail in (
        ("Promote",SUCCESS,theme["green"],438,"✓","100% traffic · release done"),
        ("Auto-rollback",FAILURE,theme["red"],534,"«","abort · page PagerDuty · RCA"),
    ):
        line(root,d,color,2.3,stroke_dasharray="5 4" if icon=="«" else "none",opacity=.7)
        box=block(root,551,y,171,65,color,theme)
        box.set("id","promote" if icon=="✓" else "rollback")
        label(box,icon+" "+outcome,12,30,17,color,800,SANS)
        label(box,detail,12,49,9.8,p,550)
        name="promotion-on" if icon=="✓" else "recovery-on"
        moment=travel if icon=="✓" else cfg["scenarioSeconds"]+travel
        css.append(opacity_windows(name,[(moment+.28,moment+4.6)],cycle))
        css.append(f".{name}{{animation:{name} {cycle}s linear infinite}}")
        rect(box,1,1,169,63,"none",color,3,stroke_width=2.4,class_=f"timeline {name}",opacity=0)
        motion(root,css,name+"-pulse",d,moment,moment+2.1,cycle,color)
    line(root,RECOVERY,theme["red"],2,id="recovery-path",stroke_dasharray="5 6",opacity=.72)
    motion(root,css,"return-to-config",RECOVERY,cfg["scenarioSeconds"]+travel+2.1,cycle-.18,cycle,theme["red"])
    node(root,"polygon",points="443,498 470,519 443,540 416,519",fill=theme["inner"],stroke=cyan,stroke_width=1.5)
    label(root,"SLO met?",443,522,9,p,780,text_anchor="middle")
    label(root,"git revert → last good digest",518,618,11,theme["red"],650,text_anchor="end")

    # The final canary state is shown on the successful illustrative run only.
    t=position(12)[2]/TRACK_LENGTH*travel
    for i,(text,start,end) in enumerate((
        ("10% · analysis",t-.2,t+.45),("50% · analysis",t+.45,t+1.08),
        ("100% · checks pass",t+1.08,t+2.12),
        ("10% · analysis",t+29.8,t+30.45),("50% · hold",t+30.45,t+32.12),
    )):
        name=f"canary-{i}"
        css.append(opacity_windows(name,[(start,end)],cycle))
        css.append(f".{name}{{animation:{name} {cycle}s linear infinite}}")
        group=node(root,"g",class_=f"timeline {name}",opacity=0)
        rect(group,199,375,176,17,theme["surface"],theme["purple"],3)
        label(group,text,287,387,10,theme["purple"],720,text_anchor="middle")

    panel(root,767,408,466,192,theme)
    label(root,"SAME PIPELINE, ANY CLUSTER",785,434,14,p,760)
    for i,(service,name,key,accent) in enumerate(cfg["cloud"]):
        tile=block(root,782+i*88,458,71,67,theme[accent],theme)
        tile.set("data-integration",service)
        brand(tile,key,25,7,22,theme[accent],logos)
        label(tile,name,35.5,44,11,p,780,text_anchor="middle")
        label(tile,service,35.5,58,7.6,muted,630,text_anchor="middle")
    label(root,"Terraform modules · Helm · one Argo CD",785,552,11,muted,650)
    label(root,"ApplicationSet per environment",785,570,11,muted,650)
    line(root,"M25 644H1234",theme["border"])
    for i,(name,tone) in enumerate(cfg["legend"]):
        x=27+i*160
        circle(root,x+5,661,4,theme[tone])
        label(root,name,x+15,665,10,muted,650)
    label(root,"no kubectl from CI · no long-lived cloud keys (OIDC)",1230,685,11,p,620,text_anchor="end")
    node(defs,"style","\n".join(css))
    return serialize(root)
