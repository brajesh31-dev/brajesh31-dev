# Update Developer Universe Data

[Executable workflow](../../.github/workflows/update-developer-universe.yml) · [Run history](https://github.com/brajesh31-dev/brajesh31-dev/actions/workflows/update-developer-universe.yml) · [Automation index](README.md)

## Role and ownership

This is one of the existing automation definitions for Brajesh Kumar's GitHub profile ecosystem. The YAML is authoritative; this guide explains its observed execution and maintenance boundaries. For output ownership consult the [canonical registry](../../profile-system/config/output-ownership.json). Scheduled times below use UTC, not the maintainer's local clock; cron is a requested schedule, not a guaranteed start time.

| Setting | Observed value |
| --- | --- |
| Triggers | 17 5 * * * — 05:17 UTC daily; manual; main push to own YAML. |
| Permissions | contents: write |
| Concurrency | profile-writer-update-developer-universe; false |

## Execution and dependencies

15-minute Ubuntu job uses runner Node to execute scripts/developer-universe/generate-public-data.mjs. Reads GitHub REST with GITHUB_TOKEN; owner defaults to brajesh31-dev or GITHUB_REPOSITORY_OWNER.

## Canonical output and publication

world/public/data/github-profile.json

Writing workflows use the [shared publisher](../../scripts/publish-profile-files.sh) or the dedicated header publisher; these are separate from Pages deployment. Review the actual execution above for which applies. Do not manually change generated output as a substitute for repairing its source.

## Verification and acceptance

Shared publisher parses JSON; check account, timestamps, expected fields and fallback behavior. It does not own profile-system/data/public snapshots.

For any acceptance report retain the workflow URL, head SHA, event, relevant step outcomes and actual output evidence. Distinguish completed success, failure, cancellation, skip and unchanged output; none is an independent assertion of provider freshness or accessibility.

## Failure recovery and maintenance

Review API errors and existing cached data. A successful no-op is not a fresh snapshot. The deploy workflow now lists this publisher in workflow_run; independently verify the live site's data and fingerprint rather than assume a distinct deployment for each run.

Review the [troubleshooting guide](../troubleshooting.md) before changing permissions or rerunning a job. Preserve previous known-good output and avoid destructive branch operations. Changes to output paths must be coordinated with manifest, consumers and ownership registry.

## Credentials and supply-chain boundaries

GITHUB_TOKEN; no manually configured credential. Runtime Node comes from runner image.

Do not copy credential values into documentation or issues. A pinned direct dependency does not prove its transitive dependencies safe. Review new source and run applicable tests before modifying this workflow.

This is source documentation, not a fresh run or a release approval. See the [release programme](../release-programme.md).
