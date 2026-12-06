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
ALIASES = {
    "html": "html5", "css": "css3", "shell": "gnubash", "jupyter notebook": "jupyter",
    "c++": "cplusplus", "c#": "csharp", "f#": "fsharp", "objective-c": "objectivec",
    "objective-c++": "objectivecplusplus", "r": "r",
}


@lru_cache(maxsize=1)
def linguist_colors():
    system = Path(__file__).resolve().parents[3]
    return load_config(system / "config/layout/project-universe/linguist-colors.json")["colors"]


@lru_cache(maxsize=1)
def reference_design():
    return load_config(Path(__file__).resolve().parents[3] / "config/layout/project-universe/design.json")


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
    def __init__(self, key, theme, avatar, height, icons):
        design = reference_design()
        palette = design["themes"][theme]
        self.key, self.theme, self.height, self.width = key, theme, height, design["width"]
        self.bg = palette["organic" if key in {"metro", "map"} else "space"]
        self.surface = self.bg
        self.ink, self.muted = palette["ink"], palette["muted"]
        self.blue, self.green, self.gold = palette["cyan"], palette["green"], palette["gold"]
        self.border, self.wire = palette["border"], palette["wire"]
        self.avatar = avatar
        self.icons = icons
        self.rng = random.Random(key)
        self.parts = []
        self.avatar_count = 0
        self.python_mark = False

    def add(self, *markup):
        self.parts.extend(markup)

    def text(self, x, y, value, size=22, color=None, anchor="start", mono=False, fit=None, weight=400, outline=False):
        value = str(value)
        family = ' font-family="monospace" letter-spacing=".65"' if mono else ""
        compression = f' textLength="{fit}" lengthAdjust="spacingAndGlyphs"' if fit and len(value)*size*.55 > fit else ""
        stroke = f' paint-order="stroke" stroke="{self.bg}" stroke-width="3" stroke-linejoin="round"' if outline else ""
        self.add(f'<text x="{x:.1f}" y="{y:.1f}" fill="{color or self.ink}" font-size="{size}" text-anchor="{anchor}" font-weight="{weight}"{family}{compression}{stroke}>{escape(value)}</text>')

    def label(self, x, y, value, max_chars=23, **style):
        value = str(value)
        self.text(x, y, value if len(value) <= max_chars else value[:max_chars - 1] + "…", **style)

    def color(self, language):
        return language_color(language or "Unclassified", self.bg, self.surface, self.theme == "dark")

    def paint(self, language):
        known = linguist_colors().get((language or "").casefold())
        if not known:
            return self.color(language)
        if self.theme == "light":
            return "#" + "".join(f"{round(v*.73):02x}" for v in bytes.fromhex(known[1:]))
        return known

    def circle(self, x, y, r, fill="none", stroke="none", extra=""):
        self.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{fill}" stroke="{stroke}" {extra}/>')

    def path(self, d, color, width=1, extra=""):
        self.add(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}" {extra}/>')

    def ring(self, x, y, r, color, duration, reverse=False):
        direction = "reverse" if reverse else "normal"
        self.circle(x, y, r, stroke=color, extra=f'class="spin" style="--origin:{x:.1f}px {y:.1f}px;--duration:{duration}s;animation-direction:{direction}" stroke-dasharray="31 12 17 12" stroke-opacity=".72"')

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

    def badge(self, x, y, language, r=22, solid=False):
        color = self.color(language)
        paint = self.paint(language)
        self.circle(x, y, r, paint, paint, 'stroke-width="1"'+('' if solid else ' fill-opacity=".20"'))
        ink = "#121927" if luminance(rgb(paint)) > .19 else "#ffffff"
        name = (language or "").casefold()
        slug = ALIASES.get(name, name if re.fullmatch("[a-z0-9]+", name) else "")
        icon = self.icons.get(slug)
        if icon:
            scale = min(27, r*1.26)/24
            tint = ink if solid else color
            if slug == "python":
                if not self.python_mark:
                    self.add('<defs><linearGradient id="python-mark" x2="0" y2="1">'
                             '<stop stop-color="#3775a9"/><stop offset=".54" stop-color="#3775a9"/>'
                             '<stop offset=".55" stop-color="#ffd343"/><stop offset="1" stop-color="#ffd343"/>'
                             '</linearGradient></defs>')
                    self.python_mark = True
                tint = "url(#python-mark)"
            self.add(f'<path d="{icon}" fill="{tint}" transform="translate({x-12*scale:.1f} {y-12*scale:.1f}) scale({scale:.3f})"/>')
        else:
            initials = (language or "—").split()[0][:4].upper()
            self.text(x, y+4, initials, min(13,max(8,int(r*.62))), ink if solid else color,
                      "middle", True, fit=r*1.55, weight=700)

    def moving(self, d, period, delay=0, rest=50, orientation="0deg", fade=False):
        classes = "signal vanish" if fade else "signal"
        self.add(f"""<g class="{classes}" style="offset-path:path('{d}');--duration:{period}s;animation-delay:{delay}s;--rest:{rest}%;offset-rotate:{orientation}">""")

    def signal(self, d, color, period, delay=0, r=4):
        self.moving(d, period, delay, fade=True)
        self.circle(0, 0, r, color)
        self.add("</g>")

    def title(self, deck, heading, subtitle=None, color=None, size=36):
        self.text(34, 32, deck, 11, color or self.muted, mono=True)
        self.text(34, 68, heading, min(size,27), mono=self.key not in {"metro","map"}, weight=700)
        if subtitle:
            self.text(34, 91, subtitle, 14, self.muted)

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
        frame = ""
        if self.key != "divider":
            frame = f'<rect x="1" y="1" width="{self.width-2}" height="{self.height-2}" rx="17" fill="{self.bg}" stroke="{self.border}"/>'
        portrait = (f'<image id="avatar-image" width="100" height="100" href="data:image/jpeg;base64,{self.avatar}"/>'
                    if self.avatar and self.avatar_count else "")
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.width}" height="{self.height}" viewBox="0 0 {self.width} {self.height}" role="img" aria-labelledby="title desc">'
                f'<title id="title">{TITLES[self.key]}</title><desc id="desc">{escape(desc)}</desc>'
                f'<defs><radialGradient id="surface"><stop stop-color="{self.surface}"/><stop offset="1" stop-color="{self.bg}"/></radialGradient>'
                f'<radialGradient id="halo"><stop stop-color="{self.blue}" stop-opacity=".38"/><stop offset="1" stop-color="{self.blue}" stop-opacity="0"/></radialGradient>'
                f'<radialGradient id="sunlight"><stop stop-color="{self.gold}" stop-opacity=".85"/><stop offset="1" stop-color="{self.gold}" stop-opacity="0"/></radialGradient>{portrait}</defs>'
                f'<style>{css}</style><g font-family="Arial,Helvetica,sans-serif">{frame}'
                + "".join(self.parts) + '</g></svg>\n').encode()

    def stars(self, count):
        for i in range(count):
            x, y = self.rng.uniform(15,self.width-15), self.rng.uniform(110,self.height-20)
            motion = f'class="pulse" style="--duration:{4+i%5}s"' if i%13==0 else 'opacity=".22"'
            self.circle(x,y,self.rng.choice((.6,.8,1.25)),self.muted,extra=motion)

