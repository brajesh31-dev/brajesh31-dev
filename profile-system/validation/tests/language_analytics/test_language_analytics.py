"""E09 reference geometry, dynamic data, SVG and migration regression tests."""
import copy
import json
from pathlib import Path
import sys
import tempfile
import unittest

SYSTEM=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(SYSTEM))
from generators.sections.language_analytics import generate as gen, readme
from validation.checks.validate_svg import validate_svg

def snapshot(n=13):
    rows=[]
    for i in range(n):
        rows.append({"id":i+1,"name":f"Project-{i}","url":f"https://github.com/brajesh31-dev/Project-{i}","visibility":"public","archived":False,"disabled":False,"fork":False,"language":"Python" if i%2 else "Rust","languages":{"Python":i+1,"Rust":2*i+1,f"Language {i%12}":5},"createdAt":f"2026-01-{1+i%28:02d}T00:00:00+00:00","pushedAt":"2026-12-01T00:00:00+00:00"})
    return {"username":"brajesh31-dev","generatedAt":"2026-12-01T00:00:00+00:00","publicRepositoryCount":len(rows),"repositories":rows}

class TestLanguageAnalytics(unittest.TestCase):
    def test_latest_and_all_inventory(self):
        d=gen.derive(snapshot())
        self.assertEqual(d["repositoryCount"],13)
        self.assertEqual(len(d["latestRepositoryIds"]),10)
        self.assertEqual(d["latestRepositoryIds"][0],13)
        self.assertEqual(sum(d["primaryLanguages"].values()),13)
        self.assertEqual(sum(d["languages"].values()),d["totalBytes"])
        self.assertIn("Language 11",d["languages"])
        self.assertIn("Other",[g["group"] for g in d["coverage"]])

    def test_new_rename_delete_and_visibility(self):
        s=snapshot()
        new=copy.deepcopy(s["repositories"][0]);new.update(id=99,name="Latest Ruby",createdAt="2026-12-02T00:00:00Z",language="Ruby",languages={"Ruby":123})
        s["repositories"].append(new);s["publicRepositoryCount"]+=1
        d=gen.derive(s);self.assertEqual(d["latestRepositoryIds"][0],99);self.assertEqual(d["languages"]["Ruby"],123)
        new["name"]="Renamed";self.assertEqual(gen.derive(s)["repositories"][0]["name"],"Renamed")
        new["visibility"]="private";self.assertNotIn(99,gen.derive(s)["latestRepositoryIds"])
        s["repositories"].pop();s["publicRepositoryCount"]-=1;self.assertNotIn("Ruby",gen.derive(s)["languages"])

    def test_empty_large_and_new_languages(self):
        for n in (0,1,13,100,501):
            d=gen.derive(snapshot(n))
            self.assertEqual(d["repositoryCount"],n)
            for theme in ("dark","light"):
                arts=dict(gen.cards(d,theme,{}))
                self.assertEqual(tuple(arts),readme.KEYS)
                with tempfile.TemporaryDirectory() as tmp:
                    for card in arts.values():
                        path=Path(tmp)/"visual.svg";path.write_text(card.render(),encoding="utf-8");validate_svg(path)
                        self.assertIn("@media(prefers-reduced-motion:reduce)",card.render())
                        self.assertLess(len(path.read_bytes()),240000)

    def test_bad_inventory(self):
        s=snapshot();s["publicRepositoryCount"]+=1
        with self.assertRaises(ValueError):gen.derive(s)
        s=snapshot();s["repositories"][0]["languages"]["Python"]=-1
        with self.assertRaises(ValueError):gen.derive(s)

    def test_published_geometry_and_readme(self):
        document=(SYSTEM.parent/"README.md").read_bytes()
        self.assertEqual(document.count(readme.START),1)
        self.assertEqual(document.count(readme.END),1)
        block=document.split(readme.START,1)[1].split(readme.END,1)[0]
        self.assertEqual(block.count(b"<picture>"),7)
        self.assertEqual(block.count(b'width="50%"'),6)
        self.assertEqual(block.count(b'width="100%"'),3)
        self.assertNotIn(b"<table",block)
        for url,_ in readme.ORIGINAL_LANGUAGE_CARDS:
            self.assertEqual(block.count(url.replace("&","&amp;").encode()),1)
        self.assertLess(block.index(b"language-spectrum/dark/visual.svg"),block.index(b"api/top-langs/"))
        self.assertLess(block.index(b"api/top-langs/"),block.index(b"language-timeline/dark/visual.svg"))
        rows=[line for line in block.splitlines() if line.count(b"<picture>")==2]
        self.assertEqual(len(rows),2)
        self.assertTrue(all(row.count(b'width="50%"')==2 and b"</a><a " in row for row in rows))
        self.assertEqual(readme.remove_legacy(readme.outside_block(document)),readme.outside_block(document))
        self.assertEqual(document.count(b"assets/pixel-world.svg"),1)
        for key in readme.KEYS:
            for theme in ("dark","light"):
                validate_svg(SYSTEM/readme.FOLDER/key/theme/"visual.svg")
        self.assertEqual(readme.replace(document,block.decode()),document)
        manifest=json.loads((SYSTEM/"ASSET_MANIFEST.json").read_text())
        self.assertEqual(sum(a.get("enhancement")=="E09" for a in manifest["assets"]),14)
        for theme in ("dark","light"):
            for left,right in ((readme.KEYS[0],readme.KEYS[1]),(readme.KEYS[2],readme.KEYS[3])):
                roots=[validate_svg(SYSTEM/readme.FOLDER/key/theme/"visual.svg") for key in (left,right)]
                self.assertEqual(roots[0].get("viewBox"),roots[1].get("viewBox"))
                self.assertEqual(roots[0].get("viewBox").split()[2],"520")
        d=json.loads((SYSTEM/gen.PUBLIC).read_text())
        self.assertEqual(d["latestRepositoryIds"],[r["id"] for r in d["repositories"][:10]])

if __name__=="__main__":unittest.main()
