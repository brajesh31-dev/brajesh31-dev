"""Shared typography, surfaces and motion primitives for the six illustrations."""
import hashlib
import math
import random
import re
from html import escape

TITLES = {
    "constellation": "Project Constellation", "launch": "Project Launch Sequence",
    "galaxy": "Developer Repo Galaxy", "solar": "Developer Solar System",
    "metro": "Commit Metro", "map": "Project Map", "divider": "Section divider",
}


def point(x, y, rx, ry, angle):
    return x + rx * math.cos(angle), y + ry * math.sin(angle)


class Canvas:
    def __init__(self, key, theme, palette, avatar, height, icons):
        self.key, self.theme, self.height = key, theme, height
        self.bg = palette["surface"]
        self.ink = palette["title"]
        self.muted = palette["muted"]
        self.blue = palette["edge"][2]
        self.avatar = avatar
        self.icons = icons
        self.rng = random.Random(key)
        self.parts = []

    def add(self, *markup):
        self.parts.extend(markup)

    def text(self, x, y, value, size=22, color=None, anchor="start", mono=False):
        family = ' font-family="monospace" letter-spacing=".7"' if mono else ""
        self.add(f'<text x="{x:.1f}" y="{y:.1f}" fill="{color or self.ink}" font-size="{size}" text-anchor="{anchor}"{family}>{escape(str(value))}</text>')

    def label(self, x, y, value, max_chars=23, **style):
        value = str(value)
        self.text(x, y, value if len(value) <= max_chars else value[:max_chars - 1] + "…", **style)

    def color(self, language):
        index = int(hashlib.sha256((language or "").encode()).hexdigest()[:6], 16)
        hue = (index * 137) % 360
        return f"hsl({hue},68%,{70 if self.theme == 'dark' else 34}%)"

    def circle(self, x, y, r, fill="none", stroke="none", extra=""):
        self.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{fill}" stroke="{stroke}" {extra}/>')

    def path(self, d, color, width=1, extra=""):
        self.add(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}" {extra}/>')

    def ring(self, x, y, r, color, duration):
        self.circle(x, y, r, stroke=color, extra=f'class="spin" style="--origin:{x:.1f}px {y:.1f}px;--duration:{duration}s" stroke-dasharray="15 7 2 7" stroke-opacity=".72"')

    def avatar_at(self, x, y, r, color):
        self.circle(x, y, r + 7, "url(#halo)", color, 'stroke-width="2"')
        if self.avatar:
            self.add(f'<clipPath id="avatar-mask"><circle cx="{x}" cy="{y}" r="{r}"/></clipPath>',
                     f'<image href="data:image/jpeg;base64,{self.avatar}" x="{x-r}" y="{y-r}" width="{2*r}" height="{2*r}" clip-path="url(#avatar-mask)"/>')
        else:
            self.text(x, y + 8, "BK", 25, anchor="middle")

    def badge(self, x, y, language, r=22):
        color = self.color(language)
        self.circle(x, y, r, self.bg, color, 'stroke-width="2"')
        name = (language or "").lower()
        slug = {"html": "html5", "css": "css3", "shell": "gnubash", "jupyter notebook": "jupyter"}.get(
            name, re.sub(r"[^a-z0-9]", "", name))
        icon = self.icons.get(slug)
        if icon:
            self.add(f'<path d="{icon}" fill="{color}" transform="translate({x-9:.1f} {y-9:.1f}) scale(.75)"/>')
        else:
            initials = (language or "—").replace(" ", "")[:3].upper()
            self.text(x, y + 5, initials, 13, color, "middle", True)

    def signal(self, d, color, period, delay=0, r=4):
        self.add(f"""<circle class="signal" r="{r}" fill="{color}" style="offset-path:path('{d}');--duration:{period}s;animation-delay:{delay}s"/>""")

    def title(self, deck, subtitle):
        self.text(39, 44, deck, 14, self.blue, mono=True)
        self.text(38, 88, TITLES[self.key], 38)
        self.text(40, 117, subtitle, 16, self.muted)
        self.path("M40 139H960", self.blue, extra='opacity=".34"')

    def image(self, desc):
        css = """
        .spin{transform-origin:var(--origin);animation:spin var(--duration) linear infinite}
        .signal{animation:travel var(--duration) linear infinite;offset-rotate:0deg}
        .pulse{animation:pulse var(--duration,4s) ease-in-out infinite alternate}
        .drift{animation:drift var(--duration,18s) ease-in-out infinite alternate}
        @keyframes spin{to{transform:rotate(360deg)}}
        @keyframes travel{from{offset-distance:0%}to{offset-distance:100%}}
        @keyframes pulse{from{opacity:.35}to{opacity:1}}
        @keyframes drift{to{transform:translate(var(--dx),var(--dy))}}
        @media(prefers-reduced-motion:reduce){.spin,.signal,.pulse,.drift{animation:none}.signal{offset-distance:var(--rest,50%)}}
        """
        stars = []
        for i in range(48 if self.key != "divider" else 0):
            x, y = self.rng.randrange(15, 985), self.rng.randrange(15, self.height - 12)
            motion = 'class="pulse" style="--duration:6s"' if i % 9 == 0 else 'opacity=".24"'
            stars.append(f'<circle cx="{x}" cy="{y}" r="{self.rng.choice([1, 1, 2])}" fill="{self.blue}" {motion}/>')
        grid = "".join(f"M{x} 21V{self.height-21}" for x in range(24, 985, 32))
        grid += "".join(f"M22 {y}H978" for y in range(24, self.height-16, 32))
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 {self.height}" role="img" aria-labelledby="title desc">'
                f'<title id="title">{TITLES[self.key]}</title><desc id="desc">{escape(desc)}</desc>'
                f'<defs><radialGradient id="halo"><stop stop-color="{self.blue}" stop-opacity=".36"/>'
                f'<stop offset="1" stop-color="{self.blue}" stop-opacity="0"/></radialGradient></defs>'
                f'<style>{css}</style><g font-family="system-ui,sans-serif"><rect x="1" y="1" width="998" height="{self.height-2}" rx="19" fill="{self.bg}" stroke="{self.blue}" stroke-opacity=".56"/>'
                f'<path d="{grid}" fill="none" stroke="{self.blue}" opacity=".10"/>'
                + "".join(stars + self.parts) + '</g></svg>\n').encode()

