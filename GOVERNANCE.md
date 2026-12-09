# Project governance

## 1. Ownership and scope

Brajesh Kumar ([@brajesh31-dev](https://github.com/brajesh31-dev)) is the maintainer of the Brajesh31 Developer Profile Ecosystem. The project includes the GitHub profile, managed generation system, public data snapshots, visual assets, GitHub Actions workflows and Developer Universe website. This is a maintainer-led project, not a foundation, incorporated organization or formal multi-member steering committee. Listing a technology provider or external project does not confer governance authority over this repository.

## 2. Decision-making

The maintainer is responsible for approving changes to public identity, design direction, collection scope, repository structure, publication settings and releases. Contributions are welcome through focused issues and pull requests. Evaluate proposals using correctness, evidence, accessibility, privacy, provenance, reliability, maintainability, and compatibility with existing approved content.

| Decision type | Review expectation |
| --- | --- |
| Typo, broken link or narrow documentation fix | Focused review of the affected document and path |
| New visual or layout | Confirm source ownership and intended design; test both themes and motion behavior |
| Data collection or provider integration | Review public/private boundaries, identity verification, scope and failure handling |
| Workflow permission or publishing change | Review least privilege, output ownership, concurrency, triggers and rollback |
| Website route or shared shell | Review registered routes, shared navigation, search, sitemap and browser tests |
| License or asset redistribution | Review existing terms and actual permission; do not invent attribution |
| Stable release | Require complete acceptance evidence for the selected revision |

A decision may be deferred if source evidence, redistribution rights, appropriate credentials or required tests are missing. Document consequential architectural choices and the rationale in the relevant canonical documentation. Record uncertain claims as uncertain.

## 3. Protected content and canonical ownership

The root README is the approved public profile. The current documentation and release programme must not manually modify it. Its existing authorized generation and feed workflows remain active. A future composition change requires separate maintainer approval and review of the managed marker boundaries.

Canonical generator inputs, ASSET_MANIFEST.json and config/output-ownership.json define the maintenance path for generated content. Do not transfer ownership implicitly by copying outputs to another directory. Preserve original visual assets and evidence, and retain legitimate third-party notices. Avoid unnecessary duplicate policies or documents.

## 4. Review and integration

Outside contributors should use a branch and pull request where available; maintainer-directed integration may use focused commits on main. See [CONTRIBUTING.md](CONTRIBUTING.md). Never use a misleading commit identity or force-push shared history to bypass conflict resolution. A CODEOWNERS file identifies review responsibility, not proof that branch protection or mandatory approval is enabled.

Validate the affected subsystem before publishing. For interacting changes, coordinate shared files and review the newest main revision before writing. Scheduled publishers may advance main while documentation work is underway. Do not overwrite changes from another authorized workflow or contributor.

## 5. Release authority and change control

The maintainer controls release timing, tag creation and publication. Use [RELEASE.md](RELEASE.md) for the acceptance gates. A candidate version is not a released version until its tag and release record are confirmed. Stable artifacts must match the selected revision and applicable licensing scope.

Document operational corrections without silently changing previously published release bytes. If a defective release requires replacement, publish a correction under an appropriate new version and explain the reason. Do not reuse a stable tag for unrelated content.

## 6. Community, conflicts and reporting

Follow [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md). Technical disagreement should be evidence-based. Disclose relevant conflicts when proposing an external dependency or commercial integration. Report sensitive security concerns privately through [SECURITY.md](SECURITY.md), not public debate. The maintainer may request clarification or defer a decision; no formal appeal panel or response SLA is claimed.

## 7. Maintenance and policy changes

Review governance whenever responsibility, publication authority, project structure or contributor participation materially changes. Changes to this policy should explain their effect, preserve prior Git history and remain consistent with the contribution and release policies. See [MAINTAINERS.md](MAINTAINERS.md) for practical responsibilities and [ROADMAP.md](ROADMAP.md) for the active release programme.
