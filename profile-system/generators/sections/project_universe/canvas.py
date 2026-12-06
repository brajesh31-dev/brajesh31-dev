"""Shared theme, typography, color and motion primitives for the E07 illustrations."""
import colorsys
import hashlib
import math
import random
import re
from functools import lru_cache
from html import escape
from pathlib import Path

from generators.core.svg.builder import load_config

TITLES = {
    "constellation": "Project Constellation", "launch": "Project Launch Sequence",
    "galaxy": "Developer Repo Galaxy", "solar": "Developer Solar System",
    "metro": "Commit Metro", "map": "Project Map", "divider": "Section divider",
}
SURFACES = {
    "constellation": ("#090f20", "#141d38", "#f5f8ff", "#dfe7ff"),
    "launch": ("#121721", "#1d2637", "#f6f8fb", "#e2e9f3"),
    "galaxy": ("#0c0c1e", "#222044", "#f8f7ff", "#e8e3fa"),
    "solar": ("#101524", "#22253e", "#f8f8fd", "#e8eafa"),
    "metro": ("#121c1b", "#1a2b27", "#f5faf7", "#e2eee7"),
    "map": ("#101b18", "#142923", "#f4fbf7", "#e2f0e9"),
    "divider": ("#0d1721", "#132336", "#f6f9fe", "#edf3fa"),
}
ALIASES = {
    "html": "html5", "css": "css3", "shell": "gnubash", "jupyter notebook": "jupyter",
    "c++": "cplusplus", "c#": "csharp", "f#": "fsharp", "objective-c": "objectivec",
    "objective-c++": "objectivecplusplus", "r": "r",
}


@lru_cache(maxsize=1)
def linguist_colors():
    system = Path(__file__).resolve().parents[3]
    return load_config(system / "config/layout/project-universe/linguist-colors.json")["colors"]


def luminance(rgb):
    linear = [v / 12.92 if v <= .04045 else ((v+.055)/1.055)**2.4 for v in rgb]
    return sum(v*w for v, w in zip(linear, (.2126, .7152, .0722)))


def rgb(hex_value):
    return [v / 255 for v in bytes.fromhex(hex_value.lstrip("#"))]


@lru_cache(maxsize=1024)
def language_color(language, surface, highlight, dark):
    source = linguist_colors().get(language.casefold())
    if source:
        hue, lightness, saturation = colorsys.rgb_to_hls(*rgb(source))
        saturation = max(.24, saturation)
    else:
        hue = int(hashlib.sha256(language.casefold().encode()).hexdigest()[:6], 16) % 360 / 360
        lightness, saturation = (.70 if dark else .30), .68
    surfaces = [luminance(rgb(v)) for v in (surface, highlight)]
    step = .012 if dark else -.012
    while True:
        color = colorsys.hls_to_rgb(hue, lightness, saturation)
        rank = luminance(color)
        if all((max(rank, bg)+.05)/(min(rank,bg)+.05) >= 4.57 for bg in surfaces):
            return "#" + "".join(f"{round(c*255):02x}" for c in color)
        lightness += step


def point(x, y, rx, ry, angle):
    return x + rx * math.cos(angle), y + ry * math.sin(angle)


