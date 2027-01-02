"""Regression checks for E07's public data, eligibility and generated assets."""
import json
from pathlib import Path
import re
import sys
import unittest

SYSTEM = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(SYSTEM))
from generators.sections.project_universe.generate import (
    AFTER, COMPONENTS, END, START, readme, replace,
)
from generators.analytics.header_sources import SourceError
from generators.analytics.project_universe import collect, selections
from generators.sections.project_universe.canvas import Canvas, linguist_colors, luminance, rgb
from generators.sections.project_universe import galaxy, map as project_map, solar, metro
from validation.checks.validate_svg import validate_svg

USERNAME = "brajesh31-dev"
LIMITS = dict(constellation=4, launch=6, galaxy=10, metro=10, map=10, moons=10, comets=3)


def repo(i, **changes):
    return {"id": i, "owner": {"login": USERNAME}, "name": f"repo-{i}", "private": False,
            "created_at": "2025-01-01T00:00:00Z", "updated_at": "2025-01-02T00:00:00Z",
            "pushed_at": "2025-01-02T00:00:00Z", "default_branch": "main",
            "language": "New Language", "stargazers_count": i, "forks_count": 0,
            "archived": False, "fork": False, "disabled": False, **changes}


def provider(batches, public, byte_data=None):
    calls = []
    def fetch(url, headers):
        calls.append(url)
        if url.endswith("/languages"):
            return byte_data or {"New Language": 31, "Zig": 7}
        if "per_page" in url:
            return batches[int(url.rsplit("=", 1)[1]) - 1]
        return {"login": USERNAME, "name": "Brajesh Kumar", "avatar_url": "https://avatars.githubusercontent.com/u/42",
                "public_repos": public}
    return fetch, calls


