"""E12 original-only layout and source preservation."""
import json
from pathlib import Path
import sys
import unittest
SYSTEM=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(SYSTEM))
from generators.sections.achievement_milestones import generate as gen
from generators.sections.achievement_milestones.gallery import ORIGINALS,HOLOPIN,BODY

class AchievementMuseum(unittest.TestCase):
    def test_original_gallery(self):
        doc=(SYSTEM.parent/"README.md").read_bytes()
        self.assertEqual(doc.count(gen.START),1)
        self.assertEqual(doc.count(gen.END),1)
        self.assertIn(gen.AFTER+b"\n\n"+gen.START,doc)
        block=doc.split(gen.START,1)[1].split(gen.END,1)[0]
        self.assertEqual(block.strip(),BODY.encode())
        self.assertEqual(len(ORIGINALS),32)
        self.assertEqual(len(set(ORIGINALS)),32)
        for original in ORIGINALS:self.assertEqual(block.count(original.encode()),1)
        self.assertEqual(block.count(HOLOPIN.encode()),1)
        self.assertGreater(block.index(HOLOPIN.encode()),max(block.index(x.encode()) for x in ORIGINALS))
        self.assertNotIn(b"generated/achievement-milestones",block)
        self.assertEqual(gen.replace(doc),doc)
    def test_migration_and_scope(self):
        prefix=b"unchanged\n"+gen.AFTER
        suffix=b"\n\nOther content\n\n"
        old=prefix+suffix+gen.START+b"\n\n"+gen.HEADING+b"\n\nold mixed badges\n\n"+gen.END+b"\n\n"+gen.LEGACY_ANCHOR+b"\n"
        expected=prefix+suffix+gen.LEGACY_ANCHOR+b"\n"
        self.assertEqual(gen.outside_block(old),expected)
        self.assertEqual(gen.outside_block(gen.replace(old)),expected)
    def test_inventory(self):
        self.assertEqual(json.loads((SYSTEM/gen.PUBLIC).read_text()),gen.inventory())
        manifest=json.loads((SYSTEM/"ASSET_MANIFEST.json").read_text())
        self.assertFalse(any(a["path"].startswith(gen.FOLDER+"/") for a in manifest["assets"]))
if __name__=="__main__":unittest.main()
