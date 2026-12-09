# Automation verification, evidence and recovery

## Acceptance procedure

1. Identify the workflow filename, event and run ID. Capture the actual checkout revision; Pages checks out current main and audit checks out github.sha.
2. Record job and step conclusions, including no-op, skip, cancellation and fallback behavior. Verify the expected canonical path or artifact.
3. For profile writers compare output changes, validate publisher scope and commit identity; for visuals inspect actual light/dark playback and reduced-motion behavior.
4. For provider data check lastSuccessfulAt, scope and status separately from CI status.
5. For Pages check fingerprint, archive, upload ID, visibility step and deployment result; then visit the live site and compare the deployed fingerprint.
6. Retain relevant audit evidence before seven-day expiration. Pages artifact retention is one day. Keep secrets and sensitive logs out of public release evidence.

## Observed run checkpoint

The Actions listing inspected during R04 includes:

| Run | Result | Revision |
| --- | --- | --- |
| [Repository audit 48395675966](https://github.com/brajesh31-dev/brajesh31-dev/actions/runs/48395675966) | success | cf39e3ce881962ec1b2ec75c8a7c212e55603821 |
| [Profile header 48395675979](https://github.com/brajesh31-dev/brajesh31-dev/actions/runs/48395675979) | success | cf39e3ce881962ec1b2ec75c8a7c212e55603821 |
| [Pages 48398080746](https://github.com/brajesh31-dev/brajesh31-dev/actions/runs/48398080746) | success | e0ad5aa16d8a4fa76327b716131192ce5a00e1c6 |
| [Pages 48398155354](https://github.com/brajesh31-dev/brajesh31-dev/actions/runs/48398155354) | failure | 296f7d0400bb251fcb4956d11f252cae9c3f1b45 |

These are historical API conclusions, not fresh browser observations. The last listed Pages failure remains a release gate. Cancelled or skipped runs are not successes. No new execution is triggered by this documentation-only review.

## Outstanding design review

- Independent writer groups do not globally serialize main; retain conflict guards and monitor races.
- Direct action pins do not eliminate risks from runner images, Go stable, pip transitive resolution or external APIs.
- Successful header collection can retain stale provider data; inspect status and freshness.
- Pages workflow_run covers only header/journal; verify propagation of other writer outputs.
- Confirm actual permissions, configured secrets, branch rules and Pages settings through authorized maintainer access during release verification.

Use [repository audit guide](audit-repository-structure.md), [deployment](deploy-developer-universe.md) and [release programme](../release-programme.md) to resolve rather than waive failures.
