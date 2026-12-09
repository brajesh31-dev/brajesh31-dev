# Generated artwork ownership

The tracked generated tree contains 317 files, including internal variants and independently published outputs. The manifest contains 292 records. Their difference is not necessarily an error: independently published outputs and auxiliary files have separate ownership.

| Collection | Files |
| --- | ---: |
| [profile-system/generated/about](../../profile-system/generated/about) | 16 |
| [profile-system/generated/achievement-milestones](../../profile-system/generated/achievement-milestones) | 1 |
| [profile-system/generated/coding-activity](../../profile-system/generated/coding-activity) | 8 |
| [profile-system/generated/contribution-universe](../../profile-system/generated/contribution-universe) | 33 |
| [profile-system/generated/engineering-journal](../../profile-system/generated/engineering-journal) | 3 |
| [profile-system/generated/engineering](../../profile-system/generated/engineering) | 40 |
| [profile-system/generated/flagship-projects](../../profile-system/generated/flagship-projects) | 72 |
| [profile-system/generated/github-insights](../../profile-system/generated/github-insights) | 44 |
| [profile-system/generated/header](../../profile-system/generated/header) | 70 |
| [profile-system/generated/language-analytics](../../profile-system/generated/language-analytics) | 14 |
| [profile-system/generated/project-universe](../../profile-system/generated/project-universe) | 14 |
| [profile-system/generated/technical-expertise](../../profile-system/generated/technical-expertise) | 2 |

## Actual publication boundaries

- [contribution-city.yml](../../.github/workflows/contribution-city.yml): `profile-system/generated/contribution-universe/city/contribution-city.svg`
- [3d-profile.yml](../../.github/workflows/3d-profile.yml): `profile-system/generated/contribution-universe/3d-map/*.svg`
- [koi.yml](../../.github/workflows/koi.yml): `profile-system/generated/contribution-universe/koi/koi.gif`
- [snake.yml](../../.github/workflows/snake.yml): `profile-system/generated/contribution-universe/snake/github-contribution-grid-snake*.svg`
- [space-shooter.yml](../../.github/workflows/space-shooter.yml): `profile-system/generated/contribution-universe/space-shooter/game.gif`
- [skyline.yml](../../.github/workflows/skyline.yml): `profile-system/generated/contribution-universe/skyline/skyline.svg`
- [github-breakout.yml](../../.github/workflows/github-breakout.yml): `profile-system/generated/contribution-universe/breakout/custom.svg`
- [pacman.yml](../../.github/workflows/pacman.yml): `profile-system/generated/contribution-universe/pacman/pacman-contribution-graph*.svg`; `profile-system/generated/contribution-universe/minesweeper/minesweeper-contribution-graph*.svg`
- [github-achievements.yml](../../.github/workflows/github-achievements.yml): `profile-system/generated/achievement-milestones/metrics/metrics-achievements.svg`
- [blog-post-workflow.yml](../../.github/workflows/blog-post-workflow.yml): `profile-system/generated/engineering-journal/article-*.svg`; `README.md (journal markers only)`
- [update-developer-universe.yml](../../.github/workflows/update-developer-universe.yml): `world/public/data/github-profile.json`
- [update-profile-header.yml](../../.github/workflows/update-profile-header.yml): `profile-system/generated/ (internal section generators, excluding independently owned paths)`; `profile-system/data/`; `profile-system/ASSET_MANIFEST.json`; `profile-system/documentation/`; `README.md (controlled markers)`
- [deploy-developer-universe.yml](../../.github/workflows/deploy-developer-universe.yml): `GitHub Pages artifact; no committed generated output`

## Safe maintenance

Modify canonical producers and input data rather than transient output. Run cached generation in a disposable checkout; inspect changed files, manifest and scoped validation. Independent artwork must be published by its authorized workflow. Do not duplicate or overwrite those paths with the shared internal publisher. See [manifest](asset-manifest.md), [inventory](asset-inventory.md) and [output ownership](../../profile-system/config/output-ownership.json).
