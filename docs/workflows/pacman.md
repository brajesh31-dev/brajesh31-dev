# Pacman and Minesweeper Contribution Graphs

[Executable workflow](../../.github/workflows/pacman.yml) · [Run history](https://github.com/brajesh31-dev/brajesh31-dev/actions/workflows/pacman.yml) · [Automation index](README.md)

## Role and ownership

This is one of the existing automation definitions for Brajesh Kumar's GitHub profile ecosystem. The YAML is authoritative; this guide explains its observed execution and maintenance boundaries. For output ownership consult the [canonical registry](../../profile-system/config/output-ownership.json). Scheduled times below use UTC, not the maintainer's local clock; cron is a requested schedule, not a guaranteed start time.

| Setting | Observed value |
| --- | --- |
| Triggers | 29 4-23/6 * * * — 04:29, 10:29, 16:29, 22:29 UTC; manual; main push to own YAML. |
| Permissions | contents: write |
| Concurrency | pacman-minesweeper-contribution-output; false |

## Execution and dependencies

20-minute Ubuntu job uses abozanona/pacman-contribution-graph at 70945878b1118303b37b88060fc7145e1a57d7b1 for both games. scripts/recolor_blue.py --kind svg recolors four dist SVGs, install copies each into canonical game directory, sed trims trailing blanks.

## Canonical output and publication

profile-system/generated/contribution-universe/pacman/pacman-contribution-graph{,-dark}.svg and corresponding minesweeper/minesweeper-contribution-graph{,-dark}.svg

Writing workflows use the [shared publisher](../../scripts/publish-profile-files.sh) or the dedicated header publisher; these are separate from Pages deployment. Review the actual execution above for which applies. Do not manually change generated output as a substitute for repairing its source.

## Verification and acceptance

Shared publisher validates XML root and commits one file at a time. Inspect light/dark variants, motion, readability and presence of all four.

For any acceptance report retain the workflow URL, head SHA, event, relevant step outcomes and actual output evidence. Distinguish completed success, failure, cancellation, skip and unchanged output; none is an independent assertion of provider freshness or accessibility.

## Failure recovery and maintenance

If any variant is missing or recoloring fails, stop rather than commit a partial manually assembled set. Review upstream output changes and palette script. No output branches are created by this workflow.

Review the [troubleshooting guide](../troubleshooting.md) before changing permissions or rerunning a job. Preserve previous known-good output and avoid destructive branch operations. Changes to output paths must be coordinated with manifest, consumers and ownership registry.

## Credentials and supply-chain boundaries

Built-in GITHUB_TOKEN; pinned action, runner Python.

Do not copy credential values into documentation or issues. A pinned direct dependency does not prove its transitive dependencies safe. Review new source and run applicable tests before modifying this workflow.

This is source documentation, not a fresh run or a release approval. See the [release programme](../release-programme.md).
