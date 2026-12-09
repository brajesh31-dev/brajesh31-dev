# Security policy

## 1. Scope and supported surfaces

This policy covers the Brajesh31 Developer Profile Ecosystem maintained by Brajesh Kumar (@brajesh31-dev): source code, profile generators, configuration, public data collection, generated assets, workflow publication, the Developer Universe static website and its release artifacts. The website is a static React/Vite application with browser-based demonstrations and generated HTML. It is not an authenticated production service, payment system, remotely operated security appliance or clinical application.

The current main branch is the maintained source. A stable v1.0.0 release is planned but not asserted to be published by this document. No formal support period, response SLA or security certification is promised. Third-party services, external projects and account infrastructure are outside direct project control.

## 2. Responsible disclosure

Report a suspected vulnerability privately using GitHub private vulnerability reporting if enabled on the [Security advisories page](https://github.com/brajesh31-dev/brajesh31-dev/security/advisories). Otherwise use the private contact options on [the maintainer profile](https://github.com/brajesh31-dev) and request a secure reporting channel. Do not post exploitable details, secrets, or sensitive logs in a public issue.

Provide the affected revision or run URL, affected path, minimal safe reproduction, expected and observed behavior, plausible impact and any suggested mitigation. Redact personal data, credentials, identifiers that expose private resources, and unrelated information. A report can be useful without a working exploit.

Only test systems and accounts for which you have authorization. Avoid disruptive traffic, access to another person's data, destructive writes, credential testing or persistence. Stop if an investigation unexpectedly reaches sensitive data; report the minimum necessary facts.

## 3. Threat boundaries

| Surface | Risk to consider | Expected controls |
| --- | --- | --- |
| Workflow source and runner | Untrusted Actions, injected input, excess permissions | Review pinned dependencies, narrow job permissions, validate inputs |
| Provider collection | Token leakage, wrong-account observations, stale values | Secrets in runner environment, documented identity and source checks |
| Generated outputs | Malicious SVG or unsafe serialized content, unauthorized changes | Canonical ownership, validation and reviewed publication |
| Website and public JSON | DOM injection, accidental disclosure, broken navigation | Escaping, bounded public records, safe DOM construction, browser tests |
| Release artifacts | Substituted bytes, unreviewed assets, secret inclusion | Immutable revision, manifest, integrity verification, rights review |
| External destinations | Provider tracking, unavailability or compromised resource | Explicit boundaries and controlled links; no implied endorsement |

These are engineering expectations and review targets, not a claim that every attack class is independently mitigated.

## 4. Secrets and configuration

The inspected workflows reference GITHUB_TOKEN, PROFILE_GITHUB_READ_TOKEN, WAKATIME_API_KEY, GITHUB_TIME_API_TOKEN and METRICS_TOKEN. The default Actions token is supplied by GitHub according to workflow permissions. The other named values are configured only where needed; their presence is not guaranteed. See [.env.example](.env.example) for names without values.

Do not put credentials in source, committed JSON, SVG metadata, issue bodies, release archives, shell command examples or build-time browser variables. Never embed a private API key in a Vite client bundle. Treat workflow logs and public artifacts as potentially readable by others. Grant a collection token only its documented permissions and avoid enabling a write scope for read-only work.

A public WakaTime link or badge is not an API credential. Do not disclose authenticated provider responses that contain raw activity or private project identifiers.

## 5. Workflow and publishing security

Use the smallest permissions that satisfy a job: contents read for validation, contents write only for approved publishers, and Pages deployment permissions only for deployment. Review every new third-party Action, its version and transitive behavior. Prefer reviewed immutable references and explicitly document exceptions. Do not pass untrusted event text directly into executable shell code.

Check profile-system/config/output-ownership.json before changing a publisher. Generated commits must preserve the approved paths and legitimate attribution. Fast-forward publication must never overwrite unrelated work. If concurrent inputs change, regenerate from current main rather than blindly replaying stale generated content. No force pushes are authorized as a routine recovery measure.

## 6. Dependency and artifact review

Use the checked-in npm lockfile and the actual Python/Playwright versions in the Actions setup. Inspect dependency audit output; a clean audit does not establish complete supply-chain security. Review runtime and development dependencies, licenses, upstream changes and the effects of automated updates. Do not automatically merge a dependency update solely because it was proposed by a bot.

Before a release, inspect the exact staged files for secrets and private material, verify required attribution and redistribution permission, create a manifest and verify checksums against the uploaded bytes. Never attach private workflow logs or credentials. Original portraits, third-party badges, logos and unknown-provenance artwork require separate rights consideration.

## 7. Website security and privacy

The contact form prepares text locally; it does not automatically send a message to a backend. The Privacy Policy's controls remove only named session storage keys after confirmation. Optional Website Status refresh requests public GitHub Actions records without credentials and is not persisted. A user should not enter confidential or production data into demonstrations.

Website availability, third-party endpoints and provider records are not guaranteed by a successful deployment. A recorded status is not live uptime. Review new external resources for privacy and security implications, and update the [privacy notice](PRIVACY.md) when behavior changes.

## 8. Incident response

1. Record the affected revision, run, time and impacted scope without collecting unnecessary sensitive data.
2. If a token is exposed, revoke or rotate it at its issuer immediately; removal from the latest commit alone is insufficient.
3. Contain the affected publisher or workflow when necessary. Avoid disrupting unrelated scheduled automation.
4. Inspect recent commits, published artifacts and workflow outputs to establish the actual impact. Preserve restricted evidence securely.
5. Correct the canonical producer or vulnerable source, validate the fix and publish from a reviewed revision.
6. Coordinate any disclosure with affected parties. Do not reproduce secrets in an incident summary.
7. Document remediation, limitations and any further checks needed.

A failed or cancelled workflow is not automatically a security incident. Investigate its reason before changing permissions or publishing configuration.

## 9. Verification and communication

The repository includes asset validation, scoped publication tests, repeat generation, dependency auditing and Chromium browser testing. Review actual outcomes in [Actions](https://github.com/brajesh31-dev/brajesh31-dev/actions). Passing results apply to the tested revision and conditions only. No independent penetration test or certification is claimed.

For ordinary bugs use [SUPPORT.md](SUPPORT.md). For conduct matters use [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md). The maintainer will review security reports as promptly as practical and communicate when safe; no fixed resolution deadline is promised.
