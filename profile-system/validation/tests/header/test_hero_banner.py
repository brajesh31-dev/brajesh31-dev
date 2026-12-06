import json
import sys
import tempfile
import unittest
from pathlib import Path

SYSTEM = Path(__file__).resolve().parents[3]
SECTION = SYSTEM / "generators/sections/header/hero-banner"
sys.path[:0] = [str(SYSTEM), str(SECTION)]

from generate import build
from validation.checks.validate_svg import SVG, validate_svg


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def luminance(color):
    channels = [int(color[index:index + 2], 16) / 255 for index in (1, 3, 5)]
    linear = [value / 12.92 if value <= 0.04045 else ((value + 0.055) / 1.055) ** 2.4
              for value in channels]
    return sum(channel * weight for channel, weight in zip(linear, (0.2126, 0.7152, 0.0722)))


class HeroBannerTests(unittest.TestCase):
    def setUp(self):
        self.manifest = read_json(SYSTEM / "ASSET_MANIFEST.json")
        self.assets = [asset for asset in self.manifest["assets"]
                       if asset["subsection"] == "hero-banner"]

    def test_regeneration_is_deterministic_and_current(self):
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory)
            build(target)
            first = {path.relative_to(target): path.read_bytes() for path in target.glob("*/*.svg")}
            build(target)
            second = {path.relative_to(target): path.read_bytes() for path in target.glob("*/*.svg")}
            self.assertEqual(first, second)
            self.assertEqual(set(first), {Path("dark/hero.svg"), Path("light/hero.svg")})
            for asset in self.assets:
                self.assertEqual(first[Path(asset["theme"]) / "hero.svg"],
                                 (SYSTEM / asset["path"]).read_bytes())

    def test_accessible_self_contained_animated_svg_and_identity(self):
        for asset in self.assets:
            with self.subTest(theme=asset["theme"]):
                root = validate_svg(SYSTEM / asset["path"])
                self.assertEqual(root.get("viewBox"), "0 0 1200 400")
                self.assertEqual((root.get("width"), root.get("height")), ("1200", "400"))
                self.assertEqual([item.text for item in root.iter(SVG + "text")], [
                    "‹ BRAJESH31-DEV ›", "Brajesh Kumar",
                    "Software Engineer | AI & Full-Stack Products",
                ])
                self.assertEqual(len(list(root.iter(SVG + "animateTransform"))), 2)
                self.assertEqual(len(list(root.iter(SVG + "animate"))), 2)
                style = root.find(f".//{SVG}style").text
                self.assertEqual(style.count("@keyframes"), 5)
                self.assertIn("(prefers-reduced-motion: reduce)", style)
                for url in ("url(#name-still)", "url(#border-still)", "url(#crackle-still)"):
                    self.assertIn(url, style)

    def test_manifest_and_configuration(self):
        self.assertEqual(self.manifest["version"], 1)
        self.assertEqual(len(self.assets), 2)
        self.assertEqual({asset["theme"] for asset in self.assets}, {"dark", "light"})
        self.assertEqual(len({asset["id"] for asset in self.assets}), 2)
        for asset in self.assets:
            self.assertEqual(asset["dimensions"], {"width": 1200, "height": 400})
            self.assertEqual(asset["status"], "implemented")
            self.assertEqual(asset["external_runtime_dependencies"], [])
            for key in ("path", "generator"):
                self.assertTrue((SYSTEM / asset[key]).is_file())
            self.assertEqual(len(asset["configuration"]), 4)
            for path in asset["configuration"]:
                self.assertIsInstance(read_json(SYSTEM / path), dict)
        identity = read_json(SYSTEM / "config/identity/developer.json")
        self.assertEqual(identity["previous_username"], "Brajesh31")
        self.assertEqual(identity["github_url"], "https://github.com/brajesh31-dev")

    def test_text_contrast_against_backdrop_stops(self):
        for asset in self.assets:
            theme = read_json(SYSTEM / f'config/themes/{asset["theme"]}.json')
            minimum = theme["contrast"]["minimum_text_ratio"]
            foregrounds = [*theme["name_gradient"], theme["text"]["secondary"]]
            for background in theme["background"]:
                for color in foregrounds:
                    lo, hi = sorted((luminance(color), luminance(background)))
                    self.assertGreaterEqual((hi + 0.05) / (lo + 0.05), minimum)

    def test_readme_hero_references(self):
        intro = (SYSTEM.parent / "README.md").read_text(encoding="utf-8").split("</div>", 1)[0]
        self.assertIn("<picture>", intro)
        self.assertNotIn("gitskins.com", intro)
        for asset in self.assets:
            self.assertIn(f'(prefers-color-scheme: {asset["theme"]})', intro)
            self.assertIn(f'srcset="./profile-system/{asset["path"]}"', intro)
