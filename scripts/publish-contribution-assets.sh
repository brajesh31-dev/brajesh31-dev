#!/usr/bin/env bash
# Update only the requested original assets on existing output branches.
set -euo pipefail
export GIT_AUTHOR_NAME='Brajesh Kumar' GIT_COMMITTER_NAME='Brajesh Kumar'
export GIT_AUTHOR_EMAIL='brajesh31.work@gmail.com' GIT_COMMITTER_EMAIL='brajesh31.work@gmail.com'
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
git -C "$work" config user.name 'Brajesh Kumar'
git -C "$work" config user.email 'brajesh31.work@gmail.com'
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
    while IFS= read -r identity; do
        [[ "$identity" == 'Brajesh Kumar|brajesh31.work@gmail.com|Brajesh Kumar|brajesh31.work@gmail.com' ]] || exit 1
    done < <(git -C "$work" log --format='%an|%ae|%cn|%ce' "refs/remotes/origin/$branch"..HEAD)
    git -C "$work" push origin "HEAD:refs/heads/$branch"
fi
