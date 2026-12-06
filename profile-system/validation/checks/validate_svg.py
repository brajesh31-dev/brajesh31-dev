"""Check generated SVGs for self-contained, accessible image markup."""

import re
from pathlib import Path
from xml.etree import ElementTree as ET

SVG = "{http://www.w3.org/2000/svg}"
ALLOWED = frozenset("""
svg title desc metadata defs style g rect circle line path polyline polygon text tspan
linearGradient radialGradient stop filter feGaussianBlur feMerge feMergeNode
feTurbulence feDisplacementMap animateTransform animate mask clipPath symbol use
""".split())
URL = re.compile(r"url\(\s*([^)]*?)\s*\)", re.IGNORECASE)


def validate_svg(path: Path):
    source = path.read_bytes()
    if re.search(rb"<!DOCTYPE|<!ENTITY|<\?xml-stylesheet", source, re.IGNORECASE):
        raise ValueError(f"{path}: external XML declarations are prohibited")
    root = ET.fromstring(source)
    if root.tag != SVG + "svg":
        raise ValueError(f"{path}: expected an SVG root")
    elements = {item.get("id"): item for item in root.iter() if "id" in item.attrib}
    labels = root.get("aria-labelledby", "").split()
    for required in ("title", "desc"):
        if not any(
            key in elements and elements[key].tag == SVG + required and elements[key].text
            for key in labels
        ):
            raise ValueError(f"{path}: missing accessible {required}")

    def check_reference(value):
        if not value.startswith("#") or value[1:] not in elements:
            raise ValueError(f"{path}: unresolved or external reference {value!r}")

    for element in root.iter():
        if not element.tag.startswith(SVG) or element.tag[len(SVG):] not in ALLOWED:
            raise ValueError(f"{path}: disallowed element {element.tag}")
        values = list(element.attrib.values())
        for attribute, value in element.attrib.items():
            name = attribute.rsplit("}", 1)[-1].lower()
            if name.startswith("on") or name in {"src", "base"}:
                raise ValueError(f"{path}: disallowed attribute {attribute}")
            if name == "href":
                check_reference(value)
            if name == "attributename" and value.rsplit(":", 1)[-1].lower() in {"href", "src"}:
                raise ValueError(f"{path}: animation of resource references is prohibited")
        if element.tag == SVG + "style":
            values.append(element.text or "")
        for value in values:
            if re.search(r"@import|@font-face", value, re.IGNORECASE):
                raise ValueError(f"{path}: imports and embedded fonts are prohibited")
            for match in URL.finditer(value):
                check_reference(match.group(1).strip("'\x22"))
    return root


if __name__ == "__main__":
    system = Path(__file__).resolve().parents[2]
    for variant in ("dark", "light"):
        asset = system / f"generated/header/hero-banner/{variant}/hero.svg"
        validate_svg(asset)
        print(f"Validated {asset.relative_to(system)}")
