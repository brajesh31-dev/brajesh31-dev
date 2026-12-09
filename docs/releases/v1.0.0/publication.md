# Publication of v1.0.0 — maintainer-controlled gate

Status: prepared, not published. The exact candidate is `1b0d055b3f789baf88909689ad853adb881c9e2c`. The publication workflow lives on main after that candidate and is not part of the candidate source archive.

## Evidence and required decisions

| Gate | Evidence |
| --- | --- |
| Release preparation | [48425676414](https://github.com/brajesh31-dev/brajesh31-dev/actions/runs/48425676414), success |
| Candidate audit | [48425676236](https://github.com/brajesh31-dev/brajesh31-dev/actions/runs/48425676236), must conclude success at the exact SHA |
| Pages deployment | [48425676283](https://github.com/brajesh31-dev/brajesh31-dev/actions/runs/48425676283), success |
| Temporary evidence | [16342309763](https://github.com/brajesh31-dev/brajesh31-dev/actions/runs/48425676414/artifacts/16342309763), nine files; expires 2026-12-23 22:58 UTC |
| Archive SHA-256 | 1cbbcf5d2834d005f9c7123693c2d60bd0ac091ddaf78aa49dcff7eea6bd134c |
| Rights | Maintainer must resolve source archive rights under the [distribution review](distribution-review.md) and [notice](../../../NOTICE.md) |
| Limitations | Explicitly accept or resolve [documented provider, external-link, security and accessibility limitations](../../release-verification.md) |

Do not confirm rights merely because the repository is already public. If a source asset cannot be redistributed, resolve it in a reviewed revision and repeat candidate preparation and acceptance. This workflow is pinned to the original candidate; a new candidate requires a deliberate workflow update and new verified evidence. Do not use an expired artifact or replace evidence by hand.

## Manual publication

Sign in as the repository maintainer, open [Publish v1.0.0 release](https://github.com/brajesh31-dev/brajesh31-dev/actions/workflows/publish-v1-release.yml), select main and use Run workflow only after the above gates are satisfied. Confirm rights review, accept the documented limitations, and enter the exact phrase PUBLISH v1.0.0. No push, cron or upstream run automatically triggers publication.

The workflow requires the maintainer actor and triggering actor, validates all three successful run conclusions and exact candidate SHA, verifies the artifact identity and archive digest, checks all extracted file hashes, checks the unused tag/release, creates a draft with nine approved metadata files, downloads and compares the draft attachments, then publishes and verifies the actual tag target. It uses contents: write only in the explicit manual publication job. No public release or tag is created by adding this workflow alone.

If a draft upload or byte check fails, inspect the draft and do not manually publish it. Recovery must review actual state; the unused-version guard deliberately refuses to overwrite an existing draft or tag. If publication succeeds but a final verification fails, investigate the actual public release rather than silently rewriting it. This new workflow has not been executed as part of preparation.

After publication confirm the [release page](https://github.com/brajesh31-dev/brajesh31-dev/releases/tag/v1.0.0), its tag target and all nine assets, and update the changelog and programme to reflect the actual event. Preserve the root README and legitimate attribution.
