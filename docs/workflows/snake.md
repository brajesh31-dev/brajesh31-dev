# Contribution Snake

[Executable workflow](../../.github/workflows/snake.yml) · [Run history](https://github.com/brajesh31-dev/brajesh31-dev/actions/workflows/snake.yml) · [Automation index](README.md)

## Role and ownership

This is one of the existing automation definitions for Brajesh Kumar's GitHub profile ecosystem. The YAML is authoritative; this guide explains its observed execution and maintenance boundaries. For output ownership consult the [canonical registry](../../profile-system/config/output-ownership.json). Scheduled times below use UTC, not the maintainer's local clock; cron is a requested schedule, not a guaranteed start time.

| Setting | Observed value |
| --- | --- |
| Triggers | 0 */6 * * * — 00:00, 06:00, 12:00, 18:00 UTC; manual; main push to own YAML. |
| Permissions | contents: write |
| Concurrency | profile-writer-snake; false |

## Execution and dependencies

Ubuntu job checks out main and uses Platane/snk at d8f6715049803e982ee5ff501b6b9b7d5deeb09b. Account follows github.repository_owner; default and github-dark palette outputs.

## Canonical output and publication

profile-system/generated/contribution-universe/snake/github-contribution-grid-snake.svg and github-contribution-grid-snake-dark.svg

Writing workflows use the [shared publisher](../../scripts/publish-profile-files.sh) or the dedicated header publisher; these are separate from Pages deployment. Review the actual execution above for which applies. Do not manually change generated output as a substitute for repairing its source.

## Verification and acceptance

Shared publisher checks both SVGs; review appearance and motion for both themes.

For any acceptance report retain the workflow URL, head SHA, event, relevant step outcomes and actual output evidence. Distinguish completed success, failure, cancellation, skip and unchanged output; none is an independent assertion of provider freshness or accessibility.

## Failure recovery and maintenance

Check repository owner, generator output syntax and upstream contribution response. Do not publish to legacy output branches; canonical files live on main.

Review the [troubleshooting guide](../troubleshooting.md) before changing permissions or rerunning a job. Preserve previous known-good output and avoid destructive branch operations. Changes to output paths must be coordinated with manifest, consumers and ownership registry.

## Credentials and supply-chain boundaries

No explicitly passed custom secret; checkout uses built-in credentials. Pinned action.

Do not copy credential values into documentation or issues. A pinned direct dependency does not prove its transitive dependencies safe. Review new source and run applicable tests before modifying this workflow.

This is source documentation, not a fresh run or a release approval. See the [release programme](../release-programme.md).
