# Support — complete repository

This repository is maintained by Brajesh Kumar (@brajesh31-dev). Support covers the public profile presentation, generators, data snapshots, automation, original and generated visuals, documentation, and the Developer Universe companion website. It does not extend to the internal implementation of independently hosted flagship projects or external providers.

## 1. Choose the right channel

| Topic | Recommended route |
| --- | --- |
| Reproducible bug, broken page or asset | [GitHub Issues](https://github.com/brajesh31-dev/brajesh31-dev/issues) |
| Feature or documentation proposal | Issue or focused contribution following [CONTRIBUTING.md](CONTRIBUTING.md) |
| Workflow failure | Include the exact [Actions](https://github.com/brajesh31-dev/brajesh31-dev/actions) run and affected output |
| Accessibility | Follow [ACCESSIBILITY.md](ACCESSIBILITY.md) |
| Security | Private process in [SECURITY.md](SECURITY.md), not a public issue |
| Privacy | [PRIVACY.md](PRIVACY.md) and the contact channel |
| Conduct | Private process in [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) |
| Professional inquiry | [Contact & Collaboration](https://brajesh31-dev.github.io/brajesh31-dev/#contact-collaboration) |

If issues are unavailable, use the public maintainer profile's contact options. Avoid posting a sensitive report publicly.

## 2. Provide useful evidence

State the revision or release, page URL or exact repository path, expected result, actual result, reproducible steps, browser/viewport where relevant, approximate observation time with timezone and links to related Actions runs. Include a minimal redacted screenshot or error excerpt only when it helps. Never include an access token, private repository name, personal data, full authenticated provider response or private log.

For a generated asset, identify its source and owner using profile-system/config/output-ownership.json. An image may be stale because a refresh failed, a provider is unavailable, or GitHub is caching a previously rendered file. Record the distinction rather than immediately editing the output.

## 3. Common support paths

### Profile README or visual rendering

Check the GitHub profile on both themes and inspect the exact local or remote asset URL. For local graphics, confirm the tracked path and manifest entry. For external badges, verify the provider independently. Avoid modifying the root README during this documentation programme; existing approved generation remains responsible for its managed regions.

### Missing or stale data

Inspect the corresponding public snapshot and its source status, attempt time, successful collection time, and measurement scope. Current, pending setup, not configured and live badge are different states. A missing value is not zero. A provider badge may refresh independently of the canonical data.

WakaTime public identity: https://wakatime.com/@Brajesh31. A working public profile does not guarantee an authenticated all-time observation.

### Website routing or browser issue

Open the exact page directly and through the shared navigation or sitemap. Record whether the route is hash-based or a standalone document. Test theme and motion settings if relevant. Check browser console errors only after removing sensitive information. Compare against the latest completed production build and deployment record, not just the newest commit.

### Local development

Follow [installation](docs/installation.md), [development](docs/development.md) and the current workflow configuration. Run npm ci and npm run build in world/. For generator work, reproduce the workflow's Python environment and run the relevant validation checks. Do not install unknown packages or copy credential values from an example.

### Workflow or publication failure

Identify the owning workflow, trigger, run revision, failed step and output path. A cancelled or skipped run is not a successful run; it may be superseded by a newer execution. Do not force-push or manually overwrite generated content to work around a publishing race. Correct the canonical source and use the documented recovery process.

### Deployment and release

Use [Website Status](https://brajesh31-dev.github.io/brajesh31-dev/website-status/) for recorded operational observations and [Actions](https://github.com/brajesh31-dev/brajesh31-dev/actions) for execution details. A successful Pages deployment does not establish continuous uptime. Follow [RELEASE.md](RELEASE.md) for immutable releases and artifact integrity.

## 4. Expectations and limits

This is a maintained personal engineering project, not a commercial managed service. No guaranteed response time, uptime SLA, support subscription, or obligation to accept every requested feature is established. External APIs and services can change independently. The maintainer may request reproduction evidence, defer a feature, or close a report that cannot be reproduced after reasonable review.

Contributions should retain licensing, authorship and provenance. Keep discussion respectful, focused and reproducible. For concerns involving private information or security use the appropriate private route.