class ProjectUniverseTests(unittest.TestCase):
    def test_pagination_and_unrestricted_language_bytes(self):
        batches = [[repo(i) for i in range(start, start+100)] for start in range(1, 501, 100)] + [[repo(501)]]
        fetch, calls = provider(batches, 501)
        data = collect(USERNAME, {}, fetch)
        self.assertEqual(sum("per_page" in url for url in calls), 6)
        selected = selections(data, LIMITS)
        self.assertEqual([r["id"] for r in selected["constellation"]], [501, 500, 499, 498])
        self.assertEqual(dict(selected["languages"]), {"New Language": 15531, "Zig": 3507})

    def test_add_delete_rename_visibility_and_incremental_refresh(self):
        fetch, _ = provider([[repo(1), repo(2), repo(3)]], 3)
        first = collect(USERNAME, {}, fetch)
        fetch, calls = provider([[repo(2, name="renamed"), repo(3, private=True),
                                  repo(4, language="Unseen", pushed_at="2025-01-08T00:00:00Z"),
                                  repo(5, archived=True)]], 3, {"Unseen": 43})
        second = collect(USERNAME, first, fetch)
        self.assertEqual([r["id"] for r in second["repositories"]], [2, 4, 5])
        self.assertEqual(second["repositories"][0]["url"], f"https://github.com/{USERNAME}/renamed")
        self.assertFalse(any("/renamed/languages" in url for url in calls))
        selected = selections(second, LIMITS)
        self.assertEqual([r["id"] for r in selected["galaxy"]], [4, 2])
        self.assertEqual(selected["comets"][0]["id"], 4)
        self.assertEqual(dict(selected["languages"])["Unseen"], 43)

    def test_partial_listing_cannot_replace_complete_snapshot(self):
        fetch, _ = provider([[repo(1)]], 2)
        with self.assertRaisesRegex(SourceError, "repository_count_mismatch"):
            collect(USERNAME, {}, fetch)

    def test_empty_and_single_repository_with_missing_optional_metadata(self):
        empty, _ = provider([[]], 0)
        self.assertEqual(selections(collect(USERNAME, {}, empty), LIMITS)["constellation"], [])
        single, _ = provider([[repo(1, language=None, description=None, pushed_at=None)]], 1)

        def without_avatar(url, headers):
            response = single(url, headers)
            if url.endswith("/users/" + USERNAME):
                del response["avatar_url"]
            return response

        snapshot = collect(USERNAME, {}, without_avatar)
        self.assertIsNone(snapshot["avatarUrl"])
        self.assertEqual(snapshot["repositories"][0]["description"], "")
        self.assertIsNone(snapshot["repositories"][0]["language"])
        self.assertEqual(len(selections(snapshot, LIMITS)["launch"]), 1)
        self.assertEqual(selections(snapshot, LIMITS)["comets"], [])

    def test_duplicate_and_malformed_pages_fail_without_partial_output(self):
        for batch, reason in (([repo(1), repo(1)], "unstable_repository_listing"),
                              ({}, "unexpected_schema")):
            fetch, _ = provider([batch], 2)
            with self.assertRaisesRegex(SourceError, reason):
                collect(USERNAME, {}, fetch)
        for reason in ("network", "rate_limited"):
            def unavailable(url, headers):
                raise SourceError(reason)

            with self.assertRaisesRegex(SourceError, reason):
                collect(USERNAME, {}, unavailable)

    def test_all_language_names_flow_into_mapping_and_inventory(self):
        languages = ("R", "Ruby", "Rust", "Kotlin", "Swift", "Zig", "New Language")
        items = [repo(i, language=name) for i, name in enumerate(languages, 1)]
        items.append(repo(99, fork=True))
        fetch, _ = provider([items], len(items), dict.fromkeys(languages, 42))
        selected = selections(collect(USERNAME, {}, fetch), LIMITS)
        self.assertEqual(set(dict(selected["languages"])), set(languages))
        for view in ("galaxy", "metro"):
            self.assertEqual({r["language"] for r in selected[view]}, set(languages))

    def test_readme_generation_preserves_the_protected_prefix_and_suffix(self):
        base = b"Protected bytes\n" + AFTER + b"\n\n## Unrelated section\n"
        expected = replace(base, "First version")
        updated = replace(expected, "Second version")
        self.assertEqual(updated.split(START)[0], base.split(AFTER)[0] + AFTER + b"\n\n")
        self.assertEqual(updated.split(END)[1], b"\n\n## Unrelated section\n")
        current = (SYSTEM.parent / "README.md").read_bytes()
        snapshot = json.loads((SYSTEM / "data/public/project-universe.json").read_bytes())
        actual_limits=json.loads((SYSTEM / "config/layout/project-universe/limits.json").read_bytes())
        self.assertEqual(current, replace(current, readme(selections(snapshot, actual_limits))))
        for name in ("developer-dna", "github-network", "developer-activity-timeline"):
            self.assertNotIn(f"assets/{name}.svg".encode(), current)
            self.assertTrue((SYSTEM.parent / f"assets/{name}.svg").is_file())

    def test_readme_contains_only_heading_and_seven_independent_pictures(self):
        current = (SYSTEM.parent / "README.md").read_bytes()
        self.assertEqual((current.count(START), current.count(END)), (1, 1))
        prefix, section = current.split(START)
        section, suffix = section.split(END)
        lines = section.decode().strip().split("\n\n")
        self.assertEqual(lines[0], "## 🌌 My Project Universe")
        self.assertEqual(len(lines), 11)
        self.assertIn("assets/developer-world/universe-button.svg", lines[1])
        self.assertEqual(current.count(b"assets/developer-world/universe-button.svg"), 1)
        self.assertIn("generated/about/developer-mixtape/dark/mixtape.svg", lines[2])
        self.assertIn("generated/about/decorations/signal-divider/dark/divider.svg", lines[3])
        self.assertEqual(current.count(b"generated/about/developer-mixtape/dark/mixtape.svg"), 2)  # srcset and fallback src
        for key, line in zip(COMPONENTS, lines[4:], strict=True):
            self.assertIsNotNone(re.fullmatch(r'<p align="center">(?:<a href="[^"]+">)?<picture>.+</picture>(?:</a>)?</p>', line))
            for theme in ("dark", "light"):
                self.assertIn(f'project-universe/{key}/{theme}/visual.svg', line)
            self.assertEqual(line.count("project-universe.md#"), int(key != "divider"))
        replaced = replace(current, "E07 verification sentinel")
        self.assertEqual(replaced.split(START)[0], prefix)
        self.assertEqual(replaced.split(END)[1], suffix)

    def test_all_themed_assets_are_safe_and_include_reduced_motion(self):
        for key in COMPONENTS:
            for theme in ("dark", "light"):
                with self.subTest(key=key, theme=theme):
                    path = SYSTEM / f"generated/project-universe/{key}/{theme}/visual.svg"
                    validate_svg(path)
                    content = path.read_bytes()
                    self.assertIn(b"prefers-reduced-motion", content)
                    self.assertIn(b"@keyframes", content)
                    self.assertLess(len(content), 1000000 if key in ("map", "metro") else 140000)

    def test_language_colors_remain_legible(self):
        known = linguist_colors()
        self.assertEqual(known["javascript"], "#f1e05a")
        self.assertEqual(known["python"], "#3572a5")
        self.assertIn("c++", known)
        self.assertIn("c#", known)
        for theme in ("dark", "light"):
            canvas = Canvas("solar", theme, "", 640, {})
            languages = list(known) + [f"Unseen {idx}" for idx in range(256)]
            for language in languages:
                level = luminance(rgb(canvas.color(language)))
                for bg in (luminance(rgb(canvas.bg)), luminance(rgb(canvas.surface))):
                    contrast = (max(bg, level) + .05) / (min(bg, level) + .05)
                    self.assertGreaterEqual(contrast, 4.5, (language, theme))
            canvas.badge(0, 0, "C++", 20)
            self.assertIn("C++", "".join(canvas.parts))

    def test_timestamp_normalization_and_typical_inventory_sizes(self):
        for count in (0, 1, 4, 6, 10, 38):
            fetch, _ = provider([[repo(i, created_at="2025-01-01T05:30:00+05:30") for i in range(count)]], count)
            value = collect(USERNAME, {}, fetch)
            self.assertTrue(all(r["createdAt"] == "2025-01-01T00:00:00+00:00" for r in value["repositories"]))
            self.assertEqual(len(selections(value, LIMITS)["map"]), min(count, 10))
        fetch, _ = provider([[repo(1, created_at="unparseable")]], 1)
        with self.assertRaisesRegex(SourceError, "invalid_repository_timestamp"):
            collect(USERNAME, {}, fetch)

    def test_extended_solar_inventory_and_map_topics(self):
        languages = [(f"Unseen Language {idx}", 200+idx) for idx in range(48)]
        data = {"languages": languages, "moons": [], "comets": []}
        c = Canvas("solar", "dark", "", solar.height(data), {})
        solar.draw(c, {"username":USERNAME}, data)
        art = c.image("Expanded language inventory")
        self.assertEqual(art.count(b'class="signal"'), len(languages))
        self.assertLess(len(art), 140000)
        self.assertEqual(project_map.meaningful_topics(["Brajesh-Kumar", "portfolio", "Computer Vision"]),
                         {"computer-vision"})
        items = [{"id": idx, "language": "C++", "name": "repository-name-"*6, "topics": ["vision"]}
                 for idx in range(10)]
        self.assertEqual(len(set(project_map.occupy(items))), 10)

    def test_unchanged_snapshot_does_not_advance_publication_metadata(self):
        fetch, _ = provider([[repo(1)]], 1)
        initial = collect(USERNAME, {}, fetch)
        initial["lastSuccessfulRefresh"] = "2025-01-01T00:00:00+00:00"
        self.assertEqual(collect(USERNAME, initial, fetch), initial)

    def test_reference_canvas_and_ordered_galaxy_labels(self):
        expected = {"constellation": 460, "launch": 350, "galaxy": 490, "divider": 30}
        for key,height in expected.items():
            for theme in ("dark","light"):
                path=SYSTEM/f"generated/project-universe/{key}/{theme}/visual.svg"
                self.assertEqual(validate_svg(path).get("viewBox"),f"0 0 1040 {height}")
        snapshot=json.loads((SYSTEM / "data/public/project-universe.json").read_bytes())
        actual_limits=json.loads((SYSTEM / "config/layout/project-universe/limits.json").read_bytes())
        selection=selections(snapshot,actual_limits)
        for key,module in (("metro",metro),("map",project_map)):
            for theme in ("dark","light"):
                path=SYSTEM/f"generated/project-universe/{key}/{theme}/visual.svg"
                self.assertEqual(validate_svg(path).get("viewBox"),f"0 0 1040 {module.height(selection)}")
        objects=[(dict(name=f"project-{i}-with-a-long-name",stars=10000), "#444444",
                  89+i*8, i*.68) for i in range(10)]
        offsets=galaxy.label_positions(objects)
        for frame in range(galaxy.FRAMES+1):
            phase=frame*6.283185307179586/galaxy.FRAMES
            rows=sorted(galaxy.arm_position(angle,radius,phase)[1]+offsets[i][frame][1]
                        for i,(_,_,radius,angle) in enumerate(objects))
            self.assertTrue(all(b-a>=18.99 for a,b in zip(rows,rows[1:])))

    def test_full_map_and_expanded_metro_inventory(self):
        configs={**LIMITS,"metro":80,"map":"all"}
        fetch, _ = provider([[repo(i) for i in range(start,start+100)] for start in range(1,501,100)]+[[repo(501)]],501)
        snapshot=collect(USERNAME,{},fetch)
        selected=selections(snapshot,configs)
        self.assertEqual(len(selected["map"]),501)
        self.assertEqual(len(selected["metro"]),80)
        for theme in ("dark","light"):
            for key,mod,marker,count in (("map",project_map,b'data-map-node=',20),("metro",metro,b'data-station="true"',80)):
                chart=Canvas(key,theme,"",mod.height(selected),{})
                mod.draw(chart,snapshot,selected)
                art=chart.image("Expanded public inventory")
                self.assertEqual(art.count(marker),count)
                self.assertLess(len(art),1000000)
                self.assertIn(b"prefers-reduced-motion",art)
                import tempfile
                with tempfile.TemporaryDirectory() as folder:
                    path=Path(folder)/"visual.svg"
                    path.write_bytes(art)
                    validate_svg(path)

    def test_published_single_network_is_language_diverse_and_real(self):
        snapshot=json.loads((SYSTEM / "data/public/project-universe.json").read_bytes())
        limits=json.loads((SYSTEM / "config/layout/project-universe/limits.json").read_bytes())
        selected=selections(snapshot,limits)
        self.assertGreater(len(selected["map"]),10)
        expected=project_map.featured(selected["map"])
        self.assertEqual(len(expected),min(20,len(selected["map"])))
        self.assertEqual(len({r["id"] for r in expected}),len(expected))
        self.assertTrue({r["id"] for r in expected}<={r["id"] for r in selected["map"]})
        ranked=sorted(selected["map"],key=lambda r:(r["stars"],r["createdAt"],r["id"]),reverse=True)
        self.assertEqual(expected[:6],[r for r in ranked if r["stars"]>0][:6])
        languages={r["language"] for r in selected["map"] if r["language"]}
        if len(languages)<=len(expected)-6:
            self.assertEqual({r["language"] for r in expected if r["language"]},languages)
        self.assertEqual(len(set(project_map.FEATURE_SLOTS)),20)
        for theme in ("dark","light"):
            root=validate_svg(SYSTEM/f"generated/project-universe/map/{theme}/visual.svg")
            feature=[g for g in root.iter() if g.get("data-featured-repo") is not None]
            full=[g for g in root.iter() if g.get("data-map-node") is not None]
            self.assertEqual(feature,full)
            self.assertEqual([int(g.get("data-featured-repo")) for g in feature],[r["id"] for r in expected])
            self.assertEqual([int(g.get("data-map-node")) for g in full],list(range(len(expected))))
            self.assertEqual(root.get("viewBox"),"0 0 1040 766")
            self.assertEqual(sum(g.get("id","").startswith("avatar-mask-") for g in root.iter()),1)
            for g,repo in zip(full,expected,strict=True):
                label=g.find("{http://www.w3.org/2000/svg}title").text
                self.assertEqual(label,f'{repo["name"]} · {repo["language"] or "Unclassified"} · {repo["stars"]:,} stars')
        self.assertLess(project_map.featured_radius(0),project_map.featured_radius(1))
        self.assertLessEqual(project_map.featured_radius(1),project_map.featured_radius(10))

    def test_dense_map_and_missing_byte_planets_render_without_dummies(self):
        items=[dict(id=i, name="repo-with-long-name-"*4+str(i), language="Future Language",
                    stars=100000, topics=["technology"]) for i in range(10)]
        chart=Canvas("map","dark","",650,{})
        project_map.draw(chart,{},{"map":items})
        self.assertLess(len(chart.image("Dense reference map")),140000)
        unknown={"languages":[],"moons":items,"comets":[]}
        self.assertEqual(solar.inventory(unknown),[("Future Language",None)])
        band, _=next(solar.regions(unknown))
        self.assertIsNone(band[0][1])
        self.assertEqual(len(band[0][-1]),10)

