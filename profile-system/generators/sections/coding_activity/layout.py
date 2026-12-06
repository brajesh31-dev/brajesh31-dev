"""Shared reference geometry and safe SVG primitives for the observatory."""
from html import escape

CORNER_PATH = "M22 49V23H48 M472 23H498V49 M22 561V587H48 M472 587H498V561"


class Instrument:
    def __init__(self, theme, palette, config, title, description):
        self.theme = theme
        self.palette = palette
        self.width = config["width"]
        self.height = config["height"]
        self.title = title
        self.description = description
        self.parts = []
        self.definitions = []
        self.styles = []

    def add(self, *markup):
        self.parts.extend(markup)

    def color(self, token):
        return self.palette[token]

    def resolve(self, value):
        return self.palette.get(value, value)

    def text(self, x, y, content, size=10, color="secondaryText", anchor="start",
             weight=400, mono=False, limit=None):
        content = str(content)
        density = f' textLength="{limit}" lengthAdjust="spacingAndGlyphs"' if limit and len(content)*size*.57 > limit else ""
        face = ' font-family="Consolas, Menlo, monospace"' if mono else ""
        self.add(f'<text x="{x:g}" y="{y:g}" font-size="{size:g}" fill="{self.resolve(color)}" text-anchor="{anchor}" font-weight="{weight}"{face}{density}>{escape(content)}</text>')

    def path(self, d, color, width=1, extra=""):
        self.add(f'<path d="{d}" fill="none" stroke="{self.resolve(color)}" stroke-width="{width:g}" {extra}/>')

    def rect(self, x, y, width, height, color, radius=0, extra=""):
        self.add(f'<rect x="{x:g}" y="{y:g}" width="{width:g}" height="{height:g}" rx="{radius:g}" fill="{self.resolve(color)}" {extra}/>')

    def circle(self, x, y, radius, fill="none", stroke="none", extra=""):
        self.add(f'<circle cx="{x:g}" cy="{y:g}" r="{radius:g}" fill="{self.resolve(fill)}" stroke="{self.resolve(stroke)}" {extra}/>')

    def begin(self, background, eyebrow, subtitle, indicator, indicator_width=83):
        self.rect(.75, .75, self.width-1.5, self.height-1.5, background, 12,
                  f'stroke="{self.color("border")}"')
        self.path(CORNER_PATH, "instrumentGrid", 1.2)
        self.text(31,34,eyebrow,10,"cyan",mono=True)
        self.text(31,65,self.title,27,"primaryText",weight=700)
        self.text(31,85,subtitle,11)
        self.rect(488-indicator_width,24,indicator_width,24,"instrumentSurface",5,
                  f'stroke="{self.color("border")}"')
        self.text(488-indicator_width/2,39.5,indicator,9,"cyan","middle",mono=True,limit=indicator_width-10)

    def separators(self):
        self.path("M31 439H489 M31 549H489","border",1.2)

    def render(self):
        defs = f'<defs>{"".join(self.definitions)}</defs>' if self.definitions else ""
        css = "".join(self.styles) + "@media(prefers-reduced-motion:reduce){.motion{animation:none!important}}"
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.width}" height="{self.height}" viewBox="0 0 {self.width} {self.height}" role="img" aria-labelledby="title desc">'
                f'<title id="title">{escape(self.title)}</title><desc id="desc">{escape(self.description)}</desc>'
                + defs + f'<style>{css}</style><g font-family="Arial, Helvetica, sans-serif">'
                + "".join(self.parts) + "</g></svg>\n").encode()

