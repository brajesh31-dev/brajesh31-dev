# Audit repository structure

[Executable workflow](../../.github/workflows/audit-repository-structure.yml) · [Run history](https://github.com/brajesh31-dev/brajesh31-dev/actions/workflows/audit-repository-structure.yml) · [Automation index](README.md)

## Role and ownership

This is one of the existing automation definitions for Brajesh Kumar's GitHub profile ecosystem. The YAML is authoritative; this guide explains its observed execution and maintenance boundaries. For output ownership consult the [canonical registry](../../profile-system/config/output-ownership.json). Scheduled times below use UTC, not the maintainer's local clock; cron is a requested schedule, not a guaranteed start time.

| Setting | Observed value |
| --- | --- |
| Triggers | No schedule; manual and main pushes matching the explicit workflow, generator, validation, package, lockfile, Vite/TypeScript and website source filters. |
| Permissions | contents: read |
| Concurrency | profile-structure-audit; cancel-in-progress true |

## Execution and dependencies

Two jobs: inventory (10 min) and browser (40 min). Checkout exact github.sha, with credentials disabled; inventory fetches full history. Browser uses Node 22, npm ci, npm audit --audit-level=high, npm run build, isolated Playwright 1.65.2 and Chromium.

## Canonical output and publication

No repository writes. profile-browser-evidence artifact in runner temp, retained seven days.

Writing workflows use the [shared publisher](../../scripts/publish-profile-files.sh) or the dedicated header publisher; these are separate from Pages deployment. Review the actual execution above for which applies. Do not manually change generated output as a substitute for repairing its source.

## Verification and acceptance

Inventory runs audit_asset_paths.py, publishing unittest fixtures, verify_final_profile.py, installs Pillow 13.0.0, checks repeat generation, runs all ten generator section unit-test suites, and validates tracked relative documentation paths using verify_documentation_paths.py. Browser runs verify_all_pages.mjs, verify_browser.mjs, verify_website_routes.mjs and verify_readme_external.py. Some checks run even after earlier failures; read each step outcome.

For any acceptance report retain the workflow URL, head SHA, event, relevant step outcomes and actual output evidence. Distinguish completed success, failure, cancellation, skip and unchanged output; none is an independent assertion of provider freshness or accessibility.

## Failure recovery and maintenance

If cancelled, identify the newer run. If build/tool installation fails, route coverage may be skipped. Download evidence before expiration; record exact SHA and failing page/step, not just job status. Fix the source and rerun; external provider probe failure is distinct from a broken local route. No successful result is implied by an artifact upload.

Review the [troubleshooting guide](../troubleshooting.md) before changing permissions or rerunning a job. Preserve previous known-good output and avoid destructive branch operations. Changes to output paths must be coordinated with manifest, consumers and ownership registry.

## Credentials and supply-chain boundaries

No custom credential; checkout, setup-node and upload-artifact are pinned. npm audit is a point-in-time check; no certification.

Do not copy credential values into documentation or issues. A pinned direct dependency does not prove its transitive dependencies safe. Review new source and run applicable tests before modifying this workflow.

This is source documentation, not a fresh run or a release approval. See the [release programme](../release-programme.md).
