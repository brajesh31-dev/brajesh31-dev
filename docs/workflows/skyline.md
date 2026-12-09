# Skyline Contribution City

[Executable workflow](../../.github/workflows/skyline.yml) · [Run history](https://github.com/brajesh31-dev/brajesh31-dev/actions/workflows/skyline.yml) · [Automation index](README.md)

## Role and ownership

This is one of the existing automation definitions for Brajesh Kumar's GitHub profile ecosystem. The YAML is authoritative; this guide explains its observed execution and maintenance boundaries. For output ownership consult the [canonical registry](../../profile-system/config/output-ownership.json). Scheduled times below use UTC, not the maintainer's local clock; cron is a requested schedule, not a guaranteed start time.

| Setting | Observed value |
| --- | --- |
| Triggers | 17 4-23/6 * * * — 04:17, 10:17, 16:17, 22:17 UTC; manual; main push to own YAML. |
| Permissions | contents: write |
| Concurrency | skyline-contribution-output; false |

## Execution and dependencies

10-minute Ubuntu job sets Go stable via pinned setup-go, runs github.com/pinkpixel-dev/skyline@3542b1abda4e0ba444cc896114c2ef9aabe2f17b with theme ice, SVG flag and current account.

## Canonical output and publication

profile-system/generated/contribution-universe/skyline/skyline.svg

Writing workflows use the [shared publisher](../../scripts/publish-profile-files.sh) or the dedicated header publisher; these are separate from Pages deployment. Review the actual execution above for which applies. Do not manually change generated output as a substitute for repairing its source.

## Verification and acceptance

Shared publisher validates SVG; inspect chart against expected data and visual scale.

For any acceptance report retain the workflow URL, head SHA, event, relevant step outcomes and actual output evidence. Distinguish completed success, failure, cancellation, skip and unchanged output; none is an independent assertion of provider freshness or accessibility.

## Failure recovery and maintenance

Check Go/module resolution and API response, then rerun. Go stable changes over time despite the module commit pin; review compatibility when updating.

Review the [troubleshooting guide](../troubleshooting.md) before changing permissions or rerunning a job. Preserve previous known-good output and avoid destructive branch operations. Changes to output paths must be coordinated with manifest, consumers and ownership registry.

## Credentials and supply-chain boundaries

GITHUB_TOKEN. Module source pinned, Go stable is not an immutable toolchain.

Do not copy credential values into documentation or issues. A pinned direct dependency does not prove its transitive dependencies safe. Review new source and run applicable tests before modifying this workflow.

This is source documentation, not a fresh run or a release approval. See the [release programme](../release-programme.md).