class Canvas:
    def __init__(self, key, theme, palette, avatar, height, icons, width=1000):
        self.key, self.theme, self.height, self.width = key, theme, height, width
        dark, dark_glow, light, light_glow = SURFACES[key]
        self.bg, self.surface = (dark, dark_glow) if theme == "dark" else (light, light_glow)
        self.ink = palette["title"]
        self.muted = palette["muted"]
        self.blue = palette["edge"][2]
        self.green = "#76d9ad" if theme == "dark" else "#176446"
        self.gold = "#ffc566" if theme == "dark" else "#a3660c"
        self.avatar = avatar
        self.icons = icons
        self.rng = random.Random(key)
        self.parts = []
        self.avatar_count = 0

    def add(self, *markup):
        self.parts.extend(markup)

    def text(self, x, y, value, size=22, color=None, anchor="start", mono=False, fit=None, weight=400):
        value = str(value)
        family = ' font-family="monospace" letter-spacing=".65"' if mono else ""
        compression = f' textLength="{fit}" lengthAdjust="spacingAndGlyphs"' if fit and len(value)*size*.55 > fit else ""
        self.add(f'<text x="{x:.1f}" y="{y:.1f}" fill="{color or self.ink}" font-size="{size}" text-anchor="{anchor}" font-weight="{weight}"{family}{compression}>{escape(value)}</text>')

    def label(self, x, y, value, max_chars=23, **style):
        value = str(value)
        self.text(x, y, value if len(value) <= max_chars else value[:max_chars - 1] + "…", **style)

    def color(self, language):
        return language_color(language or "Unclassified", self.bg, self.surface, self.theme == "dark")

    def circle(self, x, y, r, fill="none", stroke="none", extra=""):
        self.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{fill}" stroke="{stroke}" {extra}/>')

    def path(self, d, color, width=1, extra=""):
        self.add(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}" {extra}/>')

    def ring(self, x, y, r, color, duration, reverse=False):
        direction = "reverse" if reverse else "normal"
        self.circle(x, y, r, stroke=color, extra=f'class="spin" style="--origin:{x:.1f}px {y:.1f}px;--duration:{duration}s;animation-direction:{direction}" stroke-dasharray="15 7 2 7" stroke-opacity=".72"')

    def avatar_at(self, x, y, r, color, solar=False):
        self.avatar_count += 1
        mask = f"avatar-mask-{self.avatar_count}"
        self.circle(x, y, r+18, "url(#sunlight)" if solar else "url(#halo)", extra='class="pulse"')
        self.circle(x, y, r+3, self.bg, color, 'stroke-width="2"')
        if self.avatar:
            self.add(f'<clipPath id="{mask}"><circle cx="{x}" cy="{y}" r="{r}"/></clipPath>',
                     f'<g clip-path="url(#{mask})"><use href="#avatar-image" transform="translate({x-r} {y-r}) scale({2*r/100:.4f})"/></g>')
        else:
            self.text(x, y+6, "BK", 18, anchor="middle")

    def badge(self, x, y, language, r=22):
        color = self.color(language)
        self.circle(x, y, r, self.bg, color, 'stroke-width="2"')
        name = (language or "").casefold()
        slug = ALIASES.get(name, name if re.fullmatch("[a-z0-9]+", name) else "")
        icon = self.icons.get(slug)
        if icon:
            scale = r / 19
            self.add(f'<path d="{icon}" fill="{color}" transform="translate({x-12*scale:.1f} {y-12*scale:.1f}) scale({scale:.3f})"/>')
        else:
            initials = (language or "—").split()[0][:4].upper()
            self.text(x, y+4, initials, max(8,int(r*.62)), color, "middle", True, fit=r*1.55)

    def moving(self, d, period, delay=0, rest=50, orientation="0deg", fade=False):
        classes = "signal vanish" if fade else "signal"
        self.add(f"""<g class="{classes}" style="offset-path:path('{d}');--duration:{period}s;animation-delay:{delay}s;--rest:{rest}%;offset-rotate:{orientation}">""")

    def signal(self, d, color, period, delay=0, r=4):
        self.moving(d, period, delay, fade=True)
        self.circle(0, 0, r, color)
        self.add("</g>")

    def title(self, deck, heading, subtitle=None, color=None, size=36):
        self.text(36, 35, deck, 15, color or self.blue, mono=True, weight=700)
        self.text(35, 78, heading, size, weight=710)
        if subtitle:
            self.text(37, 104, subtitle, 16, self.muted)

    def image(self, desc):
        css = """
        .spin{transform-origin:var(--origin);animation:spin var(--duration) linear infinite}
        .signal{offset-distance:var(--rest,50%);animation:travel var(--duration) linear infinite}
        .vanish{animation-name:travel,visibility-cycle}
        .pulse{animation:pulse var(--duration,4s) ease-in-out infinite alternate}
        @keyframes spin{to{transform:rotate(360deg)}}
        @keyframes travel{from{offset-distance:0%}to{offset-distance:100%}}
        @keyframes visibility-cycle{0%,100%{opacity:0}9%,91%{opacity:1}}
        @keyframes pulse{from{opacity:.32}to{opacity:.9}}
        @media(prefers-reduced-motion:reduce){.spin,.signal,.pulse{animation:none}}
        """
        stars = []
        if self.key in {"constellation", "galaxy", "solar"}:
            for i in range(64):
                x, y = self.rng.randrange(16, self.width-16), self.rng.randrange(13, self.height-12)
                alpha = self.rng.uniform(.17, .48)
                stars.append(f'<circle cx="{x}" cy="{y}" r="{self.rng.choice([.5,.7,1.1])}" fill="{self.blue}" opacity="{alpha:.2f}"/>')
        portrait = (f'<image id="avatar-image" width="100" height="100" href="data:image/jpeg;base64,{self.avatar}"/>'
                    if self.avatar and self.avatar_count else "")
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.width} {self.height}" role="img" aria-labelledby="title desc">'
                f'<title id="title">{TITLES[self.key]}</title><desc id="desc">{escape(desc)}</desc>'
                f'<defs><radialGradient id="surface"><stop stop-color="{self.surface}"/><stop offset="1" stop-color="{self.bg}"/></radialGradient>'
                f'<radialGradient id="halo"><stop stop-color="{self.blue}" stop-opacity=".38"/><stop offset="1" stop-color="{self.blue}" stop-opacity="0"/></radialGradient>'
                f'<radialGradient id="sunlight"><stop stop-color="{self.gold}" stop-opacity=".85"/><stop offset="1" stop-color="{self.gold}" stop-opacity="0"/></radialGradient>{portrait}</defs>'
                f'<style>{css}</style><g font-family="system-ui,sans-serif"><rect width="{self.width}" height="{self.height}" rx="15" fill="url(#surface)"/>'
                + "".join(stars + self.parts) + '</g></svg>\n').encode()

