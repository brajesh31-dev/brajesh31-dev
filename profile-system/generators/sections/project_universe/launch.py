"""Display the latest cohort in chronological repository creation order."""

def draw(c, snapshot, data):
    c.title("02 / FLIGHT RECORD", "Repository creation dates · oldest to newest")
    items = list(reversed(data["launch"]))
    for row, start in enumerate(range(0, len(items), 6)):
        line = items[start:start + 6]
        y = 313 + row * 240
        route = f"M48 {y}H952"
        c.path(route, c.blue, 2, 'stroke-dasharray="7 5"')
        for delay in (0, -2.3, -4.6):
            c.signal(route, c.blue, 7, delay)
        for i, repo in enumerate(line):
            x = 88 + 824 * i / max(len(line)-1, 1) if len(line)>1 else 500
            side = -1 if i % 2 else 1
            color = c.color(repo["language"])
            c.badge(x, y, repo["language"], 23)
            c.ring(x, y, 31, color, 16+i)
            c.label(x, y+side*65, repo["name"], 17, size=18, anchor="middle")
            c.text(x, y+side*95, f'{repo["createdAt"][:10]} · ★ {repo["stars"]}', 14, color, "middle", True)
            if repo["description"]:
                c.label(x, y+side*121, repo["description"], 23, size=12, anchor="middle", color=c.muted)

