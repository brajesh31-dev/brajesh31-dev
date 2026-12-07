"""E12 milestone provenance, original gallery preservation, and bounded generation."""
import json
from pathlib import Path
import re
import sys
import tempfile
import unittest
SYSTEM=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(SYSTEM))
from generators.sections.achievement_milestones import generate as gen
from validation.checks.validate_svg import validate_svg
class AchievementMilestones(unittest.TestCase):
    def test_data(self):
        d=json.loads((SYSTEM/gen.PUBLIC).read_text())
        self.assertEqual(d,gen.derive(json.loads((SYSTEM/"data/public/github-insights.json").read_text())))
        self.assertEqual(len(d["badges"]),14)
        for b in d["badges"]:
            self.assertEqual(b["level"],max((n for n in b["thresholds"] if b["value"] is not None and b["value"]>=n),default=None))
        self.assertTrue(all(b["level"] is None and b["value"] is None for b in gen.derive({})["badges"]))
    def test_gallery(self):
        doc=(SYSTEM.parent/"README.md").read_bytes()
        self.assertEqual(doc.count(gen.START),1);self.assertEqual(doc.count(gen.END),1)
        original=gen.outside_block(doc)
        gallery=original.split("## 🏛️ Achievement Museum".encode(),1)[1].split(gen.ANCHOR,1)[0]
        self.assertEqual(len(re.findall(rb'<a href="https://github.com/brajesh31-dev"><img\b',gallery)),32)
        self.assertIn(b"https://holopin.me/brajesh31",gallery)
        block=doc.split(gen.START,1)[1].split(gen.END,1)[0]
        self.assertEqual(gen.replace(original,block.decode().strip()),doc)
        self.assertEqual(block.count(b'width="100%"'),2)
    def test_assets(self):
        d=json.loads((SYSTEM/gen.PUBLIC).read_text())
        manifest=json.loads((SYSTEM/"ASSET_MANIFEST.json").read_text())
        self.assertEqual(sum(a.get("enhancement")=="E12" for a in manifest["assets"]),4)
        for theme in ("dark","light"):
            for key,card in gen.cards(d,theme):
                p=SYSTEM/gen.FOLDER/key/theme/"visual.svg";validate_svg(p)
                self.assertEqual(p.read_bytes(),card.render().encode())
                self.assertIn("prefers-reduced-motion",p.read_text())
        with tempfile.TemporaryDirectory() as tmp:
            for theme in ("dark","light"):
                for key,card in gen.cards(gen.derive({}),theme):
                    p=Path(tmp)/"visual.svg";p.write_bytes(card.render().encode());validate_svg(p)
if __name__=="__main__":unittest.main()
