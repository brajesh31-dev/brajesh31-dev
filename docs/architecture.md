# Architecture

The public profile README is the primary presentation of Brajesh Kumar (@brajesh31-dev). The React/Vite companion under `world/` is deployed through GitHub Pages; its design is outside the current repository cleanup.

## Source and generated content

| Path | Ownership |
|---|---|
| README.md | Human-maintained narrative and controlled generated sections |
| assets/ | Original and manually maintained artwork; preserve provenance and licensing |
| profile-system/config/ | Configuration, including canonical output ownership |
| profile-system/data/ | Public observations, curated inputs and cached analytics |
| profile-system/generators/ | Profile section generation and publisher source |
| profile-system/generated/ | Canonical generated artwork organized by section |
| profile-system/ASSET_MANIFEST.json | Internal section asset metadata |
| profile-system/validation/ | Tests and repository validation |
| world/ | Existing companion application |
| world/public/data/github-profile.json | Generated public website data |
| scripts/ | Shared publishing and supporting generators |
| .github/workflows/ | Schedules, manual triggers and deployment |

## Workflow outputs

See [output ownership](../profile-system/config/output-ownership.json) for machine-readable destinations. The following paths are relative to `profile-system/generated/`.

| Workflow | Destination |
|---|---|
| 3d-profile.yml | contribution-universe/3d-map/ |
| contribution-city.yml | contribution-universe/city/ |
| snake.yml | contribution-universe/snake/ |
| koi.yml | contribution-universe/koi/ |
| skyline.yml | contribution-universe/skyline/ |
| github-breakout.yml | contribution-universe/breakout/ |
| pacman.yml | contribution-universe/pacman/ and minesweeper/ |
| space-shooter.yml | contribution-universe/space-shooter/ |
| github-achievements.yml | achievement-milestones/metrics/ |
| blog-post-workflow.yml | engineering-journal/ and journal markers in README |
| update-profile-header.yml | Internal section outputs, data, documentation, manifest and controlled README blocks |
| update-developer-universe.yml | Public website JSON under world/public/data/ |
| deploy-developer-universe.yml | Pages build artifact; no committed generated output |

Generation-only actions may create temporary upstream scratch directories in their runners; these are not published. Repository-controlled publishers validate paths and formats, commit only changes, and use Brajesh Kumar / brajesh31.work@gmail.com for Git author and committer metadata. The authenticated workflow actor remains GitHub Actions. Concurrent changes are handled without forced history updates.

The unembedded core Metrics and former daily Productive Time integrations are retired from active publishing. Their [last published artwork](https://github.com/brajesh31-dev/brajesh31-dev/tree/7c8cb67465cbdbe6185932aa00d5046c8b46d054/profile-system/generated) remains in Git history; current analytics and the original achievement Metrics card remain active.

## External dependencies and licensing

Remote services provide their own data and rendering; availability is not guaranteed. The companion uses public data with a generated fallback and no client-side token. The MIT license applies to original repository material as described in [LICENSE](../LICENSE); third-party artwork and generated assets may have separate terms.

See the [enhancement tracker](../profile-system/ENHANCEMENT_TRACKER.md) for evidence and outstanding verification requirements.
