# Contribution City

[Executable workflow](../../.github/workflows/contribution-city.yml) · [Run history](https://github.com/brajesh31-dev/brajesh31-dev/actions/workflows/contribution-city.yml) · [Automation index](README.md)

## Role and ownership

This is one of the existing automation definitions for Brajesh Kumar's GitHub profile ecosystem. The YAML is authoritative; this guide explains its observed execution and maintenance boundaries. For output ownership consult the [canonical registry](../../profile-system/config/output-ownership.json). Scheduled times below use UTC, not the maintainer's local clock; cron is a requested schedule, not a guaranteed start time.

| Setting | Observed value |
| --- | --- |
| Triggers | 15 2-23/6 * * * — 02:15, 08:15, 14:15, 20:15 UTC; manual; main push to own YAML. |
| Permissions | contents: write |
| Concurrency | profile-writer-contribution-city; false |

## Execution and dependencies

10-minute Ubuntu job; check out main and mna11/contribution-city at 247d6078f79defe8f880346cce6079b61034aa44 into .contribution-city-generator without persisted credentials. Node 22 executes generate-city.js; output log is captured.

## Canonical output and publication

profile-system/generated/contribution-universe/city/contribution-city.svg

Writing workflows use the [shared publisher](../../scripts/publish-profile-files.sh) or the dedicated header publisher; these are separate from Pages deployment. Review the actual execution above for which applies. Do not manually change generated output as a substitute for repairing its source.

## Verification and acceptance

Explicitly refuses the upstream message Using test data (API unavailable); requires nonempty SVG and shared publisher parses the SVG root.

For any acceptance report retain the workflow URL, head SHA, event, relevant step outcomes and actual output evidence. Distinguish completed success, failure, cancellation, skip and unchanged output; none is an independent assertion of provider freshness or accessibility.

## Failure recovery and maintenance

If demo data is detected, check GitHub API access and upstream behavior, do not bypass the guard. Inspect pinned source if filenames change. Scratch checkout and log are not published.

Review the [troubleshooting guide](../troubleshooting.md) before changing permissions or rerunning a job. Preserve previous known-good output and avoid destructive branch operations. Changes to output paths must be coordinated with manifest, consumers and ownership registry.

## Credentials and supply-chain boundaries

Built-in GITHUB_TOKEN and GITHUB_USERNAME=brajesh31-dev. Pin protects direct checkout identity, not all transitive code.

Do not copy credential values into documentation or issues. A pinned direct dependency does not prove its transitive dependencies safe. Review new source and run applicable tests before modifying this workflow.

This is source documentation, not a fresh run or a release approval. See the [release programme](../release-programme.md).
