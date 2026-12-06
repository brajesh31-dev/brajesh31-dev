#!/usr/bin/env bash
# Update only the requested original assets on existing output branches.
set -euo pipefail
branch=$1
shift
case "$branch" in skyline|pacman|output|github-breakout) ;; *) exit 1;; esac
(( $# >= 2 && $# % 2 == 0 ))
root=$(git rev-parse --show-toplevel)
tmp=$(mktemp -d)
work="$tmp/worktree"
cleanup() {
    git -C "$root" worktree remove --force "$work" >/dev/null 2>&1 || true
    rm -rf "$tmp"
}
trap cleanup EXIT
git -C "$root" fetch origin "refs/heads/$branch:refs/remotes/origin/$branch"
git -C "$root" worktree add --detach "$work" "refs/remotes/origin/$branch"
git -C "$work" config user.name 'github-actions[bot]'
git -C "$work" config user.email '41898282+github-actions[bot]@users.noreply.github.com'
while (( $# )); do
    source=$1
    dest=$2
    shift 2
    case "$branch:$dest" in
        skyline:skyline.svg|pacman:pacman-contribution-graph.svg|pacman:pacman-contribution-graph-dark.svg|output:minesweeper-contribution-graph.svg|output:minesweeper-contribution-graph-dark.svg|github-breakout:images/custom.svg) ;;
        *) echo "Unexpected output asset" >&2; exit 1;;
    esac
    test -s "$source"
    mkdir -p "$work/$(dirname "$dest")"
    cp -- "$source" "$work/$dest"
    git -C "$work" add -- "$dest"
    if ! git -C "$work" diff --cached --quiet; then
        git -C "$work" commit -m "chore: refresh $dest" -- "$dest"
    fi
done
if [[ $(git -C "$work" rev-parse HEAD) != $(git -C "$work" rev-parse "refs/remotes/origin/$branch") ]]; then
    git -C "$work" push origin "HEAD:refs/heads/$branch"
fi
