import json
from datetime import date, timedelta
from html.parser import HTMLParser
from pathlib import Path
import runpy
import sys
import unittest
from xml.etree import ElementTree as ET

SYSTEM = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(SYSTEM))
MODULE = runpy.run_path(str(SYSTEM / "generators/sections/about/generate.py"))

from generators.analytics.header_sources import SourceError, contribution_detail
from generators.components.portraits.avatar import refresh, validated_url
from validation.checks.validate_svg import SVG, validate_svg


class Anchors(HTMLParser):
    def __init__(self):
        super().__init__()
        self.current = None
        self.images = {}

    def handle_starttag(self, tag, properties):
        attrs = dict(properties)
        if tag == "a":
            if self.current:
                raise AssertionError("Nested anchor")
            self.current = attrs.get("href")
        if tag == "img":
            self.images[attrs.get("src")] = self.current

    def handle_endtag(self, tag):
        if tag == "a":
            self.current = None


class AboutTests(unittest.TestCase):
    def setUp(self):
        self.readme = (SYSTEM.parent / "README.md").read_bytes()
        self.assets = [a for a in json.loads((SYSTEM / "ASSET_MANIFEST.json").read_bytes())["assets"]
                       if a.get("enhancement") == "E04"]
        self.cfg = json.loads((SYSTEM / MODULE["LAYOUT"]).read_bytes())
        self.tracks = json.loads((SYSTEM / "data/public/latest-repositories.json").read_bytes())["repositories"]

    def test_scope_and_inventory(self):
        start, end = MODULE["START"], MODULE["END"]
        self.assertEqual(self.readme.count(start), 1)
        self.assertEqual(self.readme.count(end), 1)
        before, rest = self.readme.split(start)
        inside, after = rest.split(end)
        self.assertNotIn(b"interactive Developer Universe", before)
        self.assertIn(b"assets/developer-world/universe-button.svg", after)
        self.assertIn(b"What I Work On", after)
        self.assertNotIn(b"<table", inside)
        self.assertNotIn(b"<details", inside)
        self.assertNotIn(b"generated/about/developer-mixtape/",inside)
        self.assertIn(b"generated/about/developer-mixtape/",after)
        self.assertEqual(len(self.assets), 16)
        for line in self.cfg["summary"]:
            self.assertIn(line.encode(), inside)
        self.assertEqual(MODULE["replace_about"](self.readme, "replacement").split(end)[1], after)
        with self.assertRaises(ValueError):
            MODULE["replace_about"](self.readme + start, "duplicate")

    def test_theme_assets_avatar_and_mixtape(self):
        cache = json.loads((SYSTEM / MODULE["CACHE"]).read_bytes())
        self.assertEqual(len(cache["rows"]), 32)
        self.assertTrue(all(len(x) == 57 for x in cache["rows"]))
        self.assertTrue(cache["source"].startswith("https://avatars.githubusercontent.com/u/"))
        self.assertEqual(len(cache["sha256"]), 64)
        for record in self.assets:
            root = validate_svg(SYSTEM / record["path"])
            self.assertEqual(root.get("width"), str(record["dimensions"]["width"]))
            self.assertEqual(root.get("height"), str(record["dimensions"]["height"]))
            component = record["component"]
            if component in {"developer-identity", "developer-mixtape"}:
                self.assertEqual(root.find(SVG+"image").get("href"), "data:image/jpeg;base64,"+cache["image"])
            if component == "developer-mixtape":
                self.assertEqual(len([e for e in root.iter(SVG+"g") if e.get("id","").startswith("track-")]), len(self.tracks))
                strings = " ".join(e.text or "" for e in root.iter(SVG+"text"))
                for i, repo in enumerate(self.tracks):
                    self.assertIn(repo["name"], strings)
                    self.assertIn(f"SIDE {'A' if i < 5 else 'B'}", strings)
                styles = root.find(f".//{SVG}style").text
                self.assertIn(f"{len(self.tracks)*self.cfg['motion']['trackSeconds']}s steps(1,end) infinite", styles)
                self.assertIn("prefers-reduced-motion", styles)
            if component == "engineering-mindset":
                self.assertEqual(len([e for e in root.iter(SVG+"g") if e.get("id","").startswith("module-")]), 4)
            if component == "developer-passport":
                words = set(e.text for e in root.iter(SVG+"text"))
                self.assertTrue({"BK","THINK","CREATE","EVOLVE","Beyond the Code"} <= words)

    def test_playlist_sort_and_52_week_aggregation(self):
        self.assertEqual(self.tracks, sorted(self.tracks,key=lambda x:(x["createdAt"],x["id"]),reverse=True))
        self.assertLessEqual(len(self.tracks), 10)
        self.assertEqual(len({x["id"] for x in self.tracks}), len(self.tracks))
        now=date(2026,12,6)
        start=now-timedelta(days=364)
        days=[{"date":str(start+timedelta(days=i)),"contributionCount":2 if i%2==0 else 0} for i in range(365)]
        detail=contribution_detail({"total":366},[{"contributionDays":days}],start,now)
        self.assertEqual(detail["activeDays"],183)
        self.assertEqual(len(detail["weekly"]),52)
        self.assertEqual(sum(detail["weekly"]),364)
        with self.assertRaises(SourceError):
            contribution_detail({"total":366},[{"contributionDays":days[:-1]}],start,now)

    def test_avatar_failure_preserves_cache(self):
        sample={"sha256":"x","source":"https://avatars.githubusercontent.com/u/4"}
        def fail(_):
            raise OSError("network")
        self.assertIs(refresh(sample["source"],sample,fail),sample)
        with self.assertRaises(ValueError):
            validated_url("https://avatars.githubusercontent.com.evil.example/u/4")

    def test_clickable_graphics(self):
        parser=Anchors()
        parser.feed(self.readme.decode())
        for src,url in parser.images.items():
            if "/dashboards/impact-in-production/" in src or "/dashboards/project-performance/" in src:
                self.assertIsNone(url, src)
            elif "statistics-badges/" in src or "dashboards/" in src or "repository-cards/" in src:
                self.assertTrue(url,src)
            if "/generated/about/" in src:
                if "/decorations/" in src:
                    self.assertIsNone(url)
                else:
                    self.assertTrue(url,src)
        self.assertIn("https://github.com/brajesh31-dev?tab=followers",parser.images.values())
        self.assertIn("https://github.com/brajesh31-dev?tab=repositories",parser.images.values())
        self.assertIn("./profile-system/documentation/seo/profile-views.md",parser.images.values())
        self.assertIn("./profile-system/documentation/seo/latest-repositories.md",parser.images.values())
