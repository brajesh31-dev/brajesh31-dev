"""Display the newest repository cohort in chronological creation order."""
import textwrap


def draw(c, snapshot, data):
    c.title("PROJECT LAUNCH SEQUENCE", "Where the work went next", "Repository creation dates · oldest to newest")
    entries = list(reversed(data["launch"]))
    if not entries:
        c.text(500, 202, "No eligible public repositories", 21, c.muted, "middle")
    for row, start in enumerate(range(0, len(entries), 6)):
        line = entries[start:start+6]
        y = 232 + row*236
        route = f"M32 {y}H968"
        c.path(route, c.blue, 2, 'stroke-dasharray="7 7" opacity=".64"')
        for delay in (-1, -3.8, -6.6):
            c.signal(route, c.blue, 8.4, delay)
        for i, repo in enumerate(line):
            x = 91+818*i/max(1,len(line)-1) if len(line)>1 else 500
            side = -1 if i%2 else 1
            color = c.color(repo["language"])
            c.badge(x, y, repo["language"], 21)
            c.ring(x, y, 29, color, 15+i*2, i%2==0)
            c.path(f"M{x} {y+side*34}v{side*9}", color)
            name_lines = textwrap.wrap(repo["name"], 23, break_on_hyphens=True)
            if len(name_lines)>2:
                name_lines = [name_lines[0], "".join(name_lines[1:])]
            label_y = y+side*65 - (len(name_lines)-1)*19*(side<0)
            for offset, name in enumerate(name_lines):
                c.text(x, label_y+offset*19, name, 18, anchor="middle", fit=147, weight=650)
            info_y = label_y - 22 if side<0 else label_y+len(name_lines)*19+4
            c.text(x, info_y, repo["createdAt"][:10], 15, color, "middle", True)
            c.text(x, info_y+side*20, f'{repo["language"] or "Unclassified"} · ★ {repo["stars"]}', 14, c.muted, "middle", fit=147)

