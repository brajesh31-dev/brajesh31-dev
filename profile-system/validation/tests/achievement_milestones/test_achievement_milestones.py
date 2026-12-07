"""E12 mixed gallery: exact original inventory and all 30 measured badges."""
import json
from pathlib import Path
import re
import sys
import tempfile
import unittest
SYSTEM=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(SYSTEM))
from generators.sections.achievement_milestones import generate as gen
from generators.sections.achievement_milestones.gallery import ORIGINALS,GROUPS,interleave
from validation.checks.validate_svg import validate_svg
class AchievementMilestones(unittest.TestCase):
    def test_data(self):
        d=json.loads((SYSTEM/gen.PUBLIC).read_text())
        self.assertEqual(d,gen.derive(json.loads((SYSTEM/"data/public/github-insights.json").read_text())))
        self.assertEqual(len(d["badges"]),30)
        self.assertEqual(set(gen.KEYS),set(gen.ICONS))
        for b in d["badges"]:
            self.assertEqual(b["level"],max((n for n in b["thresholds"] if b["value"] is not None and b["value"]>=n),default=None))
        self.assertTrue(all(b["level"] is None and b["value"] is None for b in gen.derive({})["badges"]))
    def test_gallery(self):
        doc=(SYSTEM.parent/"README.md").read_bytes()
        self.assertEqual(doc.count(gen.START),1);self.assertEqual(doc.count(gen.END),1)
        outside=gen.outside_block(doc)
        block=doc.split(gen.START,1)[1].split(gen.END,1)[0]
        self.assertNotIn(gen.HEADING,outside)
        self.assertEqual(len(re.findall(rb'<a href="https://github.com/brajesh31-dev"><img\b',block)),32)
        for original in ORIGINALS:self.assertEqual(block.count(original.encode()),1)
        self.assertIn(b"https://holopin.me/brajesh31",block)
        self.assertEqual(gen.replace(outside,block.decode().strip()),doc)
        self.assertEqual(block.count(b'width="15%"'),62)
        self.assertEqual(sorted(i for _,ids,_ in GROUPS for i in ids),list(range(32)))
        self.assertEqual(sorted(k for _,_,keys in GROUPS for k in keys),sorted(gen.KEYS))
        for _,ids,keys in GROUPS:
            seq=interleave(ids,keys)
            for start in range(0,len(seq),6):
                row=seq[start:start+6]
                if len(row)>1:self.assertEqual({k for k,_ in row},{"original","dynamic"})
        for key in gen.KEYS:
            self.assertEqual(block.count(f'/{key}/light/visual.svg'.encode()),1)
    def test_assets(self):
        d=json.loads((SYSTEM/gen.PUBLIC).read_text())
        manifest=json.loads((SYSTEM/"ASSET_MANIFEST.json").read_text())
        self.assertEqual(sum(a.get("enhancement")=="E12" for a in manifest["assets"]),60)
        for theme in ("dark","light"):
            for key,card in gen.cards(d,theme):
                p=SYSTEM/gen.FOLDER/key/theme/"visual.svg";root=validate_svg(p)
                self.assertEqual(root.get("viewBox"),"0 0 160 160")
                self.assertEqual(p.read_bytes(),card.render().encode())
                self.assertIn("prefers-reduced-motion",p.read_text())
        with tempfile.TemporaryDirectory() as tmp:
            for theme in ("dark","light"):
                for key,card in gen.cards(gen.derive({}),theme):
                    p=Path(tmp)/"visual.svg";p.write_bytes(card.render().encode());validate_svg(p)
if __name__=="__main__":unittest.main()
