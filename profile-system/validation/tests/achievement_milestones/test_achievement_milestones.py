"""E12 original-only layout and source preservation."""
import json
from pathlib import Path
import sys
import unittest
SYSTEM=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(SYSTEM))
from generators.sections.achievement_milestones import generate as gen
from generators.sections.achievement_milestones.gallery import BADGES,HOLOPIN,render,rendered_source,available
from generators.sections.achievement_milestones.import_images import verify_png
from urllib.parse import unquote

class AchievementMuseum(unittest.TestCase):
    def test_original_gallery(self):
        doc=(SYSTEM.parent/"README.md").read_bytes()
        self.assertEqual(doc.count(gen.START),1)
        self.assertEqual(doc.count(gen.END),1)
        self.assertIn(gen.AFTER+b"\n\n"+gen.START,doc)
        block=doc.split(gen.START,1)[1].split(gen.END,1)[0]
        self.assertEqual(block.strip(),render(SYSTEM.parent).encode())
        self.assertEqual(len(BADGES),32)
        self.assertEqual(len({b['source'] for b in BADGES}),32)
        self.assertNotIn(b'<table',block)
        for badge in BADGES:
            source=rendered_source(SYSTEM.parent,badge)
            self.assertEqual(block.count(('src="'+source+'"').encode()),1)
            if available(SYSTEM.parent,badge) and badge['source'].startswith('https://'):
                verify_png((SYSTEM.parent/unquote(badge['local'])).read_bytes())
        self.assertEqual(block.count(HOLOPIN.encode()),1)
        self.assertGreater(block.index(HOLOPIN.encode()),max(block.index(('src="'+rendered_source(SYSTEM.parent,b)+'"').encode()) for b in BADGES))
        self.assertNotIn(b"generated/achievement-milestones",block)
        self.assertEqual(gen.replace(doc),doc)
        self.assertEqual(doc.count(b"https://getaiatlas.com/api/badge/brajesh31-dev"),1)
        expertise=doc.split(b"<!-- PROFILE-SYSTEM:TECHNICAL-EXPERTISE-E13:START -->",1)[1].split(b"<!-- PROFILE-SYSTEM:TECHNICAL-EXPERTISE-E13:END -->",1)[0]
        atlas=expertise.index(b"https://getaiatlas.com/api/badge/brajesh31-dev")
        self.assertLess(expertise.index(b"#### Generative AI, LLMs & agents"),atlas)
        self.assertLess(expertise.index(b"premium/cloud.svg"),atlas)
        self.assertLess(expertise.index(b"premium/emerging.svg"),atlas)
        self.assertLess(expertise.index(b"premium/ai-atlas.svg"),atlas)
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
