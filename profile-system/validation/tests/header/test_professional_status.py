import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from xml.etree import ElementTree as ET

SYSTEM = Path(__file__).resolve().parents[3]
SECTION = SYSTEM / "generators/sections/header/professional-status"
CONFIG = SYSTEM / "config"
sys.path.insert(0, str(SYSTEM))

from validation.checks.validate_svg import SVG, validate_svg

spec = importlib.util.spec_from_file_location("professional_status_renderer", SECTION / "renderer.py")
renderer = importlib.util.module_from_spec(spec)
spec.loader.exec_module(renderer)


def read_json(path):
    return json.loads(path.read_bytes())


def luminance(color):
    channels = [int(color[index:index + 2], 16) / 255 for index in (1, 3, 5)]
    linear = [value / 12.92 if value <= 0.04045 else ((value + 0.055) / 1.055) ** 2.4
              for value in channels]
    return sum(channel * weight for channel, weight in zip(linear, (0.2126, 0.7152, 0.0722)))


class ProfessionalStatusTests(unittest.TestCase):
    def setUp(self):
        self.availability = read_json(CONFIG / "identity/availability.json")
        self.developer = read_json(CONFIG / "identity/developer.json")
        self.layout = read_json(CONFIG / "layout/header/professional-status.json")
        self.motion = read_json(CONFIG / "animations/professional-status.json")
        self.assets = read_json(SYSTEM / "ASSET_MANIFEST.json")["assets"]
        self.cards = [asset for asset in self.assets if asset["subsection"] == "professional-status"]

    def test_generation_is_deterministic_and_matches_both_tracked_assets(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory)
            generate = (
                "import runpy, sys; from pathlib import Path; "
                "sys.path.insert(0, str(Path(sys.argv[1]).parent)); "
                "runpy.run_path(sys.argv[1])['build'](Path(sys.argv[2]))"
            )
            command = [sys.executable, "-B", "-c", generate, str(SECTION / "generate.py"), directory]
            subprocess.run(command, check=True, cwd=directory)
            paths = [Path(f"{theme}/status.svg") for theme in ("dark", "light")]
            first = {path: (output / path).read_bytes() for path in paths}
            self.assertEqual(len(list(output.rglob("*.svg"))), 2)
            subprocess.run(command, check=True, cwd=directory)
            for path, svg in first.items():
                self.assertEqual(svg, (output / path).read_bytes())
                self.assertEqual(svg, (SYSTEM / "generated/header/professional-status" / path).read_bytes())

    def test_accessible_self_contained_card_content_and_motion(self):
        for asset in self.cards:
            with self.subTest(theme=asset["theme"]):
                root = validate_svg(SYSTEM / asset["path"])
                self.assertEqual(root.get("viewBox"), "0 0 840 150")
                self.assertEqual([node.text for node in root.iter(SVG + "text")], [
                    "OPEN TO CONNECT", "Professional inquiries", "Software Engineer | AI & Full-Stack",
                    "AI & Agents", "Full-Stack Engineering", "Open Source", "Developer Tools", "Get in touch",
                ])
                self.assertEqual(len(root.findall(f'.//{SVG}g[@class="specialization-chip"]')), 4)
                bars = root.find(f'.//{SVG}g[@class="activity-bars"]')
                self.assertEqual(len(bars), 6)
                self.assertEqual(bars.get("aria-hidden"), "true")
                style = root.find(f".//{SVG}style").text
                for track in ("ring-size", "ring-fade", "edge-shimmer", "bar-rise"):
                    self.assertIn(f"@keyframes {track}", style)
                self.assertIn("(prefers-reduced-motion: reduce)", style)

    def test_employment_claims_require_explicit_confirmation_and_text_escapes(self):
        theme = read_json(CONFIG / "themes/dark.json")
        for confirmed in (False, "true", True):
            with self.subTest(confirmed=confirmed):
                availability = {**self.availability, "confirmed": confirmed,
                                "professional_title": "Engineer <AI> & tooling"}
                result = renderer.render(self.developer, availability, theme, self.layout, self.motion)
                labels = [node.text for node in ET.fromstring(result).iter(SVG + "text")]
                self.assertEqual(labels[2], "Engineer <AI> & tooling")
                if confirmed is True:
                    self.assertEqual(labels[:2], ["OPEN TO WORK", "Remote · Full-time or Internship"])
                else:
                    self.assertEqual(labels[:2], ["OPEN TO CONNECT", "Professional inquiries"])
                    self.assertNotIn(b"Full-time", result)

    def test_manifest_and_readme_placement(self):
        self.assertEqual(len(self.cards), 2)
        self.assertEqual(len({asset["id"] for asset in self.assets}), len(self.assets))
        self.assertEqual({asset["theme"] for asset in self.cards}, {"dark", "light"})
        readme = (SYSTEM.parent / "README.md").read_text(encoding="utf-8")
        start = readme.index("</picture>")
        end = readme.index("# Hey, I")
        card = readme[start:end]
        self.assertNotIn("professional-status", readme[:start] + readme[end:])
        self.assertIn(f'href="{self.availability["contact_url"]}"', card)
        for asset in self.cards:
            self.assertEqual(asset["dimensions"], {"width": 840, "height": 150})
            self.assertEqual(asset["external_runtime_dependencies"], [])
            self.assertEqual(asset["status"], "implemented")
            self.assertEqual(len(asset["configuration"]), 5)
            for path in asset["configuration"]:
                self.assertIsInstance(read_json(SYSTEM / path), dict)
            for path in (asset["path"], asset["generator"]):
                self.assertTrue((SYSTEM / path).is_file())
            self.assertIn(f'srcset="./profile-system/{asset["path"]}"', card)

    def test_text_contrast_for_each_theme(self):
        for asset in self.cards:
            theme = read_json(CONFIG / f'themes/{asset["theme"]}.json')
            palette = theme["professional_status"]
            pairs = [(palette[key], palette[surface]) for key in ("title", "muted", "contact")
                     for surface in ("surface", "highlight")]
            pairs.extend((accent["text"], accent["tint"]) for accent in palette["accents"].values())
            status = palette["accents"][self.availability["status_indicator_accent"]]
            pairs.extend((status["text"], palette[surface]) for surface in ("surface", "highlight"))
            for fg, bg in pairs:
                with self.subTest(theme=asset["theme"], foreground=fg, background=bg):
                    low, high = sorted((luminance(fg), luminance(bg)))
                    self.assertGreaterEqual((high + 0.05) / (low + 0.05),
                                            theme["contrast"]["minimum_text_ratio"])
