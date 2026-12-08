"""Read-only canonical output and retired-path verification."""
import argparse
import json
from pathlib import Path
import re
import subprocess
from validate_readme_integration import validate

ROOT = Path(__file__).resolve().parents[3]
BASE = "profile-system/generated/"
CONTRIB = BASE + "contribution-universe/"
RETIRED = (
    "profile-3d-contrib/", "output/", "metrics/", "koi/", ".idea/",
    "game.gif", "contribution-city.svg", "assets/productive-time.svg",
    "assets/engineering-journal/article-", "assets/coding-mountain.svg",
    "assets/developer-journey-map.svg", "assets/developer-space-station.svg",
    "assets/pixel-world.svg", "assets/developer-terminal.svg",
    "assets/rpg-developer-character.svg", "assets/neon-social-card.svg",
)
def retired(path):
    return any(path == p or (p.endswith(("/", "-")) and path.startswith(p))
               for p in RETIRED) or path.endswith("/dashboard-compact.svg")

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--allow-retired", action="store_true",
                        help="Check consumers before the migration cleanup")
    args = parser.parse_args()
    paths = subprocess.check_output(["git", "-C", str(ROOT), "ls-files", "-z"]).decode().split("\0")
    tracked = set(filter(None, paths))
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    result = validate(readme, ROOT)
    manifest = json.loads((ROOT / "profile-system/config/output-ownership.json").read_text())
    owned = set()
    for workflow, patterns in manifest["outputs"].items():
        assert (ROOT / ".github/workflows" / workflow).is_file(), workflow
        if workflow == "update-profile-header.yml":
            continue
        for pattern in patterns:
            if pattern.startswith(BASE) or pattern == "world/public/data/github-profile.json":
                matched = {str(p.relative_to(ROOT)) for p in ROOT.glob(pattern)
                           if p.is_file() and p.stat().st_size}
                assert matched, pattern
                assert not owned.intersection(matched), pattern
                assert matched <= tracked, pattern
                owned.update(matched)
    assert len(owned) == 28, f"Expected 27 migrated artwork paths and website data, got {len(owned)}"
    for asset in json.loads((ROOT / "profile-system/ASSET_MANIFEST.json").read_text())["assets"]:
        p = "profile-system/" + asset["path"]
        assert p in tracked and not retired(p), p
    for ref in re.findall(r'(?:src|href|srcset)="\./([^"#?]+)', readme):
        assert not retired(ref), ref
    assert "dashboard-compact.svg" not in readme
    for ref in re.findall(r'https://raw\.githubusercontent\.com/brajesh31-dev/brajesh31-dev/([^/"?]+)/([^"?]+)', readme):
        assert ref[0] == "main" and not retired(ref[1]), ref
    world = (ROOT / "world/src/App.tsx").read_text(encoding="utf-8")
    for old in ("tree/main/profile-3d-contrib", "tree/main/output",
                "tree/skyline", "tree/pacman", "tree/github-breakout", "tree/output",
                "blob/main/contribution-city.svg", "blob/main/game.gif", "blob/main/koi/koi.gif"):
        assert old not in world, old
    obsolete = sorted(p for p in tracked if retired(p))
    if not args.allow_retired:
        assert not obsolete, f"Retired paths returned: {obsolete}"
    print(json.dumps({"tracked_files": len(tracked), "owned_outputs": len(owned),
                      "retired_paths_present": obsolete, "readme": result}, indent=2))

if __name__ == "__main__":
    main()
