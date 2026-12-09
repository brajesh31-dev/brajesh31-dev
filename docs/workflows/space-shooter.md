# Space Shooter Contribution Game

[Executable workflow](../../.github/workflows/space-shooter.yml) · [Run history](https://github.com/brajesh31-dev/brajesh31-dev/actions/workflows/space-shooter.yml) · [Automation index](README.md)

## Role and ownership

This is one of the existing automation definitions for Brajesh Kumar's GitHub profile ecosystem. The YAML is authoritative; this guide explains its observed execution and maintenance boundaries. For output ownership consult the [canonical registry](../../profile-system/config/output-ownership.json). Scheduled times below use UTC, not the maintainer's local clock; cron is a requested schedule, not a guaranteed start time.

| Setting | Observed value |
| --- | --- |
| Triggers | 15 5-23/6 * * * — 05:15, 11:15, 17:15, 23:15 UTC; manual; main push to own YAML. |
| Permissions | contents: write |
| Concurrency | profile-writer-space-shooter; false |

## Execution and dependencies

20-minute Ubuntu job checks out main with depth 2, sets Python 3.12, installs czl9707/gh-space-shooter from commit 96d45ed9a790300da731b9fc49b95d697f528464. CLI generates using random strategy at 40 fps, recolor_blue.py --kind gif processes it.

## Canonical output and publication

profile-system/generated/contribution-universe/space-shooter/game.gif

Writing workflows use the [shared publisher](../../scripts/publish-profile-files.sh) or the dedicated header publisher; these are separate from Pages deployment. Review the actual execution above for which applies. Do not manually change generated output as a substitute for repairing its source.

## Verification and acceptance

Recolor step and shared publisher validate GIF; check playback and legibility. Random strategy means bytes may change across runs.

For any acceptance report retain the workflow URL, head SHA, event, relevant step outcomes and actual output evidence. Distinguish completed success, failure, cancellation, skip and unchanged output; none is an independent assertion of provider freshness or accessibility.

## Failure recovery and maintenance

Inspect pip resolution, CLI failure, recolor and GIF decoding. Do not use upstream publishing or claim reproducibility for random strategy.

Review the [troubleshooting guide](../troubleshooting.md) before changing permissions or rerunning a job. Preserve previous known-good output and avoid destructive branch operations. Changes to output paths must be coordinated with manifest, consumers and ownership registry.

## Credentials and supply-chain boundaries

GH_TOKEN from GITHUB_TOKEN; direct generator pin does not freeze pip transitive dependencies.

Do not copy credential values into documentation or issues. A pinned direct dependency does not prove its transitive dependencies safe. Review new source and run applicable tests before modifying this workflow.

This is source documentation, not a fresh run or a release approval. See the [release programme](../release-programme.md).
