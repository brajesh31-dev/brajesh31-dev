"""Original graphical engineering frameworks, evidence artwork, and dividers."""

from generators.core.svg.builder import node, serialize
from generators.sections.about.about_art import CSS, SANS, circle, frame, grid, label, line, orbit, panel, rect

STYLE = CSS + """
@keyframes sequence{0%,20%{opacity:1}38%,100%{opacity:.32}}
.sequence{animation:sequence var(--period,8s) ease-in-out infinite;animation-delay:var(--delay,0s)}
@media(prefers-reduced-motion:reduce){.sequence{animation:none}}
"""


def board(dimensions,title,description,tag,theme):
    root,defs=frame(dimensions,title,description,theme)
    w,h=dimensions
    grid(root,21,66,w-42,h-99,theme["border"])
    label(root,title,25,36,24,theme["primary"],800)
    label(root,tag,w-27,34,12,theme["cyan"],680,text_anchor="end")
    line(root,f"M25 56H{w-25}",theme["border"])
    node(defs,"style",STYLE)
    return root


def flow(parent,shape,color,delay=0):
    line(parent,shape,color,1,opacity=.27)
    line(parent,shape,color,2,opacity=.81,class_="signal",style=f"--speed:2.6s;--delay:{delay}s")


def card(root,x,y,w,h,identifier,title,detail,color,theme,delay=0,group_id=None):
    group=node(root,"g",transform=f"translate({x} {y})",id=group_id or f"item-{identifier}")
    panel(group,0,0,w,h,theme)
    line(group,f"M2 8V{h-8}",color,2.6,class_="sequence",style=f"--delay:{delay}s")
    label(group,f"{identifier:02}",13,19,10,color,730)
    label(group,title,39,21,14,theme["primary"],740,SANS)
    label(group,detail,13,43,11,theme["muted"])
    return group


def design(cfg,t,dimensions):
    root=board(dimensions,"architecture / system-design-blueprint",
               "Conceptual design blueprint: four inputs, five layers with fifteen components, four design outcomes and the iterative design workflow.",
               "REQUIREMENTS → ARCHITECTURE → SOLUTION",t)
    cyan,blue=t["cyan"],t["blue"]
    for x,name in ((29,"DESIGN INPUTS"),(322,"SYSTEM ARCHITECTURE"),(932,"DESIGN OUTPUTS")):
        label(root,name,x,88,14,cyan,730)
    for i,((a,b),(c,d)) in enumerate(zip(cfg["inputs"],cfg["outputs"],strict=True)):
        y=102+i*77
        card(root,28,y,231,58,i+1,a,b,blue,t,i*.5,f"design-input-{i+1}")
        card(root,940,y,231,58,i+1,c,d,cyan,t,1.3+i*.5,f"design-output-{i+1}")
        flow(root,f"M259 {y+30}H283l18 -11h21",blue,i*.5)
        flow(root,f"M878 {y+19}h21l18 11h23",cyan,i*.5)
        circle(root,300,y+19,2.4,blue,class_="glow")
        circle(root,900,y+19,2.4,cyan,class_="glow")
    for i,(kind,color,*parts) in enumerate(cfg["layers"]):
        y=101+i*66
        paint=t[color]
        group=node(root,"g",id=f"architecture-layer-{i+1}")
        panel(group,322,y,556,55,t)
        label(group,kind.upper(),337,y+31,12,paint,750)
        for j,part in enumerate(parts):
            x=449+138*j
            rect(group,x,y+13,127,29,t["surface"],paint,5,stroke_opacity=.58)
            label(group,part,x+63,y+32,12,t["primary"],700,SANS,text_anchor="middle")
        if i<4:
            flow(root,f"M600 {y+55}v11",paint)
        line(group,f"M328 {y+8}v39",paint,2,class_="sequence",style=f"--delay:{i*.55}s")
    line(root,"M95 470H1105",t["border"],2)
    flow(root,"M95 470H1105",cyan)
    for i,name in enumerate(cfg["workflow"]):
        x=111+i*244
        circle(root,x,470,6,t["surface"],cyan,stroke_width=1.6,class_="sequence",style=f"--delay:{i*.8}s")
        label(root,name,x,495,12,t["primary"],700,text_anchor="middle")
    return serialize(root)


