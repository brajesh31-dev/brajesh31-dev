# Metric limitations

## 1. Scope and meaning

Keep quantitative observations, curated project claims, visual metaphors, provider counters and demonstration states distinct. A source marked current reflects the collector's recorded state, not continuous uptime. Contribution count, language bytes, download counts and coding duration are not interchangeable. Website status does not have an independent latency or uptime dataset.

This guide concerns the complete repository data architecture, not only the website. The main README remains protected during the documentation programme.

## 2. Canonical implementation

| Source path | Responsibility |
| --- | --- |
| [profile-system/data/analytics/status/header-snapshot.json](../../profile-system/data/analytics/status/header-snapshot.json) | Public record, curated input or source observation |
| [profile-system/data/public/production-metrics.json](../../profile-system/data/public/production-metrics.json) | Public record, curated input or source observation |
| [profile-system/data/public/research-signals.json](../../profile-system/data/public/research-signals.json) | Public record, curated input or source observation |
| [world/site-information/website-status.ts](../../world/site-information/website-status.ts) | Consumer or canonical reference |

## 3. Contract and change procedure

Inspect the actual JSON field shape and consuming source before changing any data. Identify whether a record is curated, collected or derived, and which producer owns it. Preserve original field types, units, identifier stability and null behavior. Record the exact revision and source observation time; update producer and consumers together rather than manually editing unrelated generated artifacts. Run cached generation only in a disposable checkout; generation may alter controlled README regions. For live collection review credentials, bounded requests and privacy first.

## 4. Acceptance criteria

Review every numerical claim for unit, denominator, provenance, time, status and missing-value behavior. Preserve uncertainty rather than filling unknowns.

Compare against the actual source data, run the relevant existing validation and report the tested revision. The data catalog is an inventory, not a claim that every value has been independently verified. External-provider availability may differ from the committed snapshot.

## 5. Related references

See [data index](README.md), [data catalog](data-catalog.md), [data dictionary](data-dictionary.md), [privacy](../../PRIVACY.md), [security](../../SECURITY.md) and [profile documentation](../profile/README.md). Detailed provider and workflow operation belongs to R04; release acceptance belongs to R06.
