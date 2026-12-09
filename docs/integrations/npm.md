# npm registry and downloads

[Registry inventory](../../profile-system/data/packages/registry.json), [integration config](../../profile-system/config/integrations/npm.json) and [header collector](../../profile-system/generators/analytics/header_sources.py) govern the public package metrics.

The collector deduplicates configured names, requests registry.npmjs.org/<name>/latest, and verifies package name, normalized repository URL and configured maintainer against returned metadata. A mismatch fails collection rather than attributing another package to this profile. Downloads use api.npmjs.org/downloads/range, ending yesterday, with configured 7-, 30- and 90-day windows (30 primary). Every expected day must be present exactly once for each package; totals aggregate the validated series. This is download activity, not unique users or installed copies.

The downloads operation requires current verified registry data and a nonempty package set. Otherwise it is unavailable. On error, previous data may remain attached to a failed source status. Check package ownership evidence, exact dates and coverage; do not silently substitute zero for incomplete series. No npm publishing token is used by these workflows, and this integration is not an npm release pipeline.
