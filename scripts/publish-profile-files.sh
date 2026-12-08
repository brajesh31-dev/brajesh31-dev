#!/usr/bin/env bash
# Publish only explicitly authorized generated files to main, one file per commit.
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"
(( $# > 0 ))
export GIT_AUTHOR_NAME='Brajesh Kumar' GIT_COMMITTER_NAME='Brajesh Kumar'
export GIT_AUTHOR_EMAIL='brajesh31.work@gmail.com' GIT_COMMITTER_EMAIL='brajesh31.work@gmail.com'
git config --local user.name "$GIT_AUTHOR_NAME"
git config --local user.email "$GIT_AUTHOR_EMAIL"
git diff --cached --quiet || { echo 'Unexpected staged changes' >&2; exit 1; }
base=$(git rev-parse HEAD)
for file in "$@"; do
    case "$file" in
        README.md|assets/engineering-journal/*.svg|contribution-city.svg|profile-3d-contrib/*.svg|koi/koi.gif|output/github-contribution-grid-snake.svg|output/github-contribution-grid-snake-dark.svg|game.gif|assets/productive-time.svg|metrics/metrics-core.svg|metrics/metrics-achievements.svg|profile-system/generated/engineering-journal/article-*.svg|profile-system/generated/contribution-universe/3d-map/*.svg|profile-system/generated/contribution-universe/city/contribution-city.svg|profile-system/generated/contribution-universe/koi/koi.gif|profile-system/generated/contribution-universe/snake/github-contribution-grid-snake*.svg|profile-system/generated/contribution-universe/space-shooter/game.gif|profile-system/generated/contribution-universe/skyline/skyline.svg|profile-system/generated/contribution-universe/pacman/pacman-contribution-graph*.svg|profile-system/generated/contribution-universe/minesweeper/minesweeper-contribution-graph*.svg|profile-system/generated/contribution-universe/breakout/custom.svg|profile-system/generated/coding-activity/productive-time/productive-time.svg|profile-system/generated/github-insights/metrics/metrics-core.svg|profile-system/generated/achievement-milestones/metrics/metrics-achievements.svg|world/public/data/github-profile.json) ;;
        *) echo "Unexpected generated path: $file" >&2; exit 1 ;;
    esac
    [[ "$file" != *..* && -f "$file" && ! -L "$file" && -s "$file" ]] || exit 1
    case "$file" in
        README.md) python3 -B profile-system/validation/checks/validate_readme_integration.py ;;
        *.svg) python3 -c 'import sys, xml.etree.ElementTree as E; r=E.parse(sys.argv[1]).getroot(); assert r.tag=="{http://www.w3.org/2000/svg}svg"' "$file" ;;
        *.gif) python3 -c 'import sys; assert open(sys.argv[1],"rb").read(6) in (b"GIF87a", b"GIF89a")' "$file" ;;
        *.json) python3 -m json.tool "$file" >/dev/null ;;
    esac
    git add -- "$file"
    if ! git diff --cached --quiet -- "$file"; then
        git diff --cached --check -- "$file"
        git commit -m "chore(profile): refresh $file" -- "$file"
    fi
done
[[ "$(git rev-parse HEAD)" != "$base" ]] || { echo 'Generated files unchanged'; exit 0; }
# Generation is complete; preserve unrelated concurrent updates with a non-forced rebase.
# A conflicting update fails rather than overwriting newer data.
for attempt in 1 2 3; do
    git fetch origin refs/heads/main:refs/remotes/origin/main
    git rebase refs/remotes/origin/main
    while IFS= read -r identity; do
        [[ "$identity" == 'Brajesh Kumar|brajesh31.work@gmail.com|Brajesh Kumar|brajesh31.work@gmail.com' ]] || { echo "Unexpected commit identity: $identity" >&2; exit 1; }
    done < <(git log --format='%an|%ae|%cn|%ce' refs/remotes/origin/main..HEAD)
    if git push origin HEAD:main; then exit 0; fi
done
echo 'Unable to publish without overwriting concurrent changes' >&2
exit 1
