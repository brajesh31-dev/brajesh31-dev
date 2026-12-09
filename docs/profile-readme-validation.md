# Profile README validation and historical redesign record

## Current verification contract

The approved root README is protected from manual documentation edits. Authorized header and journal writers may refresh their controlled regions. Treat the actual checkout revision, [managed profile guide](profile/README.md), [ownership registry](../profile-system/config/output-ownership.json), and [manifest](../profile-system/ASSET_MANIFEST.json) as canonical. The historical redesign notes below describe their original checkpoint and are not a list of all current paths or workflows.

| Check | Purpose |
| --- | --- |
| [validate_readme_integration.py](../profile-system/validation/checks/validate_readme_integration.py) | Managed regions, integration structure and local references |
| [audit_asset_paths.py](../profile-system/validation/checks/audit_asset_paths.py) | Canonical assets and output ownership |
| [verify_final_profile.py](../profile-system/validation/checks/verify_final_profile.py) | Manifest, SVGs, source references, direct action pins and lock integrity |
| [verify_repeat_generation.py](../profile-system/validation/checks/verify_repeat_generation.py) | Repeated offline generation from the same committed snapshot |
| [verify_browser.mjs](../profile-system/validation/checks/verify_browser.mjs) | Local README image rendering and website browser evidence |
| [verify_readme_external.py](../profile-system/validation/checks/verify_readme_external.py) | Bounded external URL response observations; not a universal availability guarantee |
| [verify_documentation_paths.py](../profile-system/validation/checks/verify_documentation_paths.py) | Tracked relative Markdown link and image targets; not fragment validation |

The current [audit workflow](workflows/audit-repository-structure.md) runs these checks together with ten generator section unit-test suites, publisher fixtures, website build, dependency audit and route/acceptance testing. The [automation handbook](workflows/README.md) lists all 14 current executable workflows. Retired productive-time and metrics definitions from early design phases are not active; do not restore obsolete files solely because they appear in old documentation.

## Evidence rules

Record the exact SHA and step conclusions. Keep historical success separate from a current candidate. An HTTP 403, 429 or provider-specific blocked response does not establish that a destination is deleted; record and manually investigate rather than silently removing a link. Do not claim an independent security or accessibility certification. Consult the [release programme](release-programme.md) and [workflow verification record](workflows/verification.md).

## Historical redesign record (preserved)

The following text describes the original redesign checkpoint. Names and paths may have since been replaced by canonical generators. Use the current references above for operational instructions.

## Preserved

- Header, introduction, social links, follower/repository/profile-view/WakaTime badges, typing SVG, and build tags.
- About Me, Executive Summary, Maintainer System Scan variants, Thoughtworks animation, Git illustration, and build philosophy.
- All ten flagship projects and their existing links, descriptions, technologies, and highlights.
- WakaTime share chart, Code Mode GIF, Git Ranker, WakaTime card, Contribution City, Metrics, productive-time card, activity animation, and Awesome GitHub Stats.
- GitHub overview, streak, trophies, language cards, repository language distribution, summary stats, profile details, and contribution graphics.
- Custom achievement badges, AWS certifications, GitHub Copilot, all GSSoC badges, Holopin, and existing security graphics.
- Existing technology categories and icons.
- Medium automation markers, quote, Kyubey, Git Animals, Tetris, koi, 3D contribution map, snake, skyline, Pacman, Space Shooter, Breakout, Minesweeper, visitor counter, social cards, closing image, footer, and animated banner.

## Concepts implemented (current replacement paths)

1. Developer DNA: `assets/developer-dna.svg`
2. Pixel World: `assets/developer-world/metropolis.svg`
3. Developer Terminal: `assets/developer-playground/command-center.svg`
4. Achievement Museum: curated wrapper around the existing achievement gallery
5. Developer Impact Dashboard: `assets/impact-dashboard.svg` plus existing live GitHub cards
6. Developer Journey Map: `assets/developer-odyssey/engineering-expedition.svg`
7. RPG Developer Character: `assets/developer-playground/rpg-workshop.svg`
8. GitHub Network Graph: `assets/github-network.svg`
9. Developer Activity Timeline: `assets/developer-activity-timeline.svg`
10. Activity Radar: `assets/activity-radar.svg`
11. Commit Clock: `assets/commit-clock.svg`
12. Programming Language Timeline: `assets/language-timeline.svg`
13. Coding Mountain: `assets/developer-odyssey/coding-mountain.svg`
14. Developer Space Station: `assets/developer-world/space-station.svg`
15. Commit Weather: `assets/commit-weather.svg`

The new visuals explicitly label qualitative or decorative modules so they are not mistaken for fabricated measurements. Live counts remain delegated to the existing GitHub/WakaTime integrations.

## Workflow review

Historical redesign workflow inventory, updated for E23 (see architecture for current ownership):

- `3d-profile.yml`
- `blog-post-workflow.yml`
- `contribution-city.yml`
- `github-achievements.yml`
- `github-breakout.yml`
- `koi.yml`
- `metrics.yml`
- `pacman.yml`
- `skyline.yml`
- `snake.yml`
- `space-shooter.yml`
- `update-productive-time.yml`
- `deploy-developer-universe.yml` — npm/Vite GitHub Pages deployment.
- `update-developer-universe.yml` — public GitHub profile/repository/language data refresh with fallback preservation.

No secrets, tokens, or private data were added. Existing external services still require their own availability and may be subject to upstream rate limits.

## Interactive companion

- Added `world/`, a responsive React/Vite application with hash navigation, world-location panels, project search/category filters, technology explorer, expandable journey milestones, safe terminal commands, theme switching, RPG skill nodes, achievement filters, knowledge links, contribution navigation, mobile navigation, keyboard shortcuts, focus states, and reduced-motion support.
- Added `deploy-developer-universe.yml` for GitHub Pages. It uses npm, builds `world/dist`, and requires the repository Pages source to be set to GitHub Actions once.
- Added `update-developer-universe.yml` and `scripts/developer-universe/generate-public-data.mjs`; it paginates public repository and language endpoints, writes only public fields, and retains an existing JSON file on API failure.
- No live client-side token or fabricated metric was added. Existing README cards and generated workflow assets remain the source of live public activity.

## Checks run

- All new SVG assets parsed successfully as XML.
- All local README image references resolve to files in the repository.
- Existing project and integration identifiers remain present.
- Basic `<table>`, `<p>`, and `<div>` tag counts are balanced.
- `git diff --check` completed without whitespace errors.
- `world/npm run build` completed successfully with TypeScript and Vite.
