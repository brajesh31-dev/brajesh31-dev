# Update profile header

[Executable workflow](../../.github/workflows/update-profile-header.yml) · [Run history](https://github.com/brajesh31-dev/brajesh31-dev/actions/workflows/update-profile-header.yml) · [Automation index](README.md)

## Role and ownership

This is one of the existing automation definitions for Brajesh Kumar's GitHub profile ecosystem. The YAML is authoritative; this guide explains its observed execution and maintenance boundaries. For output ownership consult the [canonical registry](../../profile-system/config/output-ownership.json). Scheduled times below use UTC, not the maintainer's local clock; cron is a requested schedule, not a guaranteed start time.

| Setting | Observed value |
| --- | --- |
| Triggers | 17 */6 * * * — 00:17, 06:17, 12:17, 18:17 UTC; manual; main push to listed config, achievements/projects/packages data, generators, icon and validation paths. |
| Permissions | contents: write; actions: read |
| Concurrency | profile-generated-writers; false |

## Execution and dependencies

25-minute Ubuntu job restricted to refs/heads/main. Installs Pillow 13.0.0 into runner temp. publish-header.sh fetches main, resets disposable checkout, runs ten internal section generators (header, about, engineering, flagship, project universe, coding, language, insights, contribution, achievement), ten unittest suites, diff and scope/readme/asset checks.

## Canonical output and publication

Owned internal section graphics, public snapshots, status JSON, avatar metadata, selected achievement art, manifest, generated SEO/engineering docs and controlled README regions; excludes independently owned graphics and retired paths.

Writing workflows use the [shared publisher](../../scripts/publish-profile-files.sh) or the dedicated header publisher; these are separate from Pages deployment. Review the actual execution above for which applies. Do not manually change generated output as a substitute for repairing its source.

## Verification and acceptance

Validates staged paths, protects original hero/professional status, checks author/committer identity, one changed file per commit. Three regeneration attempts and up to five push attempts; replays only website-source-only concurrent changes, otherwise regenerates. No-op is valid.

For any acceptance report retain the workflow URL, head SHA, event, relevant step outcomes and actual output evidence. Distinguish completed success, failure, cancellation, skip and unchanged output; none is an independent assertion of provider freshness or accessibility.

## Failure recovery and maintenance

Review collector fallbacks and source freshness even after successful run. Do not run hard-reset script in a personal working tree. On push races, let the retry logic operate; no force pushes. Investigate failed tests before rerunning.

Review the [troubleshooting guide](../troubleshooting.md) before changing permissions or rerunning a job. Preserve previous known-good output and avoid destructive branch operations. Changes to output paths must be coordinated with manifest, consumers and ownership registry.

## Credentials and supply-chain boundaries

GITHUB_TOKEN plus optional PROFILE_GITHUB_READ_TOKEN, WAKATIME_API_KEY, GITHUB_TIME_API_TOKEN; actual access/config governs collection. Never publish private metrics or token values.

Do not copy credential values into documentation or issues. A pinned direct dependency does not prove its transitive dependencies safe. Review new source and run applicable tests before modifying this workflow.

This is source documentation, not a fresh run or a release approval. See the [release programme](../release-programme.md).
