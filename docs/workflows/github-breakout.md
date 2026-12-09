# GitHub Breakout Contribution Game

[Executable workflow](../../.github/workflows/github-breakout.yml) · [Run history](https://github.com/brajesh31-dev/brajesh31-dev/actions/workflows/github-breakout.yml) · [Automation index](README.md)

## Role and ownership

This is one of the existing automation definitions for Brajesh Kumar's GitHub profile ecosystem. The YAML is authoritative; this guide explains its observed execution and maintenance boundaries. For output ownership consult the [canonical registry](../../profile-system/config/output-ownership.json). Scheduled times below use UTC, not the maintainer's local clock; cron is a requested schedule, not a guaranteed start time.

| Setting | Observed value |
| --- | --- |
| Triggers | 53 4-23/6 * * * — 04:53, 10:53, 16:53, 22:53 UTC; manual; main push to own YAML. |
| Permissions | contents: write |
| Concurrency | github-breakout-contribution-output; false |

## Execution and dependencies

10-minute Ubuntu job; cyprieng/github-breakout at 60c43dca3a1361fbc9fb9bb533b5193296345c4f, current account, cyan ball/paddle and dark-to-cyan bricks palette.

## Canonical output and publication

profile-system/generated/contribution-universe/breakout/custom.svg only

Writing workflows use the [shared publisher](../../scripts/publish-profile-files.sh) or the dedicated header publisher; these are separate from Pages deployment. Review the actual execution above for which applies. Do not manually change generated output as a substitute for repairing its source.

## Verification and acceptance

Confirm custom.svg exists, shared publisher validates SVG; inspect motion and palette in browser rather than assuming valid XML means animation works.

For any acceptance report retain the workflow URL, head SHA, event, relevant step outcomes and actual output evidence. Distinguish completed success, failure, cancellation, skip and unchanged output; none is an independent assertion of provider freshness or accessibility.

## Failure recovery and maintenance

If upstream writes additional variants, do not publish them without ownership review. Check account/API availability and exact output path before rerunning.

Review the [troubleshooting guide](../troubleshooting.md) before changing permissions or rerunning a job. Preserve previous known-good output and avoid destructive branch operations. Changes to output paths must be coordinated with manifest, consumers and ownership registry.

## Credentials and supply-chain boundaries

GITHUB_TOKEN; direct action pinned.

Do not copy credential values into documentation or issues. A pinned direct dependency does not prove its transitive dependencies safe. Review new source and run applicable tests before modifying this workflow.

This is source documentation, not a fresh run or a release approval. See the [release programme](../release-programme.md).
