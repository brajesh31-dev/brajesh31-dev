"""Generate both professional availability card variants."""

import sys
from pathlib import Path

SYSTEM = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(SYSTEM))

from generators.core.svg.builder import load_config, write_asset
from renderer import render

CONFIG = SYSTEM / "config"
OUTPUT = SYSTEM / "generated/header/professional-status"


def build(output=OUTPUT):
    developer = load_config(CONFIG / "identity/developer.json")
    availability = load_config(CONFIG / "identity/availability.json")
    layout = load_config(CONFIG / "layout/header/professional-status.json")
    motion = load_config(CONFIG / "animations/professional-status.json")
    assets = {}
    for variant in ("dark", "light"):
        theme = load_config(CONFIG / f"themes/{variant}.json")
        assets[variant] = render(developer, availability, theme, layout, motion)
    for variant, svg in assets.items():
        write_asset(output / variant / "status.svg", svg)


if __name__ == "__main__":
    build()
