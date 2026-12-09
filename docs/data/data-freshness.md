# Freshness and fallback states

## 1. Scope and meaning

Header source status values are current, failed, pending_setup, not_configured, unavailable and live_badge. Last attempt and last success are separate. The project universe records generatedAt, lastSuccessfulRefresh and cached. Coding activity uses separate clock and weather status records. A failed refresh can preserve previously collected observations; a successful workflow may still contain retained or unconfigured source data.

This guide concerns the complete repository data architecture, not only the website. The main README remains protected during the documentation programme.

## 2. Canonical implementation

| Source path | Responsibility |
| --- | --- |
| [profile-system/data/analytics/status/header-snapshot.json](../../profile-system/data/analytics/status/header-snapshot.json) | Public record, curated input or source observation |
| [profile-system/data/public/project-universe.json](../../profile-system/data/public/project-universe.json) | Public record, curated input or source observation |
| [profile-system/data/public/coding-activity.json](../../profile-system/data/public/coding-activity.json) | Public record, curated input or source observation |
| [profile-system/generators/analytics/header_sources.py](../../profile-system/generators/analytics/header_sources.py) | Collector or derivation implementation |

## 3. Contract and change procedure

Inspect the actual JSON field shape and consuming source before changing any data. Identify whether a record is curated, collected or derived, and which producer owns it. Preserve original field types, units, identifier stability and null behavior. Record the exact revision and source observation time; update producer and consumers together rather than manually editing unrelated generated artifacts. Run cached generation only in a disposable checkout; generation may alter controlled README regions. For live collection review credentials, bounded requests and privacy first.

## 4. Acceptance criteria

Show source-specific dates, status and limits. Never use workflow completion as provider uptime or substitute zero for missing values.

Compare against the actual source data, run the relevant existing validation and report the tested revision. The data catalog is an inventory, not a claim that every value has been independently verified. External-provider availability may differ from the committed snapshot.

## 5. Related references

See [data index](README.md), [data catalog](data-catalog.md), [data dictionary](data-dictionary.md), [privacy](../../PRIVACY.md), [security](../../SECURITY.md) and [profile documentation](../profile/README.md). Detailed provider and workflow operation belongs to R04; release acceptance belongs to R06.
