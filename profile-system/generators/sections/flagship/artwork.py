"""Procedural isometric exhibition objects and project-specific technical views."""

from math import cos, pi, sin
from textwrap import wrap

from generators.components.gradients.stops import gradient
from generators.core.svg.builder import local_ref, node, serialize
from generators.sections.about.about_art import CSS, SANS, circle, frame, grid, label, line, rect
from generators.sections.header.header_art import svg

MOTION = CSS + """
@keyframes drift {0%,100%{transform:translateY(0)}50%{transform:translateY(-4px)}}
@keyframes scan-beam{0%,100%{transform:translateY(-16px);opacity:.25}50%{transform:translateY(27px);opacity:1}}
@keyframes lens{0%,100%{opacity:.3}50%{opacity:1}}
.float{animation:drift 6.4s ease-in-out infinite}
.scanner{animation:scan-beam 5s ease-in-out infinite}
.lens{animation:lens 5s ease-in-out infinite;animation-delay:var(--delay,0s)}
@media(prefers-reduced-motion:reduce){.float,.scanner,.lens{animation:none}}
"""


def polygon(parent, points, fill, stroke, **attrs):
    return node(parent,"polygon",points=" ".join(f"{x:.2f},{y:.2f}" for x,y in points),
                fill=fill,stroke=stroke,stroke_linejoin="round",**attrs)


def iso(x,y,z=0):
    return (0.86*(x-y),.43*(x+y)-z)


def prism(parent,x,y,z,w,d,h,tone,top="alloy",opacity=1):
    bottom=[iso(x,y,z),iso(x+w,y,z),iso(x+w,y+d,z),iso(x,y+d,z)]
    up=[iso(x,y,z+h),iso(x+w,y,z+h),iso(x+w,y+d,z+h),iso(x,y+d,z+h)]
    g=node(parent,"g",opacity=opacity)
    polygon(g,[up[1],up[2],bottom[2],bottom[1]],local_ref("edge"),tone,stroke_width=.7)
    polygon(g,[up[2],up[3],bottom[3],bottom[2]],local_ref("side"),tone,stroke_width=.7)
    polygon(g,up,local_ref(top),tone,stroke_width=.85)
    path="M"+"L".join(f"{x:.2f} {y:.2f}" for x,y in up[:-1])
    line(g,path,tone,1,opacity=.75)
    return g


def point_path(coords):
    return "M"+"L".join(f"{x:.2f} {y:.2f}" for x,y in coords)


def pulse(parent,shape,tone,width=1):
    line(parent,shape,tone,width,opacity=.36)
    line(parent,shape,tone,width+.4,class_="signal",opacity=.8)


def materials(defs,t,tone):
    if not any(child.get("id")=="edge" for child in defs):
        gradient(defs,"linearGradient","edge",(0,1),(t["inner"],tone),x1="0%",y1="0%",x2="100%",y2="100%")
    gradient(defs,"linearGradient","alloy",(0,.42,1),(t["border"],t["inner"],t["surface"]),
             x1="0%",y1="0%",x2="100%",y2="100%")
    gradient(defs,"linearGradient","side",(0,.85,1),(tone,t["inner"],t["border"]),
             x1="0%",y1="0%",x2="0%",y2="100%")[0].set("stop-opacity",".52")
    gradient(defs,"linearGradient","glass",(0,.33,1),(tone,t["surface"],tone),
             x1="0%",y1="0%",x2="100%",y2="100%")[0].set("stop-opacity",".62")
    gradient(defs,"radialGradient","halo",(0,1),(tone,tone))[-1].set("stop-opacity","0")
    gradient(defs,"linearGradient","deck",(0,1),(t["border"],t["inner"]),x1="0%",y1="0%",x2="0%",y2="100%")


def floor(parent,t,tone):
    node(parent,"ellipse",cx=2,cy=27,rx=94,ry=22,fill=t["shadow"] if "shadow" in t else t["inner"],opacity=.55)
    node(parent,"ellipse",cx=0,cy=14,rx=106,ry=37,fill=local_ref("halo"),opacity=.36)
    prism(parent,-63,-49,-4,126,98,9,tone)
    prism(parent,-55,-41,5,110,82,7,tone,"glass",.86)
    for step in range(-40,41,10):
        line(parent,point_path([iso(-52,step,12.4),iso(52,step,12.4)]),tone,.45,opacity=.35)
        line(parent,point_path([iso(step,-40,12.4),iso(step,40,12.4)]),tone,.45,opacity=.35)
    pulse(parent,point_path([iso(-47,-31,13),iso(37,-31,13),iso(37,30,13)]),tone,1.15)
    for x,y in ((-48,-35),(46,-35),(46,35),(-48,35)):
        cx,cy=iso(x,y,13)
        circle(parent,cx,cy,1.8,tone)