def radial(cfg,t,dimensions,decision=False):
    title="engineering / decision-framework" if decision else "security / defense-in-depth"
    tag="EVIDENCE-DRIVEN TRADE-OFFS" if decision else "PREVENT · DETECT · RESPOND · RECOVER"
    desc=("Eight engineering trade-off factors connected to one conceptual decision engine." if decision else
          "Eight security practices connected to a central shield and four defensive rings.")
    root=board(dimensions,title,desc,tag,t)
    cy=265 if decision else 245
    for i,(name,detail,tone) in enumerate(cfg):
        y=89+(i%4)*76
        onleft=i<4
        x=27 if onleft else 870
        color=t[tone]
        join=550-cy*.01 if onleft else 650+cy*.01
        start=330 if onleft else 870
        edge=382 if onleft else 819
        flow(root,f"M{start} {y+27}H{edge}L{join:g} {cy+(i%4-1.5)*41:g}",color,i*.45)
        card(root,x,y,303,57,i+1,name,detail,color,t,i*.55,f"factor-{i+1}")
        circle(root,edge,y+27,3,color,class_="glow",style=f"--delay:{i*.4}s")
    primary=t["cyan" if decision else "green"]
    circle(root,600,cy,146,"url(#radial)",opacity=.22)
    for i,r in enumerate((75,108,142) if decision else (58,88,113,142)):
        group=orbit(root,600,cy,r,t[("cyan","blue","green","amber")[i]],14+i*7)
        group.set("id",f"defensive-ring-{i+1}" if not decision else f"decision-ring-{i+1}")
    if decision:
        node(root,"polygon",points=f"600,{cy-79} 677,{cy-40} 677,{cy+38} 600,{cy+79} 523,{cy+38} 523,{cy-40}",
             fill=t["inner"],stroke=primary,stroke_width=2.5)
        label(root,"ENGINEERING",600,cy-8,16,t["primary"],800,SANS,text_anchor="middle")
        label(root,"DECISIONS",600,cy+16,20,primary,830,SANS,text_anchor="middle")
        label(root,"PURPOSE-DRIVEN DESIGN",600,cy+40,8.7,t["muted"],700,text_anchor="middle")
        label(root,"Understand the requirements. Evaluate the trade-offs. Choose with purpose.",
              600,489,19,t["primary"],740,SANS,text_anchor="middle")
        label(root,"CONTEXT OVER CONVENTION",600,523,13,primary,760,text_anchor="middle")
    else:
        node(root,"path",d=f"M600 {cy-78}l67 23v50c0 43-38 69-67 84-29-15-67-41-67-84v-50Z",
             fill=t["inner"],stroke=primary,stroke_width=2.8)
        line(root,f"M580 {cy-7}v-14a20 20 0 0 1 40 0v14",primary,3,class_="glow")
        rect(root,576,cy-9,48,40,t["surface"],primary,5,stroke_width=2.3)
        circle(root,600,cy+9,4,primary)
        line(root,f"M600 {cy+12}v9",primary,2)
        label(root,"SECURE CORE",600,cy+54,11,primary,790,text_anchor="middle")
        label(root,"SECURITY IS A DESIGN REQUIREMENT, NOT AN AFTERTHOUGHT",
              600,446,15,primary,740,text_anchor="middle")
    return serialize(root)


def innovate(cfg,t,dimensions):
    root=board(dimensions,"research / innovation-lab",
               "Eight-stage research cycle with a notebook, experimental network and animated orbital innovation core.",
               "IDEAS → EXPERIMENTS → PRACTICAL SOLUTIONS",t)
    cyan,purple=t["cyan"],t["purple"]
    connection="M45 144H1148Q1173 144 1173 169V286Q1173 311 1148 311H45"
    flow(root,connection,cyan)
    for i,(title,detail) in enumerate(cfg):
        x=25+(i if i<4 else 7-i)*293
        y=79 if i<4 else 319
        card(root,x,y,270,55,i+1,title,detail,(cyan if i<4 else purple),t,i*.72,f"research-stage-{i+1}")
        line(root,f"M{x+135} {134 if i<4 else 311}v{10 if i<4 else 8}",cyan,1.6)
    panel(root,116,170,340,112,t)
    label(root,"RESEARCH NOTES",133,191,12,cyan,740)
    for i,extent in enumerate((220,255,180,240)):
        y=208+i*16
        circle(root,140,y,2,cyan,class_="glow",style=f"--delay:{i*.35}s")
        line(root,f"M151 {y}h{extent}",t["muted"],2,opacity=.55)
        line(root,f"M151 {y}h{extent//3}",cyan,2,class_="sequence",style=f"--delay:{i*.5}s")
    panel(root,743,170,340,112,t)
    label(root,"EXPERIMENTAL MODELS",760,191,12,purple,730)
    for i,(a,b) in enumerate(((3,4),(4,3),(3,2))):
        x=780+i*81
        for n in range(a):
            y=207+n*16
            circle(root,x,y,3,cyan if i%2 else purple,class_="glow")
            for j in range(b):
                flow(root,f"M{x} {y}L{x+81} {207+j*16}",purple if i%2 else cyan)
    for j in range(2):
        circle(root,1023,207+j*16,3,purple)
    circle(root,600,225,66,"url(#radial)",opacity=.25)
    for i,r in enumerate((28,44,63)):
        orbit(root,600,225,r,(purple,cyan,t["blue"])[i],7+i*5)
    circle(root,600,225,15,purple,class_="glow")
    flow(root,"M456 225H533M666 225H743",purple)
    label(root,"QUESTION THE EXISTING · EXPERIMENT WITH THE NEW",
          600,405,14,t["primary"],740,text_anchor="middle")
    return serialize(root)


