"""Regression coverage for the E08 data sources, reference geometry and migration."""
from datetime import date, datetime, timedelta, timezone
from hashlib import sha256
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch
from urllib.parse import parse_qs, urlsplit
from xml.etree import ElementTree as ET

SYSTEM = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(SYSTEM))
from generators.analytics import coding_activity as analytics
from generators.analytics.header_sources import SourceError, contribution_detail
from generators.sections.coding_activity import commit_clock, commit_weather, readme
from generators.sections.coding_activity.generate import divider, docs
from validation.checks.validate_svg import SVG, validate_svg

CONFIG = json.loads((SYSTEM/"config/layout/coding-activity/observatory.json").read_bytes())
NOW = datetime(2026,12,7,8,tzinfo=timezone.utc)


def make_weeks(counts):
    first = date(2026,10,12)
    return [{"from":str(first+timedelta(days=i*7)), "to":str(first+timedelta(days=i*7+6)), "count":v}
            for i,v in enumerate(counts)]


def commit(key, when, username="brajesh31-dev"):
    return {"sha":f"{key:040x}", "author":{"login":username},
            "commit":{"committer":{"date":when}}}


class CodingActivityTests(unittest.TestCase):
    def test_hourly_api_timezone_pagination_scope_and_deduplication(self):
        username="brajesh31-dev"
        inventory = {"username":username, "publicRepositoryCount":3, "repositories":[
            {"name":name,"visibility":"public","disabled":False,"fork":fork,"defaultBranch":"main"}
            for name,fork in (("first",False),("second",False),("fork",True))
        ]}
        batches = [commit(i,"2026-12-05T18:35:00Z") for i in range(100)]
        queries=[]
        def fetch(url,headers):
            path=urlsplit(url).path
            query=parse_qs(urlsplit(url).query)
            queries.append((path,query))
            if "first" in path:
                return batches if query["page"]==["1"] else [commit(101,"2026-12-06T18:28:00Z"),
                    commit(102,"2026-12-06T18:30:00Z"),commit(103,"2026-12-06T10:12:00Z","other-owner")]
            return [batches[0],commit(104,"2026-12-06T00:00:00Z")]
        result=analytics.collect_hours(inventory,CONFIG,NOW,fetch)
        self.assertEqual(len(result["hours"]),24)
        self.assertEqual((result["hours"][0],result["hours"][5],result["hours"][23]),(100,1,1))
        self.assertEqual(sum(result["hours"]),102)
        self.assertEqual(len(queries),3)
        self.assertTrue(all(q["author"]==[username] for _,q in queries))
        self.assertEqual((result["from"],result["to"]),("2025-12-07","2026-12-06"))

    def test_zero_tied_peaks_and_maximum(self):
        self.assertIsNone(commit_clock.peak_hour([0]*24))
        self.assertEqual(commit_clock.peak_hour([9,9]+[0]*22),0)
        self.assertEqual(commit_clock.geometry(23,10**14,10**14),(472.45,47,47))
        self.assertEqual(commit_clock.geometry(0,0,0),(32,1.5,4))

    def test_weekly_dates_do_not_include_partial_week(self):
        days=[{"date":str(date(2026,11,23)+timedelta(days=i)), "contributionCount":i} for i in range(14)]
        result=contribution_detail({"total":sum(range(14))},[{"contributionDays":days}],date(2026,11,23),date(2026,12,6))
        self.assertEqual([w["count"] for w in result["calendarWeeks"]],[21,70])
        source={"data":{"calendarWeeks":make_weeks([0,0,1,8,10,13,16,1766])},
                "lastSuccessfulAt":"2026-12-06T23:55:00Z","status":"current"}
        filtered=analytics.validated_weeks(source,CONFIG)
        self.assertEqual(filtered[-1]["to"],"2026-11-29")
        source["lastSuccessfulAt"]="2026-12-07T00:01:00Z"
        self.assertEqual(analytics.validated_weeks(source,CONFIG)[-1]["count"],1766)
        source["data"]["calendarWeeks"][5]["count"]=-1
        with self.assertRaises(SourceError):
            analytics.validated_weeks(source,CONFIG)

    def test_all_weather_states_and_historical_outlier(self):
        examples={
            "Quiet":[10]*7+[0],"Clear":[10]*7+[2],"Partly Cloudy":[10]*8,
            "Rain":[10]*7+[20],"Thunderstorm":[10]*7+[100],"Aurora":[10]*6+[31,38],
        }
        for state,series in examples.items():
            self.assertEqual(analytics.weather_state(make_weeks(series),CONFIG["weather"]),state)
        self.assertEqual(analytics.weather_state(make_weeks([10,3000,11,9,10,10,10,11]),CONFIG["weather"]),"Partly Cloudy")
        self.assertEqual(analytics.weather_state(make_weeks([0,4]),CONFIG["weather"]),"Clear")
        self.assertEqual(analytics.weather_state([],CONFIG["weather"]),"Unavailable")
        self.assertEqual(analytics.weather_state(make_weeks([0]*6+[13,1766]),CONFIG["weather"]),"Thunderstorm")

    def test_failed_sources_retain_last_complete_cache_and_no_fake_relative_change(self):
        valid={"status":"current","data":{"hours":[0]*24},"lastSuccessfulAt":NOW.isoformat()}
        graph={"data":{"calendarWeeks":make_weeks([0]*7+[8])},"status":"current","lastSuccessfulAt":NOW.isoformat()}
        with patch.object(analytics,"collect_hours",side_effect=SourceError("network")):
            result=analytics.next_snapshot({"clock":valid},{"username":"brajesh31-dev"},graph,CONFIG,NOW,True)
        self.assertEqual(result["clock"]["data"],valid["data"])
        self.assertEqual(result["clock"]["status"],"cached")
        self.assertEqual(result["weather"]["data"]["change"],8)
        self.assertIsNone(result["weather"]["data"]["relativeChange"])
        fallback=analytics.next_snapshot(result,{"username":"brajesh31-dev"},{},CONFIG,NOW,False)
        self.assertEqual(fallback["weather"]["status"],"cached")
        self.assertEqual(fallback["weather"]["data"],result["weather"]["data"])

    def test_svg_geometry_theme_consistency_and_manifest(self):
        data=json.loads((SYSTEM/"data/public/coding-activity.json").read_bytes())
        manifest=json.loads((SYSTEM/"ASSET_MANIFEST.json").read_bytes())
        assets=[a for a in manifest["assets"] if a.get("enhancement")=="E08"]
        self.assertEqual(len(assets),8)
        measured={}
        for asset in assets:
            path=SYSTEM/asset["path"]
            root=validate_svg(path)
            self.assertLess(path.stat().st_size,CONFIG["assetSizeLimit"])
            self.assertIn(b"prefers-reduced-motion",path.read_bytes())
            self.assertEqual(root.attrib["viewBox"],"0 0 1040 28" if "divider" in asset["path"] else "0 0 520 220" if "wakatime-profile" in asset["path"] else "0 0 520 610")
            self.assertEqual((int(root.get("width")), int(root.get("height"))),
                             (asset["dimensions"]["width"], asset["dimensions"]["height"]))
            if "commit-clock" in asset["path"]:
                self.assertEqual(len(root.findall(".//*[@data-tick]")),96)
                self.assertEqual(len(root.findall(".//*[@data-bar]")),24)
                if data["clock"]["data"]:
                    self.assertEqual(len(root.findall(".//*[@data-hour]")),24)
            if "commit-weather" in asset["path"] and data["weather"]["data"]:
                bars=root.findall(".//*[@data-week]")
                self.assertEqual(len(bars),len(data["weather"]["data"]["weeks"]))
                self.assertTrue(all(float(bar.get("x"))+float(bar.get("width"))<=489.001 for bar in bars))
                measured[asset["theme"]]=[bar.get("height") for bar in bars]
        if measured:
            self.assertEqual(measured["dark"],measured["light"])
        content=docs(data,CONFIG).decode()
        self.assertIn("Asia/Kolkata",content)
        self.assertIn("Productive Time",content)

    def test_complete_chart_bounds_with_historical_outlier(self):
        history=make_weeks([0,9,0,0,100000,0,1,8])
        geometry=list(commit_weather.history_geometry(history))
        self.assertEqual(len(geometry),8)
        self.assertEqual(geometry[4][-1],48)
        self.assertAlmostEqual(geometry[-1][1]+geometry[-1][2],489)

    def test_readme_migration_and_original_assets(self):
        document=(SYSTEM.parent/"README.md").read_bytes()
        self.assertEqual(document.count(readme.HEADING.encode()),1)
        before, section=document.split(readme.START)
        self.assertTrue(before.endswith(readme.AFTER+b"\n\n"))
        section,_=section.split(readme.END)
        self.assertEqual(section.count(b"<picture>"),5)
        self.assertIn(b"wakatime-profile/dark/visual.svg",section)
        self.assertIn(b"wakatime-profile/light/visual.svg",section)
        self.assertNotIn(b"github-readme-stats.vercel.app/api/wakatime",section)
        self.assertIn(b"github-insights/productive-time/dark/visual.svg",section)
        self.assertNotIn(b"./assets/productive-time.svg",document)
        for preserve in (readme.CAPTION,readme.WAKA_CHART,readme.RANKER_BADGE,readme.GIF,"WakaTime Statistics"):
            self.assertEqual(section.count(preserve.encode()),1)
        self.assertNotIn(b"### ",section)
        self.assertNotIn(b"./assets/commit-clock.svg",document)
        self.assertNotIn(b"./assets/commit-weather.svg",document)
        self.assertIn(b"Contribution City",document)
        self.assertIn(b"profile-system/generated/achievement-milestones/metrics/metrics-achievements.svg",document)
        self.assertEqual(readme.replace(document,section.decode()),document)
        digests={
            "code-mode.gif":"9a5637cdf03776ca4a92357c73307bc24aeb152b0cc8faf67e4d04d9fd43eed8",
            "commit-clock.svg":"2e5c1f39b156e96e417f9666bdbb89a86ad6e6185ddd59f7752d65f914fbb19f",
            "commit-weather.svg":"15e095d10803b6933228bcdbdf4b286274ee9dd2376e834db80dffff21d8516b",
        }
        for name,digest in digests.items():
            self.assertEqual(sha256((SYSTEM.parent/"assets"/name).read_bytes()).hexdigest(),digest)

    def test_all_atmospheric_variants_have_distinct_rendering_and_valid_markup(self):
        for theme in ("dark","light"):
            palette=json.loads((SYSTEM/f"config/themes/{theme}.json").read_bytes())["coding_activity"]
            cards=set()
            for state in ("Quiet","Clear","Partly Cloudy","Rain","Thunderstorm","Aurora"):
                state_data={"status":"current","data":{"state":state,"weeks":make_weeks([0]*6+[13,32]),"change":19}}
                svg=commit_weather.render(theme,palette,CONFIG,state_data)
                cards.add(svg)
                self.assertEqual(svg,commit_weather.render(theme,palette,CONFIG,state_data))
                root=ET.fromstring(svg)
                self.assertIsNotNone(root.find(f'{SVG}desc'))
                if state=="Thunderstorm":
                    self.assertEqual(len(root.findall(".//*[@data-rain]")),19)
            self.assertEqual(len(cards),6)
            self.assertIn(b"M520 6L528 14L520 22L512 14Z",divider(theme,palette,CONFIG))

