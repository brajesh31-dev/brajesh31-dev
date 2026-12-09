# Engineering Journal — Medium Refresh

[Executable workflow](../../.github/workflows/blog-post-workflow.yml) · [Run history](https://github.com/brajesh31-dev/brajesh31-dev/actions/workflows/blog-post-workflow.yml) · [Automation index](README.md)

## Role and ownership

This is one of the existing automation definitions for Brajesh Kumar's GitHub profile ecosystem. The YAML is authoritative; this guide explains its observed execution and maintenance boundaries. For output ownership consult the [canonical registry](../../profile-system/config/output-ownership.json). Scheduled times below use UTC, not the maintainer's local clock; cron is a requested schedule, not a guaranteed start time.

| Setting | Observed value |
| --- | --- |
| Triggers | 0 * * * * (hourly UTC); manual; main push to own YAML. |
| Permissions | contents: write |
| Concurrency | profile-writer-blog-post-workflow; false |

## Execution and dependencies

Node 22 calls profile-system/scripts/refresh-journal.mjs. The script calls Python urllib to read https://medium.com/feed/@brajesh31 with a 30-second timeout and bounded response, accepts HTTPS Medium links and up to three valid items, escapes titles and creates SVGs. It requires exactly one journal marker pair.

## Canonical output and publication

profile-system/generated/engineering-journal/article-*.svg and the journal marker region in README.md; shared publisher.

Writing workflows use the [shared publisher](../../scripts/publish-profile-files.sh) or the dedicated header publisher; these are separate from Pages deployment. Review the actual execution above for which applies. Do not manually change generated output as a substitute for repairing its source.

## Verification and acceptance

Review feed parsing, expected marker count, valid article targets and SVG output. Existing artwork remains if no valid items are returned before publication; a no-op is normal.

For any acceptance report retain the workflow URL, head SHA, event, relevant step outcomes and actual output evidence. Distinguish completed success, failure, cancellation, skip and unchanged output; none is an independent assertion of provider freshness or accessibility.

## Failure recovery and maintenance

Inspect HTTP/XML errors, marker changes and provider availability. Do not delete old artwork just to force a refresh; do not edit outside the journal block. The Pages workflow listens for successful completion separately.

Review the [troubleshooting guide](../troubleshooting.md) before changing permissions or rerunning a job. Preserve previous known-good output and avoid destructive branch operations. Changes to output paths must be coordinated with manifest, consumers and ownership registry.

## Credentials and supply-chain boundaries

No custom token for RSS; built-in checkout credential publishes. Public feed content is untrusted; verify rendered titles, URLs and stale entries.

Do not copy credential values into documentation or issues. A pinned direct dependency does not prove its transitive dependencies safe. Review new source and run applicable tests before modifying this workflow.

This is source documentation, not a fresh run or a release approval. See the [release programme](../release-programme.md).
