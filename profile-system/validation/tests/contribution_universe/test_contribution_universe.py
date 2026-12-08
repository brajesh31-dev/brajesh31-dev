"""E11 regression checks: original asset fidelity, layout, source and SVG integrity."""
from datetime import date,timedelta
import json
from pathlib import Path
import sys
import tempfile
import unittest
SYSTEM=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(SYSTEM))
from generators.sections.contribution_universe import generate as gen,readme
from validation.checks.validate_svg import validate_svg

class ContributionUniverse(unittest.TestCase):
    def test_data(self):
        d=json.loads((SYSTEM/gen.PUBLIC).read_text())
        self.assertEqual(d,gen.derive(json.loads((SYSTEM/"data/public/github-insights.json").read_text())))
        if d["daily"]:
            self.assertEqual(sum(r["count"] for r in d["daily"]),d["total"])
            self.assertEqual(sum(g["count"] for g in gen.group_active(d["daily"])),d["total"])
    def test_layout(self):
        doc=(SYSTEM.parent/"README.md").read_bytes()
        self.assertEqual(doc.count(readme.START),1)
        self.assertEqual(doc.count(readme.END),1)
        block=doc.split(readme.START,1)[1].split(readme.END,1)[0]
        outside=readme.outside_block(doc)
        self.assertEqual(outside,readme.remove_legacy(outside))
        self.assertEqual(readme.replace(doc,block.decode()),doc)
        for original in readme.original_sections():self.assertEqual(block.count(original.encode()),1)
        for left,right in ((b"gitlyy.vercel.app",b"mosaic/dark/visual.svg"),(b"mosaic/dark/visual.svg",b"profile-night-rainbow.svg"),(b"profile-night-rainbow.svg",b"lighthouse/dark/visual.svg"),(b"skyline.svg",b"garden/dark/visual.svg"),(b"garden/dark/visual.svg",b"github-contribution-grid-snake-dark.svg"),(b"pacman-contribution-graph-dark.svg",b"river/dark/visual.svg"),(b"river/dark/visual.svg",b"./profile-system/generated/contribution-universe/space-shooter/game.gif"),(b"minesweeper-contribution-graph-dark.svg",b"fireflies/dark/visual.svg"),(b"fireflies/dark/visual.svg",b"koi/koi.gif")):
            self.assertLess(block.index(left),block.index(right))
        for ref in readme.ORIGINAL_REFS:self.assertNotIn(ref.encode(),outside)
        self.assertEqual(block.count(b'width="50%"'),2)
        self.assertEqual(block.count(b'width="256"'),1)
        self.assertEqual(block.count(b'width="100%"'),14)
        self.assertIn(b'width="50%" /><img src=',block)
        self.assertIn(b'gitlyy.vercel.app/api/contribution?username=brajesh31-dev',block)
        self.assertIn(b'profile-night-rainbow.svg',block)
        self.assertIn(b'profile-season-animate.svg',block)
        self.assertNotIn(b'Neon Contribution Snake',block)
        self.assertNotIn(b'Night Horizon',block)
    def test_assets(self):
        d=json.loads((SYSTEM/gen.PUBLIC).read_text())
        manifest=json.loads((SYSTEM/"ASSET_MANIFEST.json").read_text())
        self.assertEqual(sum(a.get("enhancement")=="E11" for a in manifest["assets"]),12)
        for theme in ("dark","light"):
            arts=dict(gen.cards(d,theme))
            self.assertEqual(tuple(arts),readme.KEYS)
            for key,card in arts.items():
                p=SYSTEM/readme.FOLDER/key/theme/"visual.svg"
                self.assertEqual(card.render().encode(),p.read_bytes())
                self.assertLess(len(p.read_bytes()),240000)
                self.assertTrue(card.css or not d["total"])
                root=validate_svg(p)
                self.assertEqual(root.get("viewBox").split()[:3],["0","0","1040"])
                self.assertIn("prefers-reduced-motion",p.read_text())
    def test_calendar_year_only(self):
        rows=[{"date":"2025-12-31","count":99},{"date":"2026-01-01","count":3},{"date":"2026-01-02","count":2}]
        self.assertEqual(gen.calendar_year_rows(rows),rows[1:])
        d=dict(gen.derive({}),status="current",daily=rows,total=104,activeDays=3)
        for theme in ("dark","light"):
            arts=dict(gen.cards(d,theme))
            for key in ("garden","fireflies"):
                svg=arts[key].render()
                self.assertNotIn("2025-12-31",svg)
                self.assertIn("2026-01-01",svg)
                self.assertIn("5 contributions",svg)
            self.assertIn("2025-12-31",arts["mosaic"].render())
    def test_missing_zero_dense(self):
        missing=gen.derive({})
        self.assertIsNone(missing["total"])
        start=date(2026,1,1)
        dense=[{"date":str(start+timedelta(days=i)),"count":i%19+1} for i in range(365)]
        groups=gen.group_active(dense)
        self.assertLessEqual(len(groups),24)
        self.assertEqual(sum(g["days"] for g in groups),365)
        self.assertEqual(sum(g["count"] for g in groups),sum(r["count"] for r in dense))
        zero=[dict(r,count=0) for r in dense]
        with tempfile.TemporaryDirectory() as tmp:
            for d in (missing,dict(missing,status="current",daily=dense,total=sum(r["count"] for r in dense),activeDays=365),dict(missing,status="current",daily=zero,total=0,activeDays=0)):
                for theme in ("dark","light"):
                    for k,c in gen.cards(d,theme):
                        p=Path(tmp)/"visual.svg";p.write_bytes(c.render().encode());validate_svg(p)
                        self.assertLess(p.stat().st_size,240000)
if __name__=="__main__":unittest.main()