def panel(parent,x,y,w,h,t,tone,title="",variant="lines"):
    g=node(parent,"g",transform=f"translate({x} {y})")
    polygon(g,[(4,0),(w+4,-4),(w+4,h-4),(w,h),(0,h),(0,3)],local_ref("side"),tone,stroke_width=1)
    rect(g,0,0,w,h,t["inner"],tone,3)
    rect(g,2,2,w-4,10,local_ref("glass"),radius=2,opacity=.64)
    label(g,title,6,10,6.4,t["primary"],760)
    if variant=="lines":
        for i in range(4):
            line(g,f"M7 {21+i*7}h{max(8,w*(.53-(i%3)*.085)):.1f}",tone,.85,opacity=.73)
        for j in range(3):
            rect(g,w-19+j*4,h-6-(j+2)*2,2.5,(j+2)*2,tone,radius=0)
    elif variant=="user":
        circle(g,15,25,7,tone,opacity=.65)
        line(g,"M6 39q9-17 18 0Z",tone,1.2)
        for i in range(3):
            line(g,f"M29 {20+i*7}h{w-36-i*3}",tone,.9)
    return g


def network(g,x,y,tone,columns=(3,4,2)):
    coords=[[(x+i*16,y+(j-(count-1)/2)*12) for j in range(count)] for i,count in enumerate(columns)]
    for a,b in zip(coords,coords[1:]):
        for i,n in enumerate(a):
            for j,m in enumerate(b):
                if (i+j)%2==0 or i==j:
                    pulse(g,point_path([n,m]),tone,.5)
    for points in coords:
        for cx,cy in points:
            circle(g,cx,cy,2.8,tone,class_="glow",style=f"--delay:{cx*.017+cy*.025:.2f}s")


def bharat(g,t,tone):
    moving=node(g,"g",class_="float")
    prism(moving,-33,-29,24,60,55,58,tone,"glass",.79)
    for i in range(3):
        prism(moving,-24+i*4,-20+i*3,37+i*10,35-i*7,33-i*5,4,tone,"alloy",.88)
    circle(moving,0,-51,7,tone,class_="glow")
    sweep=node(g,"g",class_="rotate",style="--speed:29s")
    for angle in (-25,28):
        node(sweep,"ellipse",cx=0,cy=-50,rx=65,ry=23,fill="none",stroke=tone,
             transform=f"rotate({angle} 0 -50)",stroke_dasharray="3 5",opacity=.55)
    for x,key in ((-67,"AR"),(66,"VR")):
        rect(g,x-12,-85,24,13,t["inner"],tone,3)
        label(g,key,x,-76,7,tone,720,text_anchor="middle")
        pulse(g,f"M{x} -72L{x/2:g} -60",tone)


def plant(g,x,y,tone,index):
    height=23+(index%3)*6
    line(g,f"M{x} {y}q-2 -{height/2:g} 1 -{height}",tone,1.5)
    for side,b in ((-1,7),(1,14),(-1,21)):
        left=x+side*16
        node(g,"path",d=f"M{x} {y-b}Q{left} {y-b-2} {left} {y-b-13}Q{x} {y-b-12} {x} {y-b}Z",
             fill=local_ref("glass"),stroke=tone,stroke_width=.75)


def agro(g,t,tone):
    for i,(x,y) in enumerate(((-45,-12),(-24,-20),(0,-13),(24,-16),(45,-20),(-32,2),(0,0),(33,1))):
        plant(g,x,y,tone,i)
    core=panel(g,-27,-102,54,29,t,tone,"AI CORE","none")
    for i in range(4):
        rect(core,9+i*10,17,5,4,tone,radius=1,opacity=.64,class_="glow",style=f"--delay:{i*.4}s")
    pulse(g,"M-27 -85H-57v41M27 -85H56v41M0 -74v31",tone)


def glaucoma(g,t,tone):
    retina=panel(g,-72,-99,61,76,t,tone,"FUNDUS IMAGE","none")
    circle(retina,30,38,23,local_ref("glass"),tone)
    circle(retina,31,38,7,t["amber"],opacity=.88)
    for i in range(8):
        angle=i*pi/4
        x,y=31+21*cos(angle),38+21*sin(angle)
        line(retina,f"M31 38Q{x:.2f} 37 {x:.2f} {y:.2f}",t["orange"],.75)
    line(retina,"M10 41H50",tone,1.2,class_="scanner")
    for i in range(3):
        prism(g,1+i*13,-17,20+i*2,10,19,47-i*5,tone,"glass",.8)
    network(g,9,-53,tone,(2,4,3))
    label(g,"CNN / NSGA-II",22,-16,6.3,tone,750,text_anchor="middle")


