# Data storage architecture

## 1. Current design

The repository has no dedicated database server. It does store curated inputs, observed public analytics, normalized JSON, cached visual resources and generated graphics in Git. Developer Universe reads these assets during build/runtime and uses browser-local state for interactions. The Git history is a versioned artifact history, not a transactional application database.

## 2. Storage layers

| Location | Contents | Maintenance boundary |
| --- | --- | --- |
| profile-system/config/ | Identity, settings, layout, themes and output map | Curated configuration |
| profile-system/data/achievements, packages, projects | Curated source records | Review evidence and attribution |
| profile-system/data/analytics/status/ | Header, engineering and flagship link observations | Collector-owned; retain freshness |
| profile-system/data/public/ | Normalized public records | Generator/consumer contracts |
| world/public/data/github-profile.json | Website public fallback | Separate generation workflow |
| profile-system/resources/ | Cached or original resources | Verify provenance and rights |
| profile-system/generated/ | SVG/GIF outputs | Manifest or independent workflow ownership |

See [data catalog](data/data-catalog.md) for file-level inventory. No database migrations, ORM, remote write API or multiuser application state are implied.

## 3. Browser state

The privacy policy identifies two named session storage records, brajesh31-arcade-session-records and brajesh31-publication-reading-list. They are local to browser session semantics. The page's scoped privacy controls remove only the selected keys after confirmation; they do not clear other browser data. Other filters and demonstrations may use component state. Do not describe a local score or reading list as a server-side record.

## 4. Retention and freshness

Source records retain timestamps and statuses. A cached observation can remain usable with a visible stale/unavailable status. Git history may retain previous data long after a current file is replaced. Do not place information needing guaranteed deletion into a public commit. External provider retention and GitHub hosting logs are outside direct project control.

## 5. Integrity and concurrency

The publication process verifies scoped paths and uses fast-forward updates. Concurrent changes affecting inputs require regeneration, not a blind write of old state. Per-file atomic SVG writes do not make a multi-file Git update a transactional database. Review actual commit and validation state.

## 6. Future storage changes

A backend or persistence change requires a defined use case, data classification, threat and privacy review, access control, retention, migration and tests. None is implied by the current architecture. See [privacy](../PRIVACY.md), [security](../SECURITY.md) and [data retention](data/data-retention.md).
