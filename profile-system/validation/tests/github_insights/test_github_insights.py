"""E10 data and migration regression tests."""
import copy
import json
import sys
import tempfile
import unittest
from pathlib import Path
SYSTEM=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(SYSTEM))
from generators.sections.github_insights import readme,generate as gen
from generators.analytics import github_insights as src
from validation.checks.validate_svg import validate_svg

class Insights(unittest.TestCase):
    def test_health(self):
        self.assertEqual(src.tree_checks(["README.md","LICENSE",".github/workflows/ci.yml","src/tests/test_main.py","SECURITY.md"]),[True]*5)
        self.assertEqual(src.tree_checks(["src/main.py"]),[False]*5)
    def test_external_zero_and_found(self):
        empty=lambda url,headers:{"total_count":0,"incomplete_results":False,"items":[]}
        r=src.external("example",None,empty)
        self.assertEqual(r["repositoryCount"],0)
        self.assertEqual(set(r["counts"].values()),{0})
        def fake(url,headers):
            return {"total_count":1,"incomplete_results":False,"items":[{"id":1,"repository_url":"https://api.github.com/repos/other/project","html_url":"https://github.com/other/project/pull/1","updated_at":"2026-12-01T00:00:00Z"}]}
        r=src.external("example",None,fake)
        self.assertEqual(r["repositoryCount"],1)
        self.assertEqual(r["counts"]["mergedPRs"],1)
        with self.assertRaises(src.SourceError):
            src.external("example",None,lambda u,h:{"total_count":0,"incomplete_results":True,"items":[]})
    def test_render_and_scope(self):
        doc=(SYSTEM.parent/"README.md").read_bytes()
        self.assertEqual(doc.count(readme.START),1);self.assertEqual(doc.count(readme.END),1)
        block=doc.split(readme.START,1)[1].split(readme.END,1)[0]
        self.assertNotIn(b"health-matrix",block)
        self.assertNotIn(b"Every repository. Every check.",block)
        self.assertNotIn(b"<table",block)
        self.assertNotIn(b"Classic GitHub Statistics",block)
        for left,right in ((b"Original GitHub Streak",b"overview/dark/visual.svg"),(b"overview/dark/visual.svg",b"Original GitHub Summary Stats"),(b"Original GitHub Summary Stats",b"summary/dark/visual.svg"),(b"summary/dark/visual.svg",b"Original Octocat Activity GIF"),(b"Original Contribution Activity",b"chronicle/dark/visual.svg"),(b"workflows/dark/visual.svg",b"Original GitHub Trophies"),(b"Original GitHub Trophies",b"milestones/dark/visual.svg")):
            self.assertLess(block.index(left),block.index(right))
        self.assertEqual(block.count(b'width="50%"'),12)
        self.assertEqual(block.count(b'width="40%"'),0)
        self.assertEqual(block.count(b'width="48%"'),2)
        paired=[row for row in block.splitlines() if b"Original Octocat Activity GIF" in row]
        self.assertEqual(len(paired),1)
        self.assertEqual(paired[0].count(b"<img "),2)
        self.assertLess(paired[0].index(b"Original Octocat Activity GIF"),paired[0].index(b"activity-field-guide/dark/visual.svg"))
        self.assertIn(b"activity-field-guide/light/visual.svg",paired[0])
        self.assertEqual(block.count(b'width="60%"'),0)
        self.assertNotIn(b"assets/productive-time.svg",block)
        self.assertNotIn(b"awesome-fallback/dark/visual.svg",block)
        self.assertNotIn(b"github-insights/productive-time/dark/visual.svg",block)
        self.assertEqual(block.count(b'width="100%"'),12)
        self.assertEqual(readme.replace(doc,block.decode()),doc)
        self.assertEqual(readme.remove_legacy(readme.outside_block(doc)),readme.outside_block(doc))
        for i,(url,_) in enumerate(readme.ORIGINALS):
            if i in (3,5):self.assertNotIn(url.replace("&","&amp;").encode(),block)
            else:self.assertIn(url.replace("&","&amp;").encode(),block)
        data=json.loads((SYSTEM/gen.PUBLIC).read_text())
        manifest=json.loads((SYSTEM/"ASSET_MANIFEST.json").read_text())
        self.assertEqual(sum(a.get("enhancement")=="E10" for a in manifest["assets"]),44)
        for theme in ("dark","light"):
            arts=dict(gen.cards(data,theme))
            self.assertEqual(tuple(arts),readme.KEYS+("awesome-fallback",))
            for key,card in arts.items():
                path=SYSTEM/readme.FOLDER/key/theme/"visual.svg"
                validate_svg(path)
                self.assertEqual(path.read_bytes(),card.render().encode())
                self.assertLess(len(path.read_bytes()),240000)
            for left,right in (("overview","rhythm"),("summary","productive-time"),("breakdown","monthly"),("contribution-dna","fingerprint"),("growth","freshness")):
                self.assertEqual((arts[left].w,arts[left].h),(arts[right].w,arts[right].h))
        self.assertNotIn("health-matrix",readme.KEYS)
    def test_missing_sources(self):
        d=json.loads((SYSTEM/gen.PUBLIC).read_text())
        d["header"]={};d["engineering"]={};d["clock"]={};d["supplemental"]={};d["repositories"]=[]
        with tempfile.TemporaryDirectory() as tmp:
            for theme in ("dark","light"):
                for key,c in gen.cards(d,theme):
                    p=Path(tmp)/"visual.svg";p.write_bytes(c.render().encode());validate_svg(p)
if __name__=="__main__":unittest.main()