def agents(g,t,tone):
    for i,(x,y) in enumerate(((-60,-101),(38,-101),(-60,-46),(38,-46))):
        pulse(g,f"M{x+13} {y+17}L0 -52",tone)
        robot=panel(g,x,y,27,23,t,tone,"","none")
        circle(robot,9,11,2.3,tone)
        circle(robot,18,11,2.3,tone)
        line(robot,"M13 1v-5h6",tone)
        circle(robot,19,-4,1.8,tone,class_="glow",style=f"--delay:{i*.5}s")
    circle(g,0,-57,22,t["inner"],tone,stroke_width=1.3)
    line(g,"M-17 -57h8l6-10 6 21 6-11h8",tone,1.5)
    circle(g,0,-57,26,"none",tone,stroke_dasharray="2 5",opacity=.64)


def campaign(g,t,tone):
    panel(g,-70,-86,51,57,t,tone,"SPONSOR","user")
    panel(g,20,-86,51,57,t,tone,"CREATOR","user")
    panel(g,-21,-59,42,32,t,tone,"CAMPAIGN","lines")
    pulse(g,"M-42 -26v14H42v-14M-19 -64H20",tone,1.2)
    for i in range(4):
        circle(g,-27+i*18,-12,2.8,tone,class_="glow",style=f"--delay:{i*.41}s")


def arexa(g,t,tone):
    screen=panel(g,-57,-100,114,69,t,tone,"AREXA","lines")
    orbit= node(screen,"g",class_="rotate",style="--speed:24s")
    for angle in (-30,35):
        node(orbit,"ellipse",cx=80,cy=35,rx=17,ry=8,transform=f"rotate({angle} 80 35)",
             fill="none",stroke=tone,opacity=.85)
    circle(screen,80,35,3.5,tone)
    polygon(g,[(-57,-30),(57,-30),(70,-11),(-64,-11)],local_ref("alloy"),tone)
    for i in range(4):
        line(g,f"M{-48-i} {-27+i*4}h{96+i*2}",tone,.65,opacity=.7)


def ambassador(g,t,tone):
    panel(g,-69,-97,63,64,t,tone,"STUDENT","user")
    panel(g,8,-86,62,61,t,tone,"ADMIN","lines")
    pulse(g,"M-41 -31v14H36v-8",tone,1.1)
    for i,x in enumerate((-33,-13,7,27)):
        circle(g,x,-16,2.3,tone,class_="glow",style=f"--delay:{i*.35}s")


def ar_core(g,t,tone):
    mount=node(g,"g",transform="translate(-18 -108)")
    moving=node(mount,"g",class_="float")
    device=panel(moving,-10,4,47,86,t,tone,"AR STUDIO","none")
    prism(device,17,-19,41,19,18,16,tone,"glass")
    line(device,"M14 77H33",tone,1.2)
    circle(g,-51,-41,16,t["inner"],tone)
    circle(g,-51,-41,10,local_ref("glass"),tone)
    circle(g,-51,-41,4,tone,class_="glow")
    for i in range(3):
        group=node(g,"g",class_="lens",style=f"--delay:{i*.6}s")
        rect(group,37+i*7,-79+i*5,21,32,t["inner"],tone,3)
        circle(group,47+i*7,-62+i*5,4,tone,opacity=.7)
    pulse(g,"M-37 -41h14M24 -53h17",tone)


def ids(g,t,tone):
    for i,(name,color) in enumerate((("DETECT",t["blue"]),("TRIAGE",t["purple"]),("RESPOND",tone))):
        p=panel(g,-73+i*50,-88,45,64,t,color,name,"none")
        if i==0:
            circle(p,22,35,14,"none",color)
            circle(p,22,35,7,"none",color,opacity=.6)
            line(p,"M22 35l8-9",color,2,class_="glow")
        elif i==1:
            pulse(p,"M22 22v13H9v12m13-12v12m0-12H35v12",color)
            for x in (9,22,35): rect(p,x-2,46,4,4,color,radius=0)
        else:
            polygon(p,[(22,20),(35,26),(32,42),(22,51),(12,42),(9,26)],local_ref("glass"),color)
            line(p,"M16 34l4 4 9-10",color,1.6)
    pulse(g,"M-53 -19H47",tone)
    label(g,"SIMULATED RESPONSE",0,-11,6.2,tone,740,text_anchor="middle")


