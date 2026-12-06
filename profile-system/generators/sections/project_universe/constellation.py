"""Reference constellation. Connections indicate common ownership."""
POSITIONS = ((520,218,59),(184,180,32),(845,151,32),(800,327,32))


def draw(c, snapshot, data):
    c.title("P R O J E C T  C O N S T E L L A T I O N","A universe of work")
    c.path("M37 101H1003",c.wire,extra='stroke-dasharray="7 19" opacity=".6"')
    repos=data["constellation"]
    for i,(repo,(x,y,_)) in enumerate(zip(repos[1:],POSITIONS[1:]),1):
        path=f"M520 218Q{(520+x)/2} {218+(y-218)*.12} {x} {y}"
        c.path(path,c.wire,extra='stroke-dasharray="3 9"')
        c.signal(path,c.paint(repo["language"]),5+i,-i,2.8)
    for i,(repo,(x,y,radius)) in enumerate(zip(repos,POSITIONS)):
        language=repo["language"]
        c.ring(x,y,radius+12,c.paint(language),18+i*3)
        c.badge(x,y,language,radius)
        c.text(x,y+radius+25,repo["name"],17 if i else 20,anchor="middle",mono=True,fit=238,weight=700)
        c.text(x,y+radius+45,f'{language or "Unclassified"} · {repo["stars"]:,} stars',11,c.muted,"middle",True,fit=226)
    if not repos:
        c.text(520,218,"No eligible public repositories",18,c.muted,"middle",True)

