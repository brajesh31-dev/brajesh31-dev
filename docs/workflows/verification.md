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

These are historical API conclusions, not fresh browser observations. The last listed Pages failure was investigated and remediated in R06; retain it as historical evidence. Cancelled or skipped runs are not successes. No new execution is triggered by this documentation-only review.

## Outstanding design review

- Independent writer groups do not globally serialize main; retain conflict guards and monitor races.
- Direct action pins do not eliminate risks from runner images, Go stable, pip transitive resolution or external APIs.
- Successful header collection can retain stale provider data; inspect status and freshness.
- R06 expanded Pages workflow_run to all twelve publishers; verify propagation from actual checkout and live fingerprints rather than assuming each trigger deploys.
- Confirm actual permissions, configured secrets, branch rules and Pages settings through authorized maintainer access during release verification.

Use [repository audit guide](audit-repository-structure.md), [deployment](deploy-developer-universe.md) and [release programme](../release-programme.md) to resolve rather than waive failures.

## Failed Pages run: step-level diagnosis

Job 148640189809 in run 48398155354 completed checkout, fingerprint, dependency installation, build, archive, upload and artifact visibility successfully. The logs report artifact ID 16332196833, size 15,267,794 bytes, and confirmation from the Actions API. The subsequent deploy-pages action reported zero artifacts and failed with “No artifacts named github-pages were found for this workflow run.” This establishes a disagreement between the two artifact lookup stages, not its root cause. No workflow change or retry was made in R04. R06 inspected the pinned deploy-pages source: it uses DefaultArtifactClient.listArtifacts(), whereas the previous visibility guard queried the REST run-artifact endpoint. The differing lookup mechanisms are confirmed; an upstream outage or exact timing root cause is not established. Do not label the failure a build error or claim a confirmed platform outage.

## R06 remediation

[Commit 8bc9cc4](https://github.com/brajesh31-dev/brajesh31-dev/commit/8bc9cc4e65db0ea6eecb3a823494d1804634d3e8) separates build and deploy, uses the pinned official upload-pages-artifact action, waits for the completed build, applies workflow-level concurrency and job-specific permissions, and verifies the live input fingerprint. [Run 48414622981](https://github.com/brajesh31-dev/brajesh31-dev/actions/runs/48414622981) succeeded: artifact ID 16339882723 was visible after build completion, deploy-pages found one artifact, reported successful deployment, and the fingerprint verification step passed for checkout 8bc9cc4e65db0ea6eecb3a823494d1804634d3e8. The subsequent [run 48414952279](https://github.com/brajesh31-dev/brajesh31-dev/actions/runs/48414952279) also passed build, upload, visibility, deployment and live fingerprint checks. Do not infer permanent availability.

The expanded audit in [run 48414952274](https://github.com/brajesh31-dev/brajesh31-dev/actions/runs/48414952274) checks revision 3b9634fe4a62dc3de746ea4c3a9979ea46f4aeac. Its inventory job passed all steps, including 77 generator unit tests, five publisher fixtures, manifest/source/integrity checks, repeat generation and 3,109 relative documentation links (290 files, zero missing). Earlier run 48414623472 was cancelled by the replacement audit and is not a pass. See the [release verification record](../release-verification.md) for candidate evidence and unresolved limitations.