def speech(g,t,tone):
    rect(g,-65,-91,25,45,t["inner"],tone,12)
    for y in range(-84,-48,5):
        line(g,f"M-60 {y}h15",tone,.72)
    line(g,"M-70 -68v13a17.5 17.5 0 0 0 35 0v-13m-17 31v14m-14 1h28",tone,1.4)
    for i,n in enumerate((6,19,11,28,14,21,9,16)):
        x=-29+4*i
        line(g,f"M{x} {-58-n/2:g}v{n}",tone,1.3,class_="glow",style=f"--delay:{i*.16}s")
    network(g,11,-59,tone,(3,4,2,1))
    label(g,"MFCC → EMOTION MODEL",14,-22,6.3,tone,740,text_anchor="middle")


ARTWORK={"bharat-xr-platform":bharat,"agrotech-ai":agro,"glaucoma-detection":glaucoma,
         "multi-agent-observability":agents,"influencer-sponsor-platform":campaign,"arexa-website":arexa,
         "bharatxr-ambassador-portal":ambassador,"ar-core-studio":ar_core,"self-healing-ids":ids,
         "speech-emotion-detection":speech}

TECHNICAL={
 "bharat-xr-platform":("Web platform","AR / VR","Spatial ecosystem"),
 "agrotech-ai":("Crop and disease APIs","AI assistant","Frontend and quiz"),
 "glaucoma-detection":("Fundus image","CNN · NSGA-II","Grad-CAM++"),
 "multi-agent-observability":("LangGraph agents","OpenTelemetry","OTLP traces"),
 "influencer-sponsor-platform":("Sponsor account","Campaign APIs","Influencer account"),
 "arexa-website":("Services and work","React routes","AR video carousel"),
 "bharatxr-ambassador-portal":("Student dashboard","PHP REST APIs","Admin review"),
 "ar-core-studio":("Snap Camera Kit","Grouped lenses","Browser AR viewer"),
 "self-healing-ids":("Detect · XGBoost","Triage · decision tree","Simulated playbook"),
 "speech-emotion-detection":("Speech input","40 MFCC features","Emotion model"),
}


def scene(root,project,t,transform):
    group=node(root,"g",transform=transform)
    tone=t[project["accent"]]
    floor(group,t,tone)
    ARTWORK[project["illustration"]](group,t,tone)


def tile(project,t,position):
    name=project["name"]
    tone=t[project["accent"]]
    root=svg(246,278,name,f'Exhibit {project["order"]:02}. {name}. {project["category"]}. Open its Project Atlas entry.')
    defs=node(root,"defs")
    materials(defs,t,tone)
    node(defs,"style",MOTION)
    rect(root,0,0,246,278,t["inner"],radius=0)
    grid(root,0,2,246,179,t["border"])
    # Neighboring tiles share both horizontal deck edges; the first/last taper
    # marks the physical ends of each exhibition row.
    left=11 if position in ("first","single") else 0
    right=235 if position in ("last","single") else 246
    polygon(root,[(0,171),(246,171),(right,218),(left,218)],local_ref("deck"),"none")
    line(root,"M0 171H246",t["border"])
    line(root,f"M{left} 218H{right}",t["blue"],1.6,opacity=.68)
    pulse(root,"M0 222H246",t["cyan"],.8)
    label(root,f'{project["order"]:02}',15,23,12,tone,780)
    line(root,"M36 19h27",tone,1)
    scene(root,project,t,"translate(123 154) scale(1.25)")
    circle(root,123,218,3.6,tone,class_="glow")
    lines=wrap(name,width=26,break_on_hyphens=False)
    for n,text in enumerate(lines):
        label(root,text,123,235+n*13,14,t["primary"],750,SANS,text_anchor="middle")
    label(root,project["category"].upper(),123,272,8.7,tone,650,text_anchor="middle")
    return serialize(root)


def technical(project,t):
    name=project["name"]
    tone=t[project["accent"]]
    root,defs=frame((620,352),name+" technical view",name+". Conceptual illustration of the documented project components.",t)
    materials(defs,t,tone)
    node(defs,"style",MOTION)
    grid(root,12,41,596,259,t["border"])
    label(root,f'TECHNICAL VIEW / {project["order"]:02}',19,28,13,tone,760)
    label(root,project["category"].upper(),601,28,10,t["muted"],650,text_anchor="end")
    scene(root,project,t,"translate(310 221) scale(1.77)")
    line(root,"M21 302H599",t["border"])
    terms=TECHNICAL[project["illustration"]]
    for i,term in enumerate(terms):
        x=107+i*202
        rect(root,x-92,315,184,22,t["surface"],tone,4,stroke_opacity=.55)
        circle(root,x-81,326,2,tone,class_="glow")
        label(root,term,x,330,9.8,t["primary"],650,text_anchor="middle")
    return serialize(root)
