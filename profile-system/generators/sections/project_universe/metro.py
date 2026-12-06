"""Route animated trains through repository stations and an avatar interchange."""
from collections import defaultdict


def draw(c, snapshot, data):
    c.title("05 / NETWORK DIAGRAM", "Every line is a primary language · every stop is a repository")
    groups = defaultdict(list)
    for repo in data["metro"]:
        groups[repo["language"]].append(repo)
    hub = 211
    for i, (language, repos) in enumerate(groups.items()):
        y = 195 + i*120
        color = c.color(language)
        c.badge(65, y, language, 17)
        c.label(92, y-15, language or "Unclassified", 19, size=15, color=color, mono=True)
        route = f"M92 {y}H235Q249 {y} 262 {y+17}L{294+i*3} {hub}Q{309+i*3} {hub+17} {327+i*3} {hub+17}H358Q380 {hub+17} 396 {hub+41}L455 {y+38}Q466 {y+49} 486 {y+49}H949"
        c.path(route, color, 5, 'stroke-linejoin="round" opacity=".86"')
        c.add(f'<g class="signal" style="offset-path:path(\'{route}\');offset-rotate:auto;--duration:{10+i}s;animation-delay:{-i*1.7}s;--rest:{68+i*2}%">')
        c.add(f'<rect x="-11" y="-5" width="22" height="10" rx="4" fill="{c.ink}" stroke="{c.bg}"/>')
        c.path("M-5 0H5", color, 2)
        c.add('</g>')
        for j, repo in enumerate(repos):
            x = 506+j*424/max(len(repos), 1)
            c.circle(x, y+49, 7, c.bg, color, 'stroke-width="3"')
            c.label(x, y+75+(j%2)*18, repo["name"], max(8,min(24,68//len(repos))), size=15, anchor="middle")
    c.avatar_at(344, hub, 32, c.blue)
    c.text(344, hub+63, f'@{snapshot["username"]}', 15, c.muted, "middle", True)

