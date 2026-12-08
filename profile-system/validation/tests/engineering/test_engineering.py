import hashlib
import json
from pathlib import Path
import re
import runpy
import sys
import unittest

SYSTEM=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(SYSTEM))
GEN=runpy.run_path(str(SYSTEM/"generators/sections/engineering/generate.py"))
from generators.analytics.engineering_evidence import releases
from validation.checks.validate_svg import SVG, validate_svg


class EngineeringTests(unittest.TestCase):
    def setUp(self):
        self.cfg=json.loads((SYSTEM/GEN["LAYOUT"]).read_bytes())
        self.readme=(SYSTEM.parent/"README.md").read_bytes()
        self.scope=self.readme.split(GEN["START"])[1].split(GEN["END"])[0]
        self.assets=[r for r in json.loads((SYSTEM/"ASSET_MANIFEST.json").read_bytes())["assets"]
                     if r.get("enhancement")=="E05"]

    def test_original_bytes_positions_and_scope(self):
        source=GEN["check_original"]()
        self.assertTrue(self.scope.lstrip().startswith(source))
        self.assertEqual(self.readme.count(b"What I Work On</h3>"),1)
        self.assertEqual(self.readme.count(b"How I Build</h3>"),1)
        first,second=re.findall(rb"<table[\s\S]*?</table>",source)
        self.assertEqual((first.count(b"<li>"),second.count(b"<li>")),(4,5))
        self.assertLess(first.index(b"<ul>"),first.index(b"./thoughtworks-gif_dribbble.gif"))
        self.assertGreater(second.index(b"<ul>"),second.index(b"./assets/git-header.svg"))
        self.assertEqual(self.readme.count(GEN["START"]),1)
        self.assertEqual(self.readme.count(GEN["END"]),1)
        self.assertTrue(self.readme.split(GEN["END"])[1].lstrip().startswith(
            b"<!-- PROFILE-SYSTEM:FLAGSHIP-PROJECTS-E06:START -->"))
        with self.assertRaises(ValueError):
            GEN["replace_section"](self.readme+GEN["END"],b"duplicate")

    def test_inventory_links_and_sections(self):
        titles=[row[1] for row in self.cfg["sections"]]+["Engineering in Practice"]
        positions=[self.scope.index(f"## {title}".encode()) for title in titles]
        self.assertEqual(positions,sorted(positions))
        self.assertEqual(self.scope.count(b"<picture>"),20)
        self.assertEqual(self.scope.count(b"<a href="),13)
        self.assertEqual(self.scope.count(b"<table"),2)
        self.assertEqual(len(self.assets),40)
        self.assertEqual(len({row["id"] for row in self.assets}),40)
        for item in self.assets:
            svg=validate_svg(SYSTEM/item["path"])
            w,h=item["dimensions"]["width"],item["dimensions"]["height"]
            self.assertEqual(svg.get("viewBox"),f"0 0 {w} {h}")
            self.assertIn("prefers-reduced-motion",svg.find(f".//{SVG}style").text)
            self.assertEqual(item["external_runtime_dependencies"],[])

    def test_pipeline_stages_geometry_and_outcomes(self):
        for theme in ("dark","light"):
            svg=validate_svg(SYSTEM/f"generated/engineering/how-i-ship/{theme}/pipeline.svg")
            stages=[x for x in svg if re.fullmatch(r"stage-\d+",x.get("id",""))]
            self.assertEqual(len(stages),16)
            xs=[]
            for i,(stage,(title,a,b,_,logo)) in enumerate(zip(stages,self.cfg["delivery"]["stages"],strict=True),1):
                self.assertEqual(stage.get("id"),f"stage-{i:02}")
                self.assertEqual(stage.get("data-stage"),title)
                self.assertEqual([x.text for x in stage.findall(SVG+"text")],[f"{i:02}",title,a,b])
                self.assertEqual({x.get("data-face") for x in stage if x.get("data-face")},{"front","top","side"})
                self.assertTrue(any(x.get("data-icon")==logo for x in stage))
                xs.append(float(stage.get("transform").split("(")[1].split()[0]))
            self.assertEqual(xs[:7],sorted(xs[:7]))
            self.assertEqual(xs[7:14],sorted(xs[7:14],reverse=True))
            self.assertLess(xs[14],xs[15])
            self.assertEqual(len(svg.findall(f".//*[@data-integration]")),5)
            for name in ("conveyor","promote","rollback","recovery-path"):
                self.assertIsNotNone(svg.find(f'.//*[@id="{name}"]'))
            style=svg.find(f".//{SVG}style").text
            self.assertIn("offset-path:path",style)
            self.assertIn("60s",style)
            self.assertIn("promotion-on",style)
            self.assertIn("recovery-on",style)
            self.assertTrue(any("no long-lived cloud keys (OIDC)" in (x.text or "") for x in svg.iter(SVG+"text")))

    def test_diagram_and_evidence_counts(self):
        for component,file,prefix,expected in (
            ("how-i-design","architecture","architecture-layer-",5),
            ("how-i-secure","security","defensive-ring-",4),
            ("how-i-innovate","innovation","research-stage-",8),
            ("how-i-make-decisions","decision-framework","factor-",8),
        ):
            svg=validate_svg(SYSTEM/f"generated/engineering/{component}/dark/{file}.svg")
            ids=[el.get("id","") for el in svg.iter()]
            self.assertEqual(sum(i.startswith(prefix) for i in ids),expected)
        data=json.loads((SYSTEM/"data/public/engineering-evidence.json").read_bytes())
        self.assertEqual(len(data["cards"]),8)
        self.assertEqual(len({card["destination"] for card in data["cards"]}),8)
        self.assertTrue(all(card["destination"].encode() in self.scope for card in data["cards"]))

    def test_releases_pagination_and_drafts(self):
        def row(n,draft=False):
            return {"draft":draft,"published_at":"2026-12-06T00:00:00Z","tag_name":str(n),"name":str(n),
                    "html_url":f"https://github.com/example/project/releases/tag/{n}","prerelease":False}
        calls=[]
        def fetch(url,_):
            calls.append(url)
            return [row(n,n==0) for n in range(100)] if url.endswith("page=1") else [row(100)]
        items=releases("example",["project"],{},fetch)
        self.assertEqual(len(calls),2)
        self.assertEqual(len(items),100)
        self.assertNotIn("0",{item["tag"] for item in items})
