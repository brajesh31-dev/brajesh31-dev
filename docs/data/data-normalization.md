# Data normalization

## 1. Scope and meaning

The shared collectors validate types and timestamps before constructing public records. Repository observations distinguish createdAt, updatedAt, pushedAt, languageCheckedAt, visibility, archived, fork and disabled. Keep language bytes distinct from primary-language repository counts. Preserve null/unavailable values and source status. The public inventory has both publicRepositoryCount and eligibleRepositoryCount; neither is the number drawn by a limited visualization.

This guide concerns the complete repository data architecture, not only the website. The main README remains protected during the documentation programme.

## 2. Canonical implementation

| Source path | Responsibility |
| --- | --- |
| [profile-system/generators/analytics/header_sources.py](../../profile-system/generators/analytics/header_sources.py) | Collector or derivation implementation |
| [profile-system/generators/analytics/project_universe.py](../../profile-system/generators/analytics/project_universe.py) | Collector or derivation implementation |
| [profile-system/data/public/project-universe.json](../../profile-system/data/public/project-universe.json) | Public record, curated input or source observation |
| [profile-system/data/public/language-analytics.json](../../profile-system/data/public/language-analytics.json) | Public record, curated input or source observation |

## 3. Contract and change procedure

Inspect the actual JSON field shape and consuming source before changing any data. Identify whether a record is curated, collected or derived, and which producer owns it. Preserve original field types, units, identifier stability and null behavior. Record the exact revision and source observation time; update producer and consumers together rather than manually editing unrelated generated artifacts. Run cached generation only in a disposable checkout; generation may alter controlled README regions. For live collection review credentials, bounded requests and privacy first.

## 4. Acceptance criteria

Check timestamp timezone, integer bounds, filtering, unique repository IDs and consistent denominators. Do not add inferred data when an endpoint fails.

Compare against the actual source data, run the relevant existing validation and report the tested revision. The data catalog is an inventory, not a claim that every value has been independently verified. External-provider availability may differ from the committed snapshot.

## 5. Related references

See [data index](README.md), [data catalog](data-catalog.md), [data dictionary](data-dictionary.md), [privacy](../../PRIVACY.md), [security](../../SECURITY.md) and [profile documentation](../profile/README.md). Detailed provider and workflow operation belongs to R04; release acceptance belongs to R06.
