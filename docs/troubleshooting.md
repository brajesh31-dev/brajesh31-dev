# Troubleshooting

## Start with evidence

Identify the affected surface: profile README, committed image, external provider, generated data, local website build or deployed Pages. Record the exact path, revision, workflow run and step, viewport and expected versus actual result. Avoid editing generated files before finding their producer. See [automation index](workflows/README.md) and [ownership guide](workflows/publishing.md).

| Symptom | First checks | Follow-up |
| --- | --- | --- |
| Profile absent | Public username-matching repo, root README, account | GitHub profile settings |
| Local image broken | Exact casing, tracked path, SVG/GIF validity | Manifest and producer |
| Remote badge broken | Provider response and content type | [External displays](integrations/external-displays.md) |
| Journal stale | Medium feed, marker count, hourly run | [Journal](workflows/blog-post-workflow.md) |
| Contribution graphic stale | Correct independent producer, token and output | [Workflow index](workflows/README.md) |
| Coding time stale | Account identity, source status, last success | [Coding time](integrations/coding-time.md) |
| npm totals stale | Package verification, date window and complete days | [npm](integrations/npm.md) |
| Achievement card missing | METRICS_TOKEN, pinned Metrics source and Projects V2 query | [Achievements](workflows/github-achievements.md) |
| Website data stale | Fallback versus canonical snapshot, live fingerprint | [Data refresh](workflows/update-developer-universe.md) |
| Deployment failed | Artifact ID, visibility, expiry, permissions and deploy logs | [Pages](workflows/deploy-developer-universe.md) |
| Browser check failed | Exact revision, failed page, route/anchor/viewport evidence | [Audit](workflows/audit-repository-structure.md) |

## Provider and publishing failures

Missing provider setup is not a zero measurement. Check current, failed, pending_setup, not_configured, unavailable and cached data as applicable; use the source-specific guide. Never paste tokens or raw private activity into a public issue. For write failures review contents permission and branch rules, and distinguish authentication from concurrent main advancement. Shared publishers attempt non-forced reconciliation; the header regenerates when its inputs have changed. Preserve prior valid output and never force-push to bypass conflict checks.

## Browser and Pages diagnosis

Use npm ci and npm run build in world from a reviewed checkout. Read the actual audit definition for isolated Playwright installation and required checks. Compare screenshots and route failures with the actual checkout SHA. Check failed, skipped and cancelled steps separately. Browser evidence expires after seven days; Pages archives after one day. A successful build or uploaded artifact does not establish that the public page is serving the expected revision.

## Security, accessibility and support

Report credential exposure privately according to [SECURITY.md](../SECURITY.md), revoke affected credentials and review outputs. For motion and visual issues include reduced-motion setting, browser and screenshot where appropriate; see [ACCESSIBILITY.md](../ACCESSIBILITY.md). For other reproducible issues follow [SUPPORT.md](../SUPPORT.md). No workaround should bypass ownership, validation or release gates.
