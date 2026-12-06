"""Small standard-library primitives for generating repository SVG assets."""

import json
import os
import tempfile
from pathlib import Path
from xml.etree import ElementTree as ET


def node(parent, tag, text=None, **attributes):
    attrs = {
        key.rstrip("_").replace("_", "-"): str(value)
        for key, value in attributes.items()
    }
    element = ET.Element(tag, attrs) if parent is None else ET.SubElement(parent, tag, attrs)
    element.text = text
    return element


def local_ref(identifier):
    return f"url(#{identifier})"


def load_config(path):
    return json.loads(path.read_text(encoding="utf-8"))


def serialize(root):
    ET.indent(root, space="  ")
    return ET.tostring(root, encoding="utf-8", xml_declaration=True) + b"\n"


def write_asset(path: Path, data: bytes):
    """Replace an asset atomically using a temporary file in its directory."""
    path.parent.mkdir(parents=True, exist_ok=True)
    handle = tempfile.NamedTemporaryFile(dir=path.parent, delete=False)
    temporary = Path(handle.name)
    try:
        with handle:
            handle.write(data)
        os.replace(temporary, path)
    finally:
        temporary.unlink(missing_ok=True)
