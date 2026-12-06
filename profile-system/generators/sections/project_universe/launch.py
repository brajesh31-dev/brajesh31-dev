"""The reference creation-date chronology, oldest to newest."""

def draw(c,snapshot,data):
    c.title("P R O J E C T  L A U N C H  S E Q U E N C E","Where the work went next")
    entries=list(reversed(data["launch"]))
    route="M70 190H970"
    c.path(route,c.wire,1.8,'stroke-dasharray="8 10"')
    if entries:
        c.signal(route,c.blue,9,-1,3.5)
    for i,repo in enumerate(entries):
        x=90+172*i if len(entries)==6 else (90+860*i/max(1,len(entries)-1) if len(entries)>1 else 520)
        y=128 if i%2==0 else 253
        language=repo["language"]
        c.ring(x,190,26,c.paint(language),16+i)
        c.badge(x,190,language,20)
        c.text(x,y-20,repo["createdAt"][:10],10,c.muted,"middle",True)
        c.text(x,y,repo["name"],14,anchor="middle",mono=True,fit=159,weight=700)
        c.text(x,y+17,f'{language or "Unclassified"} · ★ {repo["stars"]:,}',11,c.color(language),"middle",True,fit=159)
    c.path("M34 305H1006",c.wire,extra='stroke-dasharray="2 10"')
    c.text(34,330,f'{len(entries)} newest repositories · creation dates in UTC',11,c.muted,mono=True)

