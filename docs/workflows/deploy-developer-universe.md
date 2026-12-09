# Deploy Developer Universe

[Executable workflow](../../.github/workflows/deploy-developer-universe.yml) · [Run history](https://github.com/brajesh31-dev/brajesh31-dev/actions/workflows/deploy-developer-universe.yml) · [Automation index](README.md)

## Role and ownership

This is one of the existing automation definitions for Brajesh Kumar's GitHub profile ecosystem. The YAML is authoritative; this guide explains its observed execution and maintenance boundaries. For output ownership consult the [canonical registry](../../profile-system/config/output-ownership.json). Scheduled times below use UTC, not the maintainer's local clock; cron is a requested schedule, not a guaranteed start time.

| Setting | Observed value |
| --- | --- |
| Triggers | Manual, main pushes affecting listed website/README/assets/data/license/changelog/workflow inputs, and successful completion of any of the 12 existing profile, journal, fallback-data and independent visualization publishers listed in YAML. No cron. |
| Permissions | Build: contents read; deployment: contents/actions read, pages and id-token write |
| Concurrency | pages workflow group; cancel-in-progress false |

## Execution and dependencies

The 15-minute build job checks out main without persisted credentials, calculates the input fingerprint and checkout revision, and skips unchanged non-manual deployments. Node 22 runs npm ci and npm run build. It records the fingerprint, validates required HTML and rejects symbolic links, then uses pinned actions/upload-pages-artifact v5 to create and upload the Pages artifact (one-day retention). The separate 15-minute deploy job depends on the completed build, validates artifact ID, polls the Actions API for the exact unexpired artifact, and deploys using pinned actions/deploy-pages v5. A final bounded check compares the actual live fingerprint with the build output. Only the deploy job has Pages/OIDC permissions and the github-pages environment.

## Canonical output and publication

GitHub Pages deployment artifact only, no committed generated output.

Writing workflows use the [shared publisher](../../scripts/publish-profile-files.sh) or the dedicated header publisher; these are separate from Pages deployment. Review the actual execution above for which applies. Do not manually change generated output as a substitute for repairing its source.

## Verification and acceptance

Inspect fingerprint/publish decision, build, upload, visibility and deployment steps. Verify page_url and deployed fingerprint separately. The artifact lookup failure in run 48398155354 was remediated by the split-job workflow. [Run 48414622981](https://github.com/brajesh31-dev/brajesh31-dev/actions/runs/48414622981) passed both jobs and the live fingerprint check at 8bc9cc4e65db0ea6eecb3a823494d1804634d3e8. Recheck later revisions separately.

For any acceptance report retain the workflow URL, head SHA, event, relevant step outcomes and actual output evidence. Distinguish completed success, failure, cancellation, skip and unchanged output; none is an independent assertion of provider freshness or accessibility.

## Failure recovery and maintenance

If skipped, distinguish successful no-change from failed upstream workflow. For deployment errors inspect artifact ID, visibility, expiration, Pages environment and permissions; rerun from a reviewed revision if needed. Never publish a second competing workflow or treat an uploaded artifact as proof of deployment.

Review the [troubleshooting guide](../troubleshooting.md) before changing permissions or rerunning a job. Preserve previous known-good output and avoid destructive branch operations. Changes to output paths must be coordinated with manifest, consumers and ownership registry.

## Credentials and supply-chain boundaries

Built-in github.token for artifact query; Pages OIDC, no deployment secret. Build checks out current main rather than the upstream event SHA; record actual checkout revision for evidence.

Do not copy credential values into documentation or issues. A pinned direct dependency does not prove its transitive dependencies safe. Review new source and run applicable tests before modifying this workflow.

The cited execution is evidence for its specific revision, not a release approval. See the [release programme](../release-programme.md).
