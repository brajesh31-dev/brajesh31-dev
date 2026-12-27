#!/usr/bin/env bash
# Only runs in the disposable, freshly checked out CI repository.
set -euo pipefail

main_ref=refs/remotes/origin/main
export GIT_AUTHOR_NAME='Brajesh Kumar' GIT_COMMITTER_NAME='Brajesh Kumar'
export GIT_AUTHOR_EMAIL='brajesh31.work@gmail.com' GIT_COMMITTER_EMAIL='brajesh31.work@gmail.com'
git config user.name 'Brajesh Kumar'
git config user.email 'brajesh31.work@gmail.com'

for attempt in 1 2 3; do
    git fetch origin refs/heads/main:"$main_ref"
    git reset --hard "$main_ref"
    base=$(git rev-parse HEAD)
    python3 -B profile-system/generators/sections/header/generate.py --live
    python3 -B profile-system/generators/sections/about/generate.py --refresh-avatar
    python3 -B profile-system/generators/sections/engineering/generate.py --live
    python3 -B profile-system/generators/sections/flagship/generate.py --live
    python3 -B profile-system/generators/sections/project_universe/generate.py --live
    python3 -B profile-system/generators/sections/coding_activity/generate.py --live
    python3 -B profile-system/generators/sections/language_analytics/generate.py --live
    python3 -B profile-system/generators/sections/github_insights/generate.py --live
    python3 -B profile-system/generators/sections/contribution_universe/generate.py
    python3 -B profile-system/generators/sections/achievement_milestones/generate.py
    python3 -B -m unittest discover -s profile-system/validation/tests/header -v
    python3 -B -m unittest discover -s profile-system/validation/tests/about -v
    python3 -B -m unittest discover -s profile-system/validation/tests/engineering -v
    python3 -B -m unittest discover -s profile-system/validation/tests/flagship -v
    python3 -B -m unittest discover -s profile-system/validation/tests/project_universe -v
    python3 -B -m unittest discover -s profile-system/validation/tests/coding_activity -v
    python3 -B -m unittest discover -s profile-system/validation/tests/language_analytics -v
    python3 -B -m unittest discover -s profile-system/validation/tests/github_insights -v
    python3 -B -m unittest discover -s profile-system/validation/tests/contribution_universe -v
    python3 -B -m unittest discover -s profile-system/validation/tests/achievement_milestones -v
    git diff --check
    if [[ -d assets/achievement-museum ]]; then
        git add -- assets/achievement-museum
    fi
    git add -- profile-system/data/analytics/status/header-snapshot.json profile-system/generated/header \
        profile-system/generated/about profile-system/resources/identity/avatar.json \
        profile-system/generated/engineering profile-system/data/analytics/status/engineering-snapshot.json \
        profile-system/generated/flagship-projects profile-system/data/analytics/status/flagship-links.json \
        profile-system/generated/project-universe \
        profile-system/generated/coding-activity \
        profile-system/generated/language-analytics \
        profile-system/generated/github-insights \
        profile-system/generated/contribution-universe \
        profile-system/generated/achievement-milestones \
        profile-system/documentation/seo/projects \
        profile-system/documentation/engineering/*.md \
        profile-system/data/public profile-system/documentation/seo/*.md profile-system/ASSET_MANIFEST.json README.md
    git diff --cached --exit-code -- profile-system/generated/header/hero-banner \
        profile-system/generated/header/professional-status
    python3 -B profile-system/validation/checks/validate_header_scope.py "$base"
    python3 -B profile-system/validation/checks/validate_readme_integration.py
    python3 -B profile-system/validation/checks/audit_asset_paths.py

    files=()
    while IFS= read -r -d '' file; do files+=("$file"); done < <(git diff --cached --name-only -z)
    if (("${#files[@]}" == 0)); then
        echo "The profile header is current." >> "$GITHUB_STEP_SUMMARY"
        exit 0
    fi
    for file in "${files[@]}"; do
        case "$file" in
            profile-system/generated/coding-activity/productive-time/*|profile-system/generated/github-insights/metrics/*|profile-system/generated/achievement-milestones/*/dark/visual.svg|profile-system/generated/achievement-milestones/*/light/visual.svg) printf 'Retired generated path: %s\n' "$file" >&2; exit 1 ;;
            profile-system/generated/contribution-universe/3d-map/*|profile-system/generated/contribution-universe/city/*|profile-system/generated/contribution-universe/koi/*|profile-system/generated/contribution-universe/snake/*|profile-system/generated/contribution-universe/space-shooter/*|profile-system/generated/contribution-universe/skyline/*|profile-system/generated/contribution-universe/pacman/*|profile-system/generated/contribution-universe/minesweeper/*|profile-system/generated/contribution-universe/breakout/*|profile-system/generated/achievement-milestones/metrics/*) printf 'External workflow owns %s\n' "$file" >&2; exit 1 ;;
            README.md|assets/achievement-museum/*.png|profile-system/ASSET_MANIFEST.json|profile-system/data/analytics/status/header-snapshot.json|profile-system/data/analytics/status/engineering-snapshot.json|profile-system/data/analytics/status/flagship-links.json|profile-system/generated/header/*.svg|profile-system/generated/about/*.svg|profile-system/generated/engineering/*.svg|profile-system/generated/flagship-projects/*.svg|profile-system/generated/project-universe/*.svg|profile-system/generated/coding-activity/*.svg|profile-system/generated/language-analytics/*.svg|profile-system/generated/github-insights/*.svg|profile-system/generated/contribution-universe/*.svg|profile-system/generated/achievement-milestones/*.svg|profile-system/resources/identity/avatar.json|profile-system/data/public/*.json|profile-system/documentation/seo/*.md|profile-system/documentation/engineering/*.md) ;;
            *) printf 'Unexpected generated path: %s\n' "$file" >&2; exit 1 ;;
        esac
        git commit -m "chore(profile): refresh ${file#profile-system/}" -- "$file"
    done
    while IFS= read -r identity; do
        [[ "$identity" == 'Brajesh Kumar|brajesh31.work@gmail.com|Brajesh Kumar|brajesh31.work@gmail.com' ]] || exit 1
    done < <(git log --format='%an|%ae|%cn|%ce' "$base"..HEAD)
    # Fast-forward-only publication. Reuse validated output only for independent
    # website code or known externally-owned generated files modified in place.
    # Never rebase onto changed profile inputs, README, or our own outputs.
    publish_base="$base"
    for push_attempt in 1 2 3 4 5; do
        if git push origin HEAD:main; then
            printf 'Validated and published %s changed files from one header snapshot.\n' "${#files[@]}" >> "$GITHUB_STEP_SUMMARY"
            exit 0
        fi
        git fetch origin refs/heads/main:"$main_ref"
        next_base=$(git rev-parse "$main_ref")
        if [[ "$next_base" == "$publish_base" ]]; then
            echo "Push failed without a concurrent main update." >&2
            exit 1
        fi
        if ! git merge-base --is-ancestor "$publish_base" "$next_base"; then
            echo "main history changed; refusing to overwrite it." >&2
            exit 1
        fi
        independent_only=true
        # Independent generated outputs are declared in output-ownership.json.
        # A deletion, addition, type change, or rename requires regeneration.
        while IFS= read -r -d '' change_status && IFS= read -r -d '' changed; do
            case "$changed" in
                world/src/*|world/project-case-studies/*|world/site-information/*|world/flagship-pages.ts) ;;
                world/public/data/github-profile.json|profile-system/generated/contribution-universe/city/contribution-city.svg|profile-system/generated/contribution-universe/3d-map/*.svg|profile-system/generated/contribution-universe/koi/koi.gif|profile-system/generated/contribution-universe/snake/github-contribution-grid-snake*.svg|profile-system/generated/contribution-universe/space-shooter/game.gif|profile-system/generated/contribution-universe/skyline/skyline.svg|profile-system/generated/contribution-universe/breakout/custom.svg|profile-system/generated/contribution-universe/pacman/pacman-contribution-graph*.svg|profile-system/generated/contribution-universe/minesweeper/minesweeper-contribution-graph*.svg|profile-system/generated/achievement-milestones/metrics/metrics-achievements.svg)
                    [[ "$change_status" == M ]] || independent_only=false ;;
                *) independent_only=false ;;
            esac
            # Avoid conflicts even if a future generator's ownership changes.
            for file in "${files[@]}"; do
                [[ "$file" != "$changed" ]] || independent_only=false
            done
        done < <(git diff --name-status --no-renames -z "$publish_base" "$next_base")
        if [[ "$independent_only" != true ]]; then
            echo "Profile inputs or other files changed; regenerate from current main."
            break
        fi
        echo "Only independent website or artwork outputs changed; replaying validated generated commits."
        if ! git rebase --onto "$next_base" "$publish_base" HEAD; then
            git rebase --abort
            break
        fi
        publish_base="$next_base"
        git diff --check "$publish_base"..HEAD
        python3 -B profile-system/validation/checks/validate_header_scope.py "$publish_base"
        python3 -B profile-system/validation/checks/validate_readme_integration.py
        python3 -B profile-system/validation/checks/audit_asset_paths.py
        while IFS= read -r identity; do
            [[ "$identity" == 'Brajesh Kumar|brajesh31.work@gmail.com|Brajesh Kumar|brajesh31.work@gmail.com' ]] || exit 1
        done < <(git log --format='%an|%ae|%cn|%ce' "$publish_base"..HEAD)
    done
    echo "main advanced while refreshing; regenerating from the new base."
done

echo "main advanced during each validated refresh attempt." >&2
exit 1
