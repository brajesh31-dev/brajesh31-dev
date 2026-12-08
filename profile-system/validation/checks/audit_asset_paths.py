"""Read-only dependency audit for E23. Run from the repository checkout.

Reports literal path/basename references, tracked duplicate blobs, branch output
inventories and candidate moves. A zero literal count is not proof of non-use:
constructed paths and external consumers must be reviewed before deletion.
"""
import collections
import json
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[3]
BASE = "profile-system/generated/"
def git(*args):
    return subprocess.check_output(["git", "-C", str(ROOT), *args])

def inventory(ref):
    result = {}
    for record in git("ls-tree", "-r", "-z", ref).split(b"\0"):
        if not record:
            continue
        meta, path = record.split(b"\t", 1)
        mode, kind, sha = meta.decode().split()
        if kind == "blob":
            result[path.decode()] = sha
    return result

def main():
    files = inventory("HEAD")
    paths = {}
    branches = {
        "skyline": {"skyline.svg": "contribution-universe/skyline/skyline.svg"},
        "pacman": {n: "contribution-universe/pacman/" + n for n in (
            "pacman-contribution-graph.svg", "pacman-contribution-graph-dark.svg")},
        "output": {n: "contribution-universe/minesweeper/" + n for n in (
            "minesweeper-contribution-graph.svg", "minesweeper-contribution-graph-dark.svg")},
        "github-breakout": {"images/custom.svg": "contribution-universe/breakout/custom.svg"},
    }
    for p in files:
        for old, new in (
            ("profile-3d-contrib/", "contribution-universe/3d-map/"),
            ("koi/", "contribution-universe/koi/"),
            ("output/", "contribution-universe/snake/"),
            ("assets/engineering-journal/article-", "engineering-journal/article-"),
        ):
            if p.startswith(old):
                paths[p] = new + p[len(old):]
        for old, new in {
            "contribution-city.svg": "contribution-universe/city/contribution-city.svg",
            "game.gif": "contribution-universe/space-shooter/game.gif",
            "metrics/metrics-core.svg": "github-insights/metrics/metrics-core.svg",
            "metrics/metrics-achievements.svg": "achievement-milestones/metrics/metrics-achievements.svg",
            "assets/productive-time.svg": "coding-activity/productive-time/productive-time.svg",
        }.items():
            if p == old:
                paths[p] = new
    legacy = [
        "assets/coding-mountain.svg", "assets/developer-journey-map.svg",
        "assets/developer-space-station.svg", "assets/pixel-world.svg",
        "assets/developer-terminal.svg", "assets/rpg-developer-character.svg",
        "assets/neon-social-card.svg", "thoughtworks-gif_dribbble.gif",
    ]
    needles = sorted(set(paths) | set(legacy) |
                     {p for b in branches.values() for p in b})
    references = {n: [] for n in needles}
    for p in files:
        if p.startswith("profile-system/generated/") or p.endswith("package-lock.json"):
            continue
        if Path(p).suffix not in {".py", ".mjs", ".js", ".ts", ".tsx", ".sh", ".md",
                                  ".json", ".yml", ".yaml", ".html", ".xml", ".css"}:
            continue
        if p.endswith("audit_asset_paths.py"):
            continue
        content = (ROOT / p).read_text(encoding="utf-8", errors="replace")
        for n in needles:
            hits = [i for i, line in enumerate(content.splitlines(), 1)
                    if n in line or Path(n).name in line]
            if hits:
                references[n].append({"file": p, "lines": hits[:30]})
    by_sha = collections.defaultdict(list)
    for p, sha in files.items():
        by_sha[sha].append(p)
    result = {
        "tracked_files": len(files),
        "main_moves": {old: BASE + new for old, new in paths.items()},
        "branch_moves": {},
        "literal_references": references,
        "duplicate_blobs": [v for v in by_sha.values() if len(v) > 1],
        "legacy_candidates": {p: p in files for p in legacy},
    }
    for branch, items in branches.items():
        snapshot = inventory("refs/remotes/origin/" + branch)
        for old, dest in items.items():
            if old not in snapshot:
                raise ValueError(f"Missing {branch}:{old}")
            result["branch_moves"][branch + ":" + old] = {
                "destination": BASE + dest, "blob": snapshot[old],
            }
    print(json.dumps(result, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    main()
