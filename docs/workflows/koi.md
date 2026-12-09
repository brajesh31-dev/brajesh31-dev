# Koi

[Executable workflow](../../.github/workflows/koi.yml) · [Run history](https://github.com/brajesh31-dev/brajesh31-dev/actions/workflows/koi.yml) · [Automation index](README.md)

## Role and ownership

This is one of the existing automation definitions for Brajesh Kumar's GitHub profile ecosystem. The YAML is authoritative; this guide explains its observed execution and maintenance boundaries. For output ownership consult the [canonical registry](../../profile-system/config/output-ownership.json). Scheduled times below use UTC, not the maintainer's local clock; cron is a requested schedule, not a guaranteed start time.

| Setting | Observed value |
| --- | --- |
| Triggers | 45 0 * * * — 00:45 UTC daily; manual; main push to own YAML. |
| Permissions | contents: write |
| Concurrency | profile-writer-koi; false |

## Execution and dependencies

Ubuntu job checks out main and invokes yalongwastaken/git-koi at 7305e9b1fadee6f43d3b4fa543a25d4cde79856e, login brajesh31-dev, body asagi. Scheduled just after UTC midnight.

## Canonical output and publication

profile-system/generated/contribution-universe/koi/koi.gif

Writing workflows use the [shared publisher](../../scripts/publish-profile-files.sh) or the dedicated header publisher; these are separate from Pages deployment. Review the actual execution above for which applies. Do not manually change generated output as a substitute for repairing its source.

## Verification and acceptance

Shared publisher requires nonempty regular file and GIF signature. Check playback and visual result separately; no-op is allowed.

For any acceptance report retain the workflow URL, head SHA, event, relevant step outcomes and actual output evidence. Distinguish completed success, failure, cancellation, skip and unchanged output; none is an independent assertion of provider freshness or accessibility.

## Failure recovery and maintenance

Check upstream output name and provider response if GIF is missing. Do not commit scratch files or claim GIF signature verifies all frames.

Review the [troubleshooting guide](../troubleshooting.md) before changing permissions or rerunning a job. Preserve previous known-good output and avoid destructive branch operations. Changes to output paths must be coordinated with manifest, consumers and ownership registry.

## Credentials and supply-chain boundaries

Built-in github.token; pinned action.

Do not copy credential values into documentation or issues. A pinned direct dependency does not prove its transitive dependencies safe. Review new source and run applicable tests before modifying this workflow.

This is source documentation, not a fresh run or a release approval. See the [release programme](../release-programme.md).
