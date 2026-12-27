import json
import re
import subprocess
import sys
import tempfile
import unittest
from datetime import date
from html import unescape
from pathlib import Path
from unittest.mock import patch
from xml.etree import ElementTree as ET

SYSTEM = Path(__file__).resolve().parents[3]
SECTION = SYSTEM / "generators/sections/header"
sys.path[:0] = [str(SYSTEM), str(SECTION)]

import runpy
header = runpy.run_path(str(SECTION / "generate.py"))
from generators.analytics import header_sources as api
from header_readme import END, START, hour_minutes, present, replace_header, source_state
from validation.checks.validate_svg import SVG, validate_svg


class HeaderTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.config = header["read_settings"]()
        cls.snapshot = json.loads((SYSTEM / header["SNAPSHOT"]).read_bytes())
        cls.assets = [entry for entry in json.loads((SYSTEM / "ASSET_MANIFEST.json").read_bytes())["assets"]
                      if entry.get("enhancement") == "E03"]
        cls.readme = (SYSTEM.parent / "README.md").read_bytes()
        cls.block = cls.readme.split(START)[1].split(END)[0].decode()

    def test_markers_fail_closed_and_preserve_original_bytes(self):
        original = b"\xef\xbb\xbfprefix\r\n" + START + b"\r\nold\r\n" + END + b"\r\nsuffix"
        self.assertEqual(replace_header(original, "foo\nbar"),
                         b"\xef\xbb\xbfprefix\r\n" + START + b"\r\n\r\nfoo\r\nbar\r\n\r\n" + END + b"\r\nsuffix")
        for bad in (original + START, original.replace(END, b""), END + b"\nfoo\n" + START):
            with self.assertRaises(ValueError):
                replace_header(bad, "foo")
        self.assertNotIn("interactive Developer Universe", self.block)
        self.assertIn(b"assets/developer-world/universe-button.svg", self.readme.split(END)[1])
        self.assertNotIn(b"Developer Universe navigation", self.readme)
        self.assertNotIn(b"### What I Build", self.readme)

    def test_inventory_links_and_escaped_metadata(self):
        self.assertEqual(self.block.count("/button.svg\" width="), 9)
        self.assertEqual(self.block.count("/card.svg\" width="), 9)
        self.assertEqual(self.block.count("/dashboard.svg\" width="), 3)
        self.assertEqual(self.block.count("/divider.svg\" width="), 4)
        self.assertEqual(self.block.count('alt="Think'), 1)
        self.assertNotIn("<table", self.block)
        self.assertNotIn("<details", self.block)
        self.assertEqual(self.block.count("/repository.svg\" width="),
                         len(self.snapshot["sources"]["github"]["data"]["recent"]))
        for handle in ("brajesh31.com", "brajesh31-dev", "Brajesh Kumar", "Life Between Commits", "@lord_Brajesh",
                       "@brajesh31", "@_brajesh31", "Brajesh31"):
            self.assertIn(handle, self.block)
        for _, _, _, url, _, _ in self.config["links"]:
            self.assertIn(f'href="{url}"', self.block)
        for text in ("-40%", "−40%", "SOC 2", "ISO 27001"):
            self.assertNotIn(text, self.block)

    def test_manifest_svg_accessibility_and_theming(self):
        expected = 60 + 2 * len(self.snapshot["sources"]["github"]["data"]["recent"])
        self.assertEqual(len(self.assets), expected)
        self.assertEqual(len({asset["id"] for asset in self.assets}), expected)
        themes = {}
        for asset in self.assets:
            svg = validate_svg(SYSTEM / asset["path"])
            self.assertEqual(int(svg.get("width")), asset["dimensions"]["width"])
            self.assertEqual(int(svg.get("height")), asset["dimensions"]["height"])
            self.assertEqual(asset["external_runtime_dependencies"], [])
            themes.setdefault(asset["component"], set()).add(asset["theme"])
            for path in asset["configuration"] + asset["dataDependencies"]:
                self.assertTrue((SYSTEM / path).is_file())
        self.assertTrue(all(variants == {"dark", "light"} for variants in themes.values()))

    def test_public_snapshots_and_cards_are_synchronized(self):
        pages = {path.stem: json.loads(path.read_bytes()) for path in (SYSTEM / "data/public").glob("*.json")}
        expected = {"developer-profile", "github-statistics", "developer-activity", "engineering-impact",
                    "research-signals", "project-performance", "achievements"}
        self.assertTrue(expected <= pages.keys())
        pages = {name: pages[name] for name in expected}
        original = self.snapshot["sources"]["downloads"]["data"]
        if original:
            expected = original["totals"]["30"]
            self.assertEqual(pages["engineering-impact"]["metrics"][3]["value"], expected)
            self.assertEqual(pages["achievements"]["metrics"][3]["value"], expected)
        for page in pages.values():
            self.assertEqual(page["github"], "brajesh31-dev")
            self.assertEqual(page["schemaVersion"], 1)
        for name, page in pages.items():
            self.assertTrue((SYSTEM / f"documentation/seo/{name}.md").read_text(encoding="utf8").startswith("# "))
        for key, page in (("engineering-impact", "engineering-impact"), ("impact-in-production", "research-signals"),
                          ("project-performance", "project-performance")):
            for theme in ("dark", "light"):
                path = SYSTEM / f"generated/header/dashboards/{key}/{theme}/dashboard.svg"
                root = validate_svg(path)
                self.assertEqual(root.get("viewBox"), "0 0 1200 250")
                self.assertEqual(json.loads(root.find(SVG + "metadata").text), pages[page])
                groups = [child for child in root if child.get("id", "").startswith("panel-")]
                self.assertEqual(len(groups), 4)
                self.assertEqual({group.get("transform").split()[-1] for group in groups}, {"66)"})
                self.assertNotIn("dashboard-compact.svg", self.block)
                for group, metric in zip(groups, pages[page]["metrics"], strict=True):
                    text_nodes = group.findall(SVG + "text")
                    values = [element.text for element in text_nodes]
                    self.assertGreaterEqual(int(text_nodes[1].get("y")) - int(text_nodes[0].get("y")), 34)
                    self.assertEqual(values[0], metric["displayValue"])
                    self.assertIn(metric["displayValue"], unescape(self.block))
                if page == "research-signals":
                    self.assertEqual(len(root.findall(f".//{SVG}polyline")), 0)
        self.assertEqual([m["value"] for m in pages["research-signals"]["metrics"]], [5, 7, 1360000, 12000000])
        self.assertTrue(all(m["verificationStatus"] == "developer-supplied" for m in pages["research-signals"]["metrics"]))
        project = pages["project-performance"]["metrics"]
        self.assertEqual(project[1]["verificationStatus"], "developer-stated-target")
        self.assertEqual(project[1]["status"], "target_not_measured")
        for asset in self.assets:
            if asset["subsection"] == "statistics-badges":
                root = validate_svg(SYSTEM / asset["path"])
                record = json.loads(root.find(SVG + "metadata").text)
                self.assertIn(record["displayValue"], [node.text for node in root.iter(SVG + "text")])

    def test_changed_registry_preserves_last_verified_download_scope(self):
        from copy import deepcopy
        from header_public import build
        snapshot=deepcopy(self.snapshot)
        old=snapshot["sources"]["downloads"]["data"]
        if not old:
            self.skipTest("No prior verified download observation")
        snapshot["sources"]["registry"]["data"]["packages"].append({
            "name":"@brajesh31-dev/fixture-new-package","ownership":"organization",
            "evidence":"https://registry.npmjs.org/@brajesh31-dev/fixture-new-package"})
        snapshot["sources"]["downloads"]["status"]="failed"
        view=present(self.config,header["local_records"](self.config,snapshot),
                     self.config["achievements"],self.config["project"],self.config["production"])
        pages,_,_=build(self.config,header["local_records"](self.config,snapshot),view)
        for name in ("achievements","engineering-impact"):
            metric=pages[name]["metrics"][3]
            self.assertEqual(metric["value"],old["totals"]["30"])
            self.assertEqual(metric["status"],"stale")
            self.assertIn("cached",metric["scope"])
            self.assertIn(str(len(old["packages"])),metric["scope"])

    def test_typing_sequence_and_reduced_motion(self):
        svg = ET.parse(SYSTEM / "generated/header/typing-animation/dark/typing.svg").getroot()
        phrases = [node.text for node in svg.iter(SVG + "text")][2:]
        self.assertEqual(phrases, self.config["typing"]["statements"])
        styles = svg.find(f".//{SVG}style").text
        for index in range(20):
            self.assertIn(f"@keyframes wipe-{index}", styles)
            self.assertIn(f"@keyframes caret-{index}", styles)
            self.assertIn(f"@keyframes show-{index}", styles)
        self.assertIn("prefers-reduced-motion: reduce", styles)
        self.assertIn("steps(1,end) infinite", styles)

    def test_determinism_and_fixture_isolation(self):
        with tempfile.TemporaryDirectory() as folder:
            output = Path(folder)
            subprocess.run([sys.executable, "-B", str(SECTION / "generate.py"), "--output", folder], check=True)
            self.assertEqual((output / "README.md").read_bytes(), self.readme)
            for asset in self.assets:
                path = asset["path"]
                self.assertEqual((output / path).read_bytes(), (SYSTEM / path).read_bytes())
        with self.assertRaises(ValueError):
            header["generate"](fixture=SYSTEM / header["SNAPSHOT"])

    def test_award_recalculation_and_unverified_metrics(self):
        public = header["local_records"](self.config, self.snapshot)
        args = self.config["project"], self.config["production"]
        records = self.config["achievements"]
        view = present(self.config, public, records, *args)
        self.assertEqual(view["panels"]["award-distribution"]["samples"], [3, 2, 1])
        self.assertEqual(view["panels"]["event-distribution"]["samples"], [6, 2])
        extra = {**records, "events": records["events"] + [records["events"][0]]}
        self.assertEqual(present(self.config, public, extra, *args)["values"]["hackathon-awards"], 7)
        self.assertIsNone(view["panels"]["detection-accuracy"]["value"])
        self.assertEqual(view["panels"]["traffic-classes"]["samples"], [1, 9])
        self.assertEqual(hour_minutes(7562), "2 h 06 min")


