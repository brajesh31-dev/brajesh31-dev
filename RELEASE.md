# Release engineering policy

## Scope

A release represents the complete Brajesh31 Developer Profile Ecosystem: profile presentation, canonical generators, public data, visualizations, workflow definitions, documentation and Developer Universe. The private npm application under world/ is built for GitHub Pages, not published as a public npm package by default.

The first stable repository version v1.0.0 is published, aligned with world/package.json; see the [official release record](docs/release-v1.0.0-record.md). A candidate version is not published until the tag and GitHub Release are verified. Do not infer an available tag from package metadata. Maintainer: Brajesh Kumar (@brajesh31-dev).

## 1. Freeze and select the release revision

1. Complete repository documentation and reconcile existing files with actual source.
2. Preserve the main README during this programme; do not alter its approved content to add a release badge.
3. Inspect current main and completed automation runs. Record the exact candidate commit, package version and relevant canonical data observation times.
4. Confirm whether the intended tag and release already exist. Do not overwrite a previous stable tag.
5. Confirm the intended source revision is appropriate for public release, including privacy and redistribution considerations. Scheduled writers may advance main; release from the selected immutable revision rather than an ambiguous moving branch.

## 2. Acceptance gates

| Gate | Required evidence |
| --- | --- |
| Repository structure | Asset paths, output ownership, manifest and relevant validation pass |
| Profile | Managed marker integrity, original content preservation, rendering checks and repeat generation |
| Data | Public scope, source status, measurement limits, schema/normalization checks |
| Automation | Actual workflow outcomes, permission review, no uncontrolled publication or destructive history changes |
| Website | Locked dependency install, production build, detailed functional browser and route audit |
| Accessibility | Document tested focus, keyboard, themes and motion behavior; record limitations |
| Security | Review dependency audit, secret handling, workflow dependencies and artifact contents |
| Documentation | Correct links, actual commands and current paths; no fabricated claims |
| Rights | Review original and third-party asset redistribution and applicable notices |
| Deployment | Confirm relevant Pages execution and record revision; no invented uptime |
| Release integrity | Manifest and checksums match prepared artifact bytes |

For each gate record pass, fail, not tested or not applicable and its justification. Stable release acceptance requires resolved release-blocking failures; any accepted limitation must be explicit. Historic successes do not prove the candidate revision passed. A skipped, cancelled or in-progress job is not a successful test.

## 3. Build and evidence

Use the current audit workflow's Python/Node/Playwright setup and lockfile. Build the website with npm ci and npm run build in world/. Run the actual profile validation scripts, repeat generation, publication tests, browser checks and external resource probes as applicable. Preserve sanitized test reports and run links tied to the candidate revision. Never publish raw logs containing credentials or private provider data.

Independent continuous uptime, performance SLAs, full WCAG conformance and security certification are not established by existing automated tests. Record them as unverified where applicable.

## 4. Artifact selection and reproducibility

Prefer the standard source archives plus a small set of useful, nonredundant additional assets: reviewed production website build if redistribution permits, documentation bundle if useful, release notes, verification evidence, artifact manifest, dependency inventory and SHA256 checksums. A full ecosystem archive or standalone visual bundle must be separately justified and rights-reviewed. Do not package the entire workspace, local environments, node_modules, temporary data or unreviewed personal material.

A manifest should identify filename, size, SHA-256, purpose, source revision and applicable licensing or omission notes. Generate the dependency inventory from actual package and workflow data; do not invent component versions. Hash final files before upload and compare downloaded bytes or trusted server-provided digests after publication.

The [v1.0.0 preparation handbook](docs/releases/v1.0.0/README.md) describes the read-only candidate packager and explicit asset exclusions. Its temporary Actions artifact does not authorize public publication or clear source-archive rights.

## 5. Release notes

Describe repository-wide features, actual changes, breaking changes if any, setup, deployment, supported scope and known limitations. Include links to relevant documentation and verified test evidence. Keep version declarations consistent with actual tags. The root README is excluded from manual release edits by the maintainer's current instruction.

## 6. Publication and recovery

After the candidate passes the gates, create the version tag and GitHub Release for the exact revision using authorized repository access. Attach only reviewed artifacts. Check the public release page, tag target, artifact inventory, integrity evidence and associated website deployment. If a tool or permission cannot publish an artifact, disclose that limitation; do not assert that it exists.

If a release is defective, contain the impact, document the error, rebuild from a corrected revision and publish an appropriate new version. Do not silently replace a stable tag or rewrite shared history. Rollback of a Pages deployment is a separate operational action from changing a release.

## 7. Maintenance

Record release status in CHANGELOG.md and the release-specific documentation. Link relevant workflow results from the release record. Monitor later provider refreshes and regressions separately from the immutable release. The current roadmap defines eight documentation and release phases. See [ROADMAP.md](ROADMAP.md), [SECURITY.md](SECURITY.md) and [NOTICE.md](NOTICE.md).
