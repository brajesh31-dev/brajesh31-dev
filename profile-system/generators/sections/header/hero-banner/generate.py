"""Generate and save both README hero variants."""

import sys
from pathlib import Path

SYSTEM = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(SYSTEM))

from generators.core.svg.builder import load_config, write_asset
from renderer import render

CONFIG = SYSTEM / "config"
OUTPUT = SYSTEM / "generated/header/hero-banner"


def build(output=OUTPUT):
    identity = load_config(CONFIG / "identity/developer.json")
    layout = load_config(CONFIG / "layout/header/hero-banner.json")
    animation = load_config(CONFIG / "animations/hero-banner.json")
    variants = {}
    for theme in ("dark", "light"):
        palette = load_config(CONFIG / f"themes/{theme}.json")
        variants[theme] = render(identity, palette, layout, animation)
    for theme, svg in variants.items():
        write_asset(output / theme / "hero.svg", svg)


if __name__ == "__main__":
    build()