class SourceTests(unittest.TestCase):
    def test_truncated_public_text_has_no_trailing_whitespace(self):
        self.assertEqual(api.clean('one two three', 8), 'one two')
        self.assertEqual(api.clean(' one\n two ', 20), 'one two')

    def test_github_pagination_filters_private_and_deduplicates(self):
        def repo(identifier, **overrides):
            return dict(id=identifier, private=False, owner={"login": "demo"}, fork=False,
                        name=f"repo-{identifier}", archived=False, disabled=False,
                        pushed_at="2026-12-05T12:00:00Z", size=5, description="<script> unsafe",
                        language="Python", stargazers_count=2, **overrides)
        first = [repo(i) for i in range(100)]
        second = [repo(0), {**repo(190), "private": True}, {**repo(100), "fork": True}]
        replies = iter([dict(login="demo", public_repos=101, followers=0, created_at="2025-01-01"),
                        first, second])
        data = api.github_rest({"username": "demo"}, {"excludedRepositories": [], "includeForks": False},
                               None, date(2026, 12, 6), lambda *_: next(replies))
        self.assertEqual((data["followers"], data["repositories"], data["stars"]), (0, 101, 200))
        self.assertEqual(len(data["recent"]), 3)
        self.assertNotIn("repo-190", str(data))

    def test_graphql_and_public_pull_request_period(self):
        today = date(2026, 12, 6)
        scoped = {"totalContributions": 0}
        greg = lambda *_: {"data": {"user": {"contributionsCollection": {
            "contributionCalendar": scoped, "restrictedContributionsCount": 0}}}}
        data = api.github_calendar("demo", 365, "token", today, greg)
        self.assertEqual(data, {"total": 0, "from": "2025-12-07", "to": "2026-12-06"})
        def search(url, _):
            self.assertIn("is%3Apublic", url)
            self.assertIn("2025-12-07..2026-12-06", url)
            return {"total_count": 0, "incomplete_results": False}
        self.assertEqual(api.github_pull_requests("demo", 365, None, today, search)["total"], 0)

    def test_failures_preserve_last_success_and_valid_zero(self):
        timestamp = "2026-12-06T12:00:00+00:00"
        prior = api.tracked({}, timestamp, lambda: {"count": 0})
        for kind in ("rate_limited", "authentication", "network", "invalid_json"):
            def fail():
                raise api.SourceError(kind)
            result = api.tracked(prior, "2026-12-06T13:00:00+00:00", fail, source="fixture")
            self.assertEqual(result["data"], {"count": 0})
            self.assertEqual(result["errorCategory"], kind)
            self.assertEqual(result["lastSuccessfulAt"], timestamp)
            from datetime import timedelta
            self.assertEqual(source_state(result, result["lastAttemptedAt"], timedelta(hours=18)), "stale")
        self.assertEqual(api.tracked({}, timestamp)["status"], "not_configured")
        self.assertEqual(api.tracked({}, timestamp, lambda: {}["bad"])["errorCategory"], "unexpected_schema")

    def test_registry_ownership_download_coverage_and_name_deduplication(self):
        package = dict(name="test", maintainer="owner", repository="github.com/owner/test",
                       evidence="https://registry.npmjs.org/test")
        registry = api.package_registry({"packages": [package, package]}, lambda *_: {
            "name": "test", "repository": {"url": "git+https://github.com/owner/test.git"},
            "maintainers": [{"name": "owner"}],
        })
        self.assertEqual(len(registry["packages"]), 1)
        dates = [dict(day="2026-12-04", downloads=0), dict(day="2026-12-05", downloads=4)]
        data = api.npm_downloads(registry, [1, 2], date(2026, 12, 6),
                                 lambda *_: {"package": "test", "downloads": dates})
        self.assertEqual(data["totals"], {"1": 4, "2": 4})
        with self.assertRaises(api.SourceError):
            api.npm_downloads(registry, [1, 2], date(2026, 12, 6),
                              lambda *_: {"package": "test", "downloads": dates[:1]})

    def test_npm_discovery_combines_accounts_and_excludes_staged_placeholders(self):
        org = "@brajesh31-dev"
        stable = org + "/public"
        placeholder = org + "/awaiting-review"
        personal = "second-personal"
        first = "2026-12-06T12:00:00Z"
        def record(name, real=True):
            versions = {"0.0.0-stage": {}}
            if real:
                versions["1.0.0"] = {"repository": {"url": "git+https://github.com/Brajesh31/project.git"}}
            return {"name": name, "maintainers": [{"name": "brajesh31"}], "versions": versions,
                    "time": {"0.0.0-stage": "2026-12-05T12:00:00Z", "1.0.0": first}}
        records = {name.replace("@", "%40").replace("/", "%2F"): record(name, name != placeholder)
                   for name in (stable, placeholder, personal)}

        def fetch(url, *_):
            if "/-/v1/search?" in url:
                names = (stable, placeholder, personal, "@other-org/unrelated", stable)
                return {"total": len(names), "objects": [
                    {"package": {"name": name, "publisher": {"username": "brajesh31"}}} for name in names]}
            return records[url.rsplit("/", 1)[1]]

        registry = api.package_registry({"packages": [], "discovery": {
            "maintainer": "brajesh31", "scope": "brajesh31-dev", "repositoryOwners": ["brajesh31"]}}, fetch)
        self.assertEqual([(x["name"], x["ownership"], x["firstPublicDate"]) for x in registry["packages"]],
                         [(stable, "organization", "2026-12-06"), (personal, "personal", "2026-12-06")])

        def download_fetch(url, *_):
            self.assertIn("/2026-12-06:2026-12-06/", url)
            name = stable if "%2F" in url else personal
            return {"package": name, "downloads": [{"day": "2026-12-06", "downloads": 3 if name == stable else 2}]}
        data = api.npm_downloads(registry, [2], date(2026, 12, 7), download_fetch)
        self.assertEqual(data["daily"], [0, 5])
        self.assertEqual(data["totals"], {"2": 5})
        before = api.npm_downloads(registry, [1], date(2026, 12, 6),
                                   lambda *_: self.fail("New releases are outside the closed window"))
        self.assertEqual(before["totals"], {"1": 0})

    def test_live_npm_downloads_are_paced_and_combined(self):
        scope = "@brajesh31-dev/example"
        registry = {"packages": [{"name": "personal"}, {"name": scope}, {"name": scope},
                                 {"name": "future", "firstPublicDate": "2026-12-07"}]}

        def result(url, rate_limit_wait):
            self.assertEqual(rate_limit_wait, 120)
            name = scope if "%2F" in url else "personal"
            return {"package": name, "downloads": [
                {"day": "2026-12-06", "downloads": 12 if name == scope else 4}]}

        with (patch.object(api, "request", side_effect=result) as request,
              patch.object(api.time, "monotonic", side_effect=[10, 10, 10, 12.5]),
              patch.object(api.time, "sleep") as sleep):
            data = api.npm_downloads(registry, [1], date(2026, 12, 7))
        self.assertEqual(request.call_count, 2)
        sleep.assert_called_once_with(2.5)
        self.assertEqual(data["totals"], {"1": 16})

    def test_workflow_publication_is_scoped(self):
        workflow = (SYSTEM.parent / ".github/workflows/update-profile-header.yml").read_text(encoding="utf-8")
        publish = (SYSTEM / "generators/utilities/publish-header.sh").read_text(encoding="utf-8")
        for item in ('"17 */6 * * *"', "workflow_dispatch:", "group: profile-generated-writers",
                     "contents: write", "cancel-in-progress: false"):
            self.assertIn(item, workflow)
        self.assertRegex(workflow, r"uses: actions/checkout@[a-f0-9]{40}")
        self.assertNotIn("profile-system/generated/**", workflow)
        self.assertNotIn("--force", publish)
        self.assertIn("git push origin HEAD:main", publish)
        self.assertIn('git commit -m "chore(profile):', publish)
        self.assertLess(publish.index("unittest discover"), publish.index("git commit -m"))

    def test_wakatime_requires_matching_account_and_all_time(self):
        requested = []
        def fetch(url, _):
            requested.append(url)
            if url.endswith("/current"):
                return {"data": {"id": "fixture-id"}}
            return {"data": {"is_up_to_date": True, "total_seconds": 3661}}
        self.assertEqual(api.wakatime("fixture-id", "synthetic-key", fetch)["seconds"], 3661)
        self.assertTrue(requested[-1].endswith("/all_time_since_today"))
        with self.assertRaises(api.SourceError):
            api.wakatime("wrong-id", "synthetic-key", fetch)


if __name__ == "__main__":
    unittest.main()