GLYPHS = (
    "M24 23h100v93H24ZM24 44h100M39 34h5m7 0h5m7 0h5M47 67h20v15H47Zm35 0h20v15H82ZM64 97h20v11H64M67 74h15m-25 8v13h17m17-13v13H75",
    "M74 19l38 15v35c0 25-20 43-38 55-18-12-38-30-38-55V34Zm-17 56 13 12 24-30",
    "M46 25v85m0-15c43 0 56-22 56-48M46 60c22 0 41-12 41-32M39 26a7 7 0 1 0 14 0 7 7 0 1 0-14 0Zm0 84a7 7 0 1 0 14 0 7 7 0 1 0-14 0Zm56-63a7 7 0 1 0 14 0 7 7 0 1 0-14 0Zm-15-19a7 7 0 1 0 14 0 7 7 0 1 0-14 0Z",
    "M73 18c27 14 27 61 12 78H61C46 79 46 32 73 18ZM55 75 35 99l25-4m31-20 21 24-26-4M73 104v22M63 106l-7 12m27-12 7 12m-26-66a9 9 0 1 0 18 0 9 9 0 1 0-18 0Z",
    "M29 30h58l28 31-51 52-35-34Zm15 14a5 5 0 1 0 10 0 5 5 0 1 0-10 0Zm9 38 32-33m-21 44 32-33",
    "M74 21l48 25v55l-48 25-48-25V46Zm-48 25 48 26 48-26M74 72v54M51 32l48 26v24l-11 6V64L40 38",
    "M74 43c-17-12-33-13-55-4v69c22-8 38-8 55 3 17-11 33-11 55-3V39c-22-9-38-8-55 4Zm0 0v68M31 56c12-4 24-2 33 4m-33 11c12-4 24-2 33 4m-33 12c12-4 24-2 33 4m20-31c9-6 21-8 33-4m-33 19c9-6 21-8 33-4m-33 20c9-6 21-8 33-4",
    "M60 22h28m-24 2v33L38 106q-5 12 9 12h54q14 0 9-12L84 57V24M51 87h45M61 74l3-8m15 31l6-8m-22 16h4",
)


def evidence_card(index,item,t,destination,verdict):
    key,category,title,description,tone=item
    color=t[tone]
    root,defs=frame((285,235),f"{category} — {title}",f"{description}. {verdict}",t)
    node(defs,"style",STYLE)
    label(root,f"EVIDENCE / {index+1:02}",17,26,10,color,730)
    if destination:
        line(root,"M245 30l18-16m-12 0h12v11",color,1.6)
    circle(root,142.5,101,62,"url(#radial)",opacity=.13)
    orbit(root,142.5,101,61,color,14+index)
    circle(root,142.5,101,54,"none",color,opacity=.25)
    artwork=node(root,"g",transform="translate(92 50) scale(.68)")
    line(artwork,GLYPHS[index],color,2.45)
    line(artwork,GLYPHS[index],color,3.2,class_="signal",opacity=.7)
    for n,(x,y) in enumerate(((62,100),(223,100),(142,47))):
        circle(root,x,y,3,color,class_="glow",style=f"--delay:{n*.37}s")
    label(root,category.upper(),142.5,175,11,color,790,text_anchor="middle")
    label(root,title,142.5,197,17,t["primary"],780,SANS,text_anchor="middle")
    label(root,description,142.5,217,10.5,t["muted"],570,text_anchor="middle")
    line(root,"M17 231H268",color,2)
    return serialize(root)


DIVIDERS=(
    "M1 15H313l9-7h78l14 7 7-7 7 7-7 7-7-7h88l9-7h48l9 7h270",
    "M1 15h305l8-5h95l8 5h421",
    "M1 15H337l11-4 9 9 12-15 12 18 17-8h441",
    "M1 15h375l10-7 9 7h443",
    "M1 15H365l17 4 21-8 17 4h419",
    "M1 15H345l9-8h55l8 8h62l10-8h350",
    "M1 15H369l10-2 9 6 10-11 13 15 12-13 18 5h398",
)


def divider(index,name,left,right,t):
    root,defs=frame((840,52 if index==6 else 30),name,"Decorative engineering signal.",t)
    root.remove(root.find("rect"))
    from generators.components.gradients.stops import gradient
    stops=gradient(defs,"linearGradient","divider-color",(0,.30,.68,1),
                   (t[left],t[left],t[right],t[right]),x1="0%",x2="100%")
    stops[0].set("stop-opacity","0")
    stops[-1].set("stop-opacity","0")
    node(defs,"style",STYLE)
    shape=DIVIDERS[index]
    line(root,shape,"url(#divider-color)",1.4)
    line(root,shape,t[left],1.3,class_="signal",opacity=.44,style=f"--speed:{2.1+index*.25:g}s")
    for i,x in enumerate((362,420,478)):
        circle(root,x,15,2.3,t[right],class_="glow",style=f"--delay:{i*.4}s")
    if index==6:
        label(root,"Explore the engineering behind the code.",420,43,13,t["primary"],
              680,SANS,text_anchor="middle")
    return serialize(root)
