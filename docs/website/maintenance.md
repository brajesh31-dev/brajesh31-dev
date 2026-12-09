# Website maintenance and change procedure

## Before a change

Identify the numbered page, its canonical route, component or static template, styles, data, original assets and dependent search entries from the [page handbook](README.md). Confirm the current main revision. Preserve the approved root README and independent asset producers. Do not duplicate canonical project descriptions or add unsupported claims.

## Route and design changes

Change the appropriate view or template, its section catalog and search references together. For static routes review emitted HTML paths, canonical metadata, XML sitemap and 404 behavior. Keep navigation restricted to the ten main pages; link supplementary pages contextually. For changed visuals review responsive layouts, contrast, motion pause, image fallback and attribution. For interactive controls use meaningful labels, visible focus and real local behavior.

## Verification and publication

Run the build and relevant focused tests, then the full route and acceptance audits. Inspect the generated artifact and deploy only through the existing workflow; do not add a competing publisher. Verify actual deployment fingerprint, route availability and source freshness. Record changed files and test results in focused commits and the programme tracker. Never claim a stable release or browser pass solely from a source edit.

## Rollback and support

Use reviewed commits to restore a known-good source revision rather than force-pushing main. Repair a generator at its source when an asset is generated. For a deployment issue inspect artifact visibility and deploy logs. Report security issues privately according to [SECURITY.md](../../SECURITY.md). Follow [troubleshooting](../troubleshooting.md) and [release policy](../../RELEASE.md) for evidence and release gates.
