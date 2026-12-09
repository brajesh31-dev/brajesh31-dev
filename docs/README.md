# Repository documentation

## Brajesh31 Developer Profile Ecosystem

Maintainer: Brajesh Kumar ([@brajesh31-dev](https://github.com/brajesh31-dev)). This index covers the complete repository, not only its companion website. The approved root README is the public profile and is deliberately excluded from manual edits in the current documentation programme.

## Start here

| Document | Purpose |
| --- | --- |
| [Repository architecture](architecture.md) | Complete repository architecture |
| [Installation](installation.md) | Current website and generator setup |
| [Development](development.md) | Current development and verification workflow |
| [API](api.md) | Current public data interfaces; provider-specific setup in the integration handbook |
| [Storage](database.md) | Current JSON and browser storage architecture |
| [Deployment](deployment.md) | Current deployment and publishing guide; release packaging in R07 |
| [Developer Universe](developer-universe.md) | Complete website handbook and all 40 page references |
| [FAQ](faq.md) | Current full-repository questions and answers |
| [Troubleshooting](troubleshooting.md) | Current workflow, provider and deployment recovery guide |
| [Profile README validation](profile-readme-validation.md) | Current audit and historical profile validation reference |

The existing guides may still contain historical scope or commands. Until their assigned phases are completed, use current source, lockfiles and workflow definitions for exact operational instructions. Do not treat an older document as proof of a current feature or successful run.

## Repository foundation

| Policy | Purpose |
| --- | --- |
| [Contributing](../CONTRIBUTING.md) | Focused changes, source ownership and verification |
| [Security](../SECURITY.md) | Private reporting and repository security boundaries |
| [Accessibility](../ACCESSIBILITY.md) | Profile, graphics, documentation and website accessibility |
| [Privacy](../PRIVACY.md) | Data handling, external services and browser storage |
| [Code of conduct](../CODE_OF_CONDUCT.md) | Community expectations and reporting |
| [Support](../SUPPORT.md) | Issue routing and troubleshooting |
| [Governance](../GOVERNANCE.md) | Decisions and review authority |
| [Maintainers](../MAINTAINERS.md) | Ownership and responsibility |
| [Authors](../AUTHORS.md) | Original authorship and contribution boundaries |
| [Acknowledgments](../ACKNOWLEDGMENTS.md) | Technology and source acknowledgment |
| [License](../LICENSE) and [notices](../NOTICE.md) | Applicable rights and distribution limits |
| [Release policy](../RELEASE.md) | Stable release acceptance |
| [Roadmap](../ROADMAP.md) and [changelog](../CHANGELOG.md) | Programme and historical changes |

## Canonical subsystems

The profile system's [README](../profile-system/README.md), [architecture](../profile-system/ARCHITECTURE.md), [enhancement tracker](../profile-system/ENHANCEMENT_TRACKER.md), [asset manifest](../profile-system/ASSET_MANIFEST.json) and [output ownership](../profile-system/config/output-ownership.json) remain the canonical references for generation. The website is implemented under [world/](../world/), with its actual dependency and build definitions in [package.json](../world/package.json).

The [workflow directory](../.github/workflows/) contains the executable definitions. Scheduled provider data and rendered assets must be interpreted through their actual producer and observation metadata. The public [website](https://brajesh31-dev.github.io/brajesh31-dev/) and [profile](https://github.com/brajesh31-dev) are the presentation surfaces.

## Documentation programme

Follow [release-programme.md](release-programme.md) for the eight-phase implementation plan and actual status. The complete [GitHub profile documentation](profile/README.md) now includes 31 reader-oriented guides and an index of the actual managed regions. The [visualization catalog](visualizations/README.md), [data handbook](data/README.md) and [asset handbook](assets/README.md) are now available. The [automation handbook](workflows/README.md) documents the original 14 workflows and the release preparation and manual publication workflows, publication, credentials and verification. The [provider handbook](integrations/README.md) explains GitHub, WakaTime, coding time, npm, Medium and remote display boundaries. The [Developer Universe handbook](website/README.md) now documents all 40 numbered pages, architecture, navigation/design, data/assets, testing and maintenance. The [R06 release verification record](release-verification.md) tracks actual audit/deployment outcomes, remediation and remaining security, rights and acceptance limitations. The [v1.0.0 release preparation handbook](releases/v1.0.0/README.md) records the proposed release notes, distribution review and integrity process. The [publication guide](releases/v1.0.0/publication.md) describes the explicit maintainer gate and exact candidate. Do not add links to documents that do not exist.

Each subject should have one canonical detailed reference. Prefer a short cross-reference to an existing deep document over duplicating its full contents. Record facts from the repository, distinguish illustrative features from live systems, and include exact source paths and runnable commands where applicable.

## Working with this index

Before editing a policy or guide, inspect the affected implementation and existing documentation. Preserve historical evidence, correct obsolete statements and keep cross-references consistent. Review Markdown links relative to the file, avoid embedding credentials or unapproved personal data, and record test outcomes against the relevant commit.

The first stable release v1.0.0 is published. See the [official release record](release-v1.0.0-record.md), the [public release](https://github.com/brajesh31-dev/brajesh31-dev/releases/tag/v1.0.0) and release policy. Versioned preparation documents retain their original candidate context and are not instructions to publish v1.0.0 again.

## Generation, configuration and data reference

- [Quick start](quick-start.md), [technology stack](technology-stack.md), [dependencies](dependencies.md), [development commands](scripts.md), [folder structure](folder-structure.md), [configuration](configuration.md) and [environment variables](environment-variables.md).
- [Component registry](../profile-system/documentation/architecture/component-registry.md), [generation pipeline](../profile-system/documentation/architecture/generation-pipeline.md), [dependency graph](../profile-system/documentation/architecture/dependency-graph.md) and [configuration inventory](../profile-system/documentation/architecture/configuration-reference.md).
- [All canonical JSON files](data/data-catalog.md), [observed field structures](data/data-dictionary.md), [asset inventory](assets/asset-inventory.md), [manifest](assets/asset-manifest.md), [output ownership](../profile-system/documentation/maintenance/output-ownership.md) and [safe regeneration](../profile-system/documentation/maintenance/regeneration.md).
