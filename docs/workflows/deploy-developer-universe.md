# Deploy Developer Universe

[Executable workflow](../../.github/workflows/deploy-developer-universe.yml) · [Run history](https://github.com/brajesh31-dev/brajesh31-dev/actions/workflows/deploy-developer-universe.yml) · [Automation index](README.md)

## Role and ownership

This is one of the existing automation definitions for Brajesh Kumar's GitHub profile ecosystem. The YAML is authoritative; this guide explains its observed execution and maintenance boundaries. For output ownership consult the [canonical registry](../../profile-system/config/output-ownership.json). Scheduled times below use UTC, not the maintainer's local clock; cron is a requested schedule, not a guaranteed start time.

| Setting | Observed value |
| --- | --- |
| Triggers | Manual, main pushes affecting listed website/README/assets/data/license/changelog/workflow inputs, and completed Update profile header or Engineering Journal — Medium Refresh runs on main (successful only). No cron. |
| Permissions | contents: read; actions: read; pages: write; id-token: write |
| Concurrency | pages job group; cancel-in-progress false |

## Execution and dependencies

10-minute Ubuntu job in github-pages environment. Checks out current main without persisted credentials, hashes selected Git tree entries, compares the deployed homepage-fingerprint.txt using curl (12 seconds) except manual dispatch, skips if unchanged. Node 22, npm ci, npm run build, records fingerprint in world/dist/data, creates artifact.tar excluding .git, .github and dotfiles; uploads github-pages artifact for one day. Polls Actions API ten times with three-second sleeps until the exact unexpired artifact ID is visible; then actions/deploy-pages.

## Canonical output and publication

GitHub Pages deployment artifact only, no committed generated output.

Writing workflows use the [shared publisher](../../scripts/publish-profile-files.sh) or the dedicated header publisher; these are separate from Pages deployment. Review the actual execution above for which applies. Do not manually change generated output as a substitute for repairing its source.

## Verification and acceptance

Inspect fingerprint/publish decision, build, upload, visibility and deployment steps. Verify page_url and deployed fingerprint separately. Latest observed failed deployment run 48398155354 is an open release gate; earlier success is not current proof.

For any acceptance report retain the workflow URL, head SHA, event, relevant step outcomes and actual output evidence. Distinguish completed success, failure, cancellation, skip and unchanged output; none is an independent assertion of provider freshness or accessibility.

## Failure recovery and maintenance

If skipped, distinguish successful no-change from failed upstream workflow. For deployment errors inspect artifact ID, visibility, expiration, Pages environment and permissions; rerun from a reviewed revision if needed. Never publish a second competing workflow or treat an uploaded artifact as proof of deployment.

Review the [troubleshooting guide](../troubleshooting.md) before changing permissions or rerunning a job. Preserve previous known-good output and avoid destructive branch operations. Changes to output paths must be coordinated with manifest, consumers and ownership registry.

## Credentials and supply-chain boundaries

Built-in github.token for artifact query; Pages OIDC, no deployment secret. Build checks out current main rather than the upstream event SHA; record actual checkout revision for evidence.

Do not copy credential values into documentation or issues. A pinned direct dependency does not prove its transitive dependencies safe. Review new source and run applicable tests before modifying this workflow.

This is source documentation, not a fresh run or a release approval. See the [release programme](../release-programme.md).
