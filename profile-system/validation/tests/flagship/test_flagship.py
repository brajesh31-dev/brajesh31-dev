import json
from pathlib import Path
import runpy
import sys
from html.parser import HTMLParser
import unittest

SYSTEM=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(SYSTEM))
G=runpy.run_path(str(SYSTEM/"generators/sections/flagship/generate.py"))
from generators.analytics.flagship_links import verify, destination
from validation.checks.validate_svg import validate_svg


class FlagshipTests(unittest.TestCase):
    def setUp(self):
        self.config=json.loads((SYSTEM/G["CONFIG"]).read_bytes())
        self.projects=G["projects_from"](self.config)
        self.readme=(SYSTEM.parent/"README.md").read_bytes()
        self.block=self.readme.split(G["START"])[1].split(G["END"])[0].decode()

    def test_scope_and_inventory(self):
        self.assertEqual(self.readme.count(G["START"]),1)
        self.assertEqual(self.readme.count(G["END"]),1)
        self.assertTrue(self.readme.split(G["START"])[0].rstrip().endswith(b"<!-- PROFILE-SYSTEM:ENGINEERING-E05:END -->"))
        self.assertTrue(self.readme.split(G["END"])[1].lstrip().startswith(b"<!-- PROFILE-SYSTEM:PROJECT-UNIVERSE-E07:START -->"))
        self.assertNotIn("## 🏗️ Flagship Projects",self.readme.decode())
        self.assertEqual(len(self.projects),10)
        self.assertEqual([len(r) for r in G["rows"](self.projects)],[5,5])
        for p in self.projects:
            self.assertEqual(self.block.count(f'href="#user-content-flagship-{p["id"]}"'),1)
            self.assertEqual(self.block.count(f'name="flagship-{p["id"]}"'),1)
            self.assertIn(p["description"],self.block)
        for banned in ("restoration pending","back to the exhibition","coming soon","<table","<iframe"):
            self.assertNotIn(banned,self.block.lower())

    def test_assets_and_public_data(self):
        rows=[a for a in json.loads((SYSTEM/"ASSET_MANIFEST.json").read_bytes())["assets"] if a.get("enhancement")=="E06"]
        self.assertEqual(len(rows),72)
        self.assertEqual(len({a["id"] for a in rows}),72)
        for a in rows:
            svg=validate_svg(SYSTEM/a["path"])
            self.assertEqual(int(svg.get("width")),a["dimensions"]["width"])
        public=json.loads((SYSTEM/G["PUBLIC"]).read_bytes())["projects"]
        for p,r in zip(self.projects,public,strict=True):
            self.assertEqual(p["technologies"],r["technologies"])
            self.assertEqual(p["highlights"],r["highlights"])
            self.assertEqual(p["id"],r["id"])
            self.assertTrue(r["destination"].startswith("https://"))
            self.assertTrue((SYSTEM/p["documentation"]).is_file())

    def test_link_fallback_and_cache(self):
        p=self.projects[0]
        good=verify([p],{},web=lambda url:True)
        def failure(_):
            raise TimeoutError
        fallback=verify([p],good,web=failure)
        self.assertEqual(destination(p,fallback),("website",p["website"]))
        gone=verify([p],good,web=lambda url:False)
        self.assertEqual(destination(p,gone)[0],"documentation")
