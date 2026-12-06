"""Independent title, engineering core, categories, and Atlas rail assets."""

from generators.core.svg.builder import node, serialize
from generators.sections.about.about_art import circle, frame, grid, label, line, rect, SANS
from generators.sections.header.header_art import svg
from generators.sections.flagship.artwork import MOTION, materials, floor, prism, pulse
from generators.sections.engineering.diagrams import divider


def title(identity,t):
    root,defs=frame((600,300),"Flagship Projects",
                    f'{identity["name"]} flagship projects, selected work.',t)
    node(defs,"style",MOTION)
    grid(root,15,15,570,267,t["border"])
    pulse(root,"M26 37H574",t["cyan"])
    label(root,identity["name"].upper()+" / SELECTED WORK",30,81,17,t["cyan"],700,letter_spacing=2.4)
    label(root,"FLAGSHIP",25,158,73,t["primary"],860,SANS)
    label(root,"PROJECTS.",25,230,73,t["cyan"],860,SANS)
    line(root,"M33 255H161",t["blue"],2)
    return serialize(root)


def core(count,t):
    root,defs=frame((560,300),"Engineering project core",f"{count} curated flagship projects represented by a layered processor.",t)
    materials(defs,t,t["cyan"])
    node(defs,"style",MOTION)
    grid(root,14,14,532,270,t["border"])
    scene=node(root,"g",transform="translate(279 201) scale(1.66)")
    floor(scene,t,t["blue"])
    prism(scene,-46,-32,12,92,67,8,t["blue"])
    prism(scene,-35,-27,20,72,55,11,t["cyan"],"glass")
    prism(scene,-27,-22,31,56,45,12,t["purple"])
    prism(scene,-20,-17,43,40,37,6,t["cyan"],"glass")
    for i,x in enumerate((-62,-47,42,57)):
        prism(scene,x,-18,15,13,16,10,t[("cyan","purple","green","blue")[i]])
    pulse(root,"M40 173H108l42-21h65m130 0h69l39 21h57M143 110h45l37 29m119 0 36-29h49",t["cyan"],1.5)
    for i,(x,y,name,tone) in enumerate(((75,152,"AI / ML","purple"),(468,152,"FULL-STACK","blue"),
                                       (126,91,"XR / AR","cyan"),(426,91,"RESEARCH","green"))):
        tile=node(root,"g",class_="float",style=f"--delay:{i*.5}s")
        rect(tile,x-44,y-14,88,21,t["surface"],t[tone],4)
        label(tile,name,x,y,9.9,t[tone],760,text_anchor="middle")
    rect(root,245,111,70,57,t["inner"],t["cyan"],7,stroke_width=1.5)
    label(root,count,280,145,30,t["primary"],850,SANS,text_anchor="middle")
    label(root,"PROJECTS",280,158,7.8,t["cyan"],790,text_anchor="middle")
    return serialize(root)


def categories(t):
    root,defs=frame((1200,92),"Engineering categories","AI / ML intelligence; Full-Stack applications; XR / AR experiences; Research engineering.",t)
    node(defs,"style",MOTION)
    for i,(name,caption,tone) in enumerate((("AI / ML","INTELLIGENCE","purple"),("Full-Stack","APPLICATIONS","blue"),
                                            ("XR / AR","EXPERIENCES","cyan"),("Research","ENGINEERING","green"))):
        x=40+300*i
        circle(root,x,39,4,t[tone],class_="glow")
        label(root,name,x+16,46,20,t["primary"],760,SANS)
        label(root,caption,x+16,68,11,t[tone],680,letter_spacing=1.4)
        if i: line(root,f"M{i*300} 15v62",t["border"])
    return serialize(root)


def atlas_bar(count,t):
    root,defs=frame((1200,55),"Engineering Project Atlas",f"Curated Project Atlas, entries 01 through {count:02}.",t)
    node(defs,"style",MOTION)
    pulse(root,"M19 40H1181",t["cyan"])
    label(root,f"PROJECT ATLAS / 01–{count:02}",20,28,15,t["cyan"],750)
    label(root,"CURATED COLLECTION",1180,28,11,t["muted"],650,text_anchor="end")
    return serialize(root)


def marker(project,t):
    root=svg(44,44,f'Project {project["order"]:02}',f'Atlas project number {project["order"]:02}.')
    tone=t[project["accent"]]
    line(root,"M22 0v44",t["border"])
    circle(root,22,22,18,t["inner"],tone,stroke_width=1.7)
    label(root,f'{project["order"]:02}',22,27,14,tone,790,text_anchor="middle")
    return serialize(root)


def separator(index,t):
    return divider(index,"Exhibition to Atlas" if index==1 else "Closing signal","cyan","purple",t)
