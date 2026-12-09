# GitHub Achievements

[Executable workflow](../../.github/workflows/github-achievements.yml) · [Run history](https://github.com/brajesh31-dev/brajesh31-dev/actions/workflows/github-achievements.yml) · [Automation index](README.md)

## Role and ownership

This is one of the existing automation definitions for Brajesh Kumar's GitHub profile ecosystem. The YAML is authoritative; this guide explains its observed execution and maintenance boundaries. For output ownership consult the [canonical registry](../../profile-system/config/output-ownership.json). Scheduled times below use UTC, not the maintainer's local clock; cron is a requested schedule, not a guaranteed start time.

| Setting | Observed value |
| --- | --- |
| Triggers | 15 3-23/6 * * * — 03:15, 09:15, 15:15, 21:15 UTC; manual; main push to own YAML. |
| Permissions | contents: write |
| Concurrency | profile-writer-github-achievements; false |

## Execution and dependencies

15-minute Ubuntu job. Requires METRICS_TOKEN; explicitly fails if absent. Checks out lowlighter/metrics at 1e49d0b8b932624dd7762147e35ccc137eda09f1 without persisted credentials, layers two Projects V2 source fixes on ghcr.io/lowlighter/metrics:v3.35-beta pinned by digest. Local action enables achievements (compact, threshold X), fortune, Asia/Kolkata, octicons, twemoji, fatal plugin errors; output_action none.

## Canonical output and publication

profile-system/generated/achievement-milestones/metrics/metrics-achievements.svg, copied from /metrics_renders/metrics/metrics-achievements.svg

Writing workflows use the [shared publisher](../../scripts/publish-profile-files.sh) or the dedicated header publisher; these are separate from Pages deployment. Review the actual execution above for which applies. Do not manually change generated output as a substitute for repairing its source.

## Verification and acceptance

Review token access and plugin steps; shared publisher validates SVG. Metric card reflects provider semantics, not verified awards or independent endorsements.

For any acceptance report retain the workflow URL, head SHA, event, relevant step outcomes and actual output evidence. Distinguish completed success, failure, cancellation, skip and unchanged output; none is an independent assertion of provider freshness or accessibility.

## Failure recovery and maintenance

Missing token is a failure, not a silent skip. Inspect Projects V2 access and image build; review upstream fix and digest before replacing either. Preserve prior committed image on failure.

Review the [troubleshooting guide](../troubleshooting.md) before changing permissions or rerunning a job. Preserve previous known-good output and avoid destructive branch operations. Changes to output paths must be coordinated with manifest, consumers and ownership registry.

## Credentials and supply-chain boundaries

METRICS_TOKEN for data access; GITHUB_TOKEN for commit authentication. Review least privilege and actual API access; no secret values.

Do not copy credential values into documentation or issues. A pinned direct dependency does not prove its transitive dependencies safe. Review new source and run applicable tests before modifying this workflow.

This is source documentation, not a fresh run or a release approval. See the [release programme](../release-programme.md).
