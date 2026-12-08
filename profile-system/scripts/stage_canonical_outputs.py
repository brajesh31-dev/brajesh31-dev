"""E23 non-destructive seed of canonical generated paths, preserving Git blob bytes.

The caller checks out all remote branches. Existing canonical files are never
overwritten: a subsequent refresh owns them. This stage does not delete old
files, update workflow definitions, or change README links.
"""
from pathlib import Path
import subprocess
import os

ROOT = Path(__file__).resolve().parents[2]
BASE = "profile-system/generated/"
MAP = {
    "main:assets/productive-time.svg": "coding-activity/productive-time/productive-time.svg",
    "main:contribution-city.svg": "contribution-universe/city/contribution-city.svg",
    "main:game.gif": "contribution-universe/space-shooter/game.gif",
    "main:koi/koi.gif": "contribution-universe/koi/koi.gif",
    "main:metrics/metrics-core.svg": "github-insights/metrics/metrics-core.svg",
    "main:metrics/metrics-achievements.svg": "achievement-milestones/metrics/metrics-achievements.svg",
    "skyline:skyline.svg": "contribution-universe/skyline/skyline.svg",
    "github-breakout:images/custom.svg": "contribution-universe/breakout/custom.svg",
}
for i in (1, 2, 3):
    MAP[f"main:assets/engineering-journal/article-{i}.svg"] = f"engineering-journal/article-{i}.svg"
for name in ("profile-gitblock", "profile-green-animate", "profile-green", "profile-night-green",
             "profile-night-rainbow", "profile-night-view", "profile-season-animate",
             "profile-season", "profile-south-season-animate", "profile-south-season"):
    MAP[f"main:profile-3d-contrib/{name}.svg"] = f"contribution-universe/3d-map/{name}.svg"
for suffix in ("", "-dark"):
    MAP[f"main:output/github-contribution-grid-snake{suffix}.svg"] = f"contribution-universe/snake/github-contribution-grid-snake{suffix}.svg"
    MAP[f"pacman:pacman-contribution-graph{suffix}.svg"] = f"contribution-universe/pacman/pacman-contribution-graph{suffix}.svg"
    MAP[f"output:minesweeper-contribution-graph{suffix}.svg"] = f"contribution-universe/minesweeper/minesweeper-contribution-graph{suffix}.svg"

def git(*args):
    return subprocess.check_output(["git", "-C", str(ROOT), *args])

def main():
    assert len(MAP) == 27
    for var in ("GIT_AUTHOR_NAME", "GIT_COMMITTER_NAME"):
        os.environ[var] = "Brajesh Kumar"
    for var in ("GIT_AUTHOR_EMAIL", "GIT_COMMITTER_EMAIL"):
        os.environ[var] = "brajesh31.work@gmail.com"
    base = git("rev-parse", "HEAD").decode().strip()
    assert not git("status", "--porcelain"), "Expected a clean checkout"
    # Read every source first, before writing or committing anything.
    pending = []
    for source, relative in MAP.items():
        branch, old = source.split(":", 1)
        ref = f"refs/remotes/origin/{branch}:{old}"
        data = git("show", ref)
        assert data, source
        blob = git("rev-parse", ref).decode().strip()
        dest = BASE + relative
        path = ROOT / dest
        if path.exists():
            print(f"Already seeded: {dest}")
            continue
        pending.append((source, dest, blob, data))
    for source, dest, blob, data in pending:
        path = ROOT / dest
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
        assert git("hash-object", dest).decode().strip() == blob, dest
        git("add", "--", dest)
        git("commit", "-m", f"chore(structure): seed {dest}", "--", dest)
        print(f"Verified byte-identical copy: {source} -> {dest} [{blob}]", flush=True)
    if not pending:
        return
    for attempt in range(3):
        git("fetch", "origin", "refs/heads/main:refs/remotes/origin/main")
        git("rebase", "refs/remotes/origin/main")
        if subprocess.run(["git", "-C", str(ROOT), "push", "origin", "HEAD:main"]).returncode == 0:
            print(f"Seeded {len(pending)} canonical generated paths; original files preserved.")
            return
    raise RuntimeError(f"Could not publish seeded assets safely from {base}")

if __name__ == "__main__":
    main()
