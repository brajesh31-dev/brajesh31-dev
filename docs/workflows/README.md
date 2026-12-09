# Automation and workflow handbook

This directory documents the 14 original executable workflows inspected for R04 and the R07 read-only preparation and R08 maintainer-gated publication workflows. No replacement or competing publishing workflow is introduced. Each guide links the YAML and run history. Cron is UTC; add 5:30 for IST and adjust the date when crossing midnight. Scheduled execution may be delayed.

| Workflow | Schedule (UTC) | Output / responsibility |
| --- | --- | --- |
| [3D contribution](3d-profile.md) | 01:45 + every 6h | 3d-map SVGs |
| [Repository audit](audit-repository-structure.md) | Event/manual | Inventory, tests, browser evidence |
| [Journal](blog-post-workflow.md) | Hourly | Medium artwork and journal markers |
| [Contribution City](contribution-city.md) | 02:15 + every 6h | City SVG |
| [Pages deployment](deploy-developer-universe.md) | Event/manual | Pages artifact and deployment |
| [Achievements](github-achievements.md) | 03:15 + every 6h | Metrics SVG |
| [Breakout](github-breakout.md) | 04:53 + every 6h | custom.svg |
| [Koi](koi.md) | 00:45 daily | koi.gif |
| [Pacman/Minesweeper](pacman.md) | 04:29 + every 6h | Four SVGs |
| [Skyline](skyline.md) | 04:17 + every 6h | skyline.svg |
| [Snake](snake.md) | 00:00 + every 6h | Two SVGs |
| [Space Shooter](space-shooter.md) | 05:15 + every 6h | game.gif |
| [Website fallback data](update-developer-universe.md) | 05:17 daily | Public GitHub JSON |
| [Profile refresh](update-profile-header.md) | 00:17 + every 6h | Internal sections and public snapshots |
| [Release evidence](prepare-release.md) | Event/manual | Metadata-only candidate artifact; no publication |
| [v1.0.0 publication](../releases/v1.0.0/publication.md) | Maintainer manual only | Exact candidate, rights approval and verified release assets |

## Operations

- [Publication and ownership](publishing.md): allowlists, concurrent writers and provenance.
- [Credentials and permissions](credentials.md): names, consumers and boundaries.
- [Workflow verification and recovery](verification.md): evidence, risks and open gates.
- [Provider integrations](../integrations/README.md): source, configuration, failure handling.
- [Deployment](../deployment.md) and [troubleshooting](../troubleshooting.md): operational entry points.

## Dependency maintenance

The existing [Dependabot configuration](../../.github/dependabot.yml) requests weekly updates for npm in /world and GitHub Actions at root, with a limit of three open proposals per ecosystem. It groups selected website tooling. It is not an automatic merge or release process. Review changes in pins, lockfiles, permissions, actual upstream behavior, and build/test results before accepting updates.

## Evidence boundaries

Definitions are source evidence. Run history is execution evidence. A green run can skip work or use cached provider data. A browser artifact is not necessarily a successful browser audit; a successful historical run does not certify a later revision. See [release programme](../release-programme.md) for the open gates.
