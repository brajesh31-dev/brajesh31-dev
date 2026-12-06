"""Four distinct animated original technical illustrations."""

import math

from generators.core.svg.builder import node, serialize
from generators.sections.about.about_art import CSS, SANS, circle, frame, grid, label, line, orbit, panel, rect


def explore(root, color):
    for r in (30,53,78):
        circle(root,115,120,r,"none",color,opacity=.62,stroke_dasharray="3 5" if r==53 else "none")
    line(root,"M28 120H202M115 33v174M98 135l25-32-4 20Z",color,1.8)
    rotate=orbit(root,115,120,77,color,9)
    node(rotate,"path",d="M115 120L115 43A77 77 0 0 1 178 75Z",fill=color,opacity=.19)
    for i,(x,y) in enumerate(((85,75),(131,157),(165,123),(58,133))):
        circle(root,x,y,4,color,class_="glow",style=f"--delay:{i*.37}s")


def engineer(root, color):
    for i,(ox,oy,w) in enumerate(((51,55,128),(64,68,102),(80,84,70))):
        rect(root,ox,oy,w,w,"none",color,7,stroke_width=1.5,opacity=.65+i*.16)
    for i in range(6):
        x=73+i*17
        y=74+i*17
        traces=(f"M{x} 55V{38-i%2*8}",f"M{x} 183v{16+i%2*8}",
                f"M51 {y}H{27-i%2*8}",f"M179 {y}h{23+i%2*8}")
        for shape in traces:
            line(root,shape,color,1.2)
            line(root,shape,color,2.2,class_="signal",style=f"--speed:{1.3+i*.16}s")
    label(root,"< / >",115,128,19,color,750,text_anchor="middle",class_="glow")


def create(root, color):
    circle(root,115,111,79,color,opacity=.065,class_="glow")
    line(root,"M95 169v-17c0-18-32-22-32-57a52 52 0 0 1 104 0c0 35-32 39-32 57v17Zm3 8h34m-31 8h28m-24 8h20",color,3)
    line(root,"M105 155l-9-45 14 9 5-14 6 14 14-9-10 45",color,2.4,class_="glow")
    for i in range(9):
        angle=(195+i*19)*math.pi/180
        x,y=115+65*math.cos(angle),95+65*math.sin(angle)
        x2,y2=115+82*math.cos(angle),95+82*math.sin(angle)
        line(root,f"M{x:g} {y:g}L{x2:g} {y2:g}",color,1.9,class_="glow",style=f"--delay:{i*.13}s")
    for x,y in ((49,143),(178,144),(185,72),(43,71),(150,198)):
        circle(root,x,y,2.6,color,class_="glow")


def evolve(root, color):
    circle(root,115,120,26,color,opacity=.23,class_="glow")
    circle(root,115,120,13,color,class_="glow")
    for i,(r,angle) in enumerate(((52,-25),(67,30),(80,70))):
        group=orbit(root,115,120,r,color,10+i*5)
        node(group,"ellipse",cx=115,cy=120,rx=r,ry=r*.56,fill="none",stroke=color,
             transform=f"rotate({angle} 115 120)",opacity=.65)
    line(root,"M40 180l29-24 21 9 38-56 40-37 28 4",color,1.5,class_="signal")


def render(cfg, theme, dimensions):
    root,defs=frame(dimensions,"Engineering Mindset",
                    "Explore, engineer, create and evolve. Think beyond boundaries. Build with purpose.",theme)
    node(defs,"style",CSS)
    p, muted,cyan=(theme[k] for k in ("primary","muted","cyan"))
    for r in (6,10,14):
        circle(root,44,35,r,"none",cyan,stroke_dasharray="18 5")
    label(root,"developer / engineering-mindset",68,44,24,p,780)
    for i,(category,heading,accent,philosophy,description,process) in enumerate(cfg["modules"]):
        x=24+i%2*585
        y=69+i//2*306
        group=node(root,"g",id=f"module-{i+1:02}",transform=f"translate({x} {y})")
        panel(group,0,0,566,288,theme)
        grid(group,16,49,213,194,theme[accent])
        color=theme[accent]
        label(group,f"MODULE / {i+1:02}    {category}",19,30,12,color,700)
        graphic=node(group,"g",transform="translate(9 38)")
        (explore,engineer,create,evolve)[i](graphic,color)
        label(group,heading,240,95,35,color,800,SANS)
        label(group,philosophy,241,129,18,p,750,SANS)
        from textwrap import wrap
        for n,row in enumerate(wrap(description, width=38)):
            label(group,row,241,158+n*20,15,muted,font=SANS)
        line(group,"M240 210H542",theme["border"])
        label(group,process,241,238,11,color,730)
        line(group,"M18 286H548",color,2)
    line(root,"M28 680H1172",theme["border"],1.5)
    line(root,"M28 680H1172",cyan,1.5,class_="signal",style="--speed:3s")
    for i,tone in enumerate(("cyan","blue","amber","purple")):
        circle(root,190+i*270,680,4,theme[tone],class_="glow",style=f"--delay:{i*.35}s")
    label(root,"Think beyond boundaries. Build with purpose.",600,722,23,p,780,SANS,text_anchor="middle")
    label(root,"Explore continuously. Create fearlessly. Evolve endlessly.",600,753,15,cyan,620,SANS,text_anchor="middle")
    return serialize(root)
