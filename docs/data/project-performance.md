# Project and production metrics

## 1. Scope and meaning

Curated project performance and production records have separate public representations. A metric must have a documented source, scope, unit, time period and verification state where present. Flagship descriptions and demonstrations do not themselves establish performance or production deployment.

This guide concerns the complete repository data architecture, not only the website. The main README remains protected during the documentation programme.

## 2. Canonical implementation

| Source path | Responsibility |
| --- | --- |
| [profile-system/data/projects/engineering-performance.json](../../profile-system/data/projects/engineering-performance.json) | Public record, curated input or source observation |
| [profile-system/data/projects/production-metrics.json](../../profile-system/data/projects/production-metrics.json) | Public record, curated input or source observation |
| [profile-system/data/public/project-performance.json](../../profile-system/data/public/project-performance.json) | Public record, curated input or source observation |
| [profile-system/data/public/production-metrics.json](../../profile-system/data/public/production-metrics.json) | Public record, curated input or source observation |
| [profile-system/data/public/flagship-projects.json](../../profile-system/data/public/flagship-projects.json) | Public record, curated input or source observation |

## 3. Contract and change procedure

Inspect the actual JSON field shape and consuming source before changing any data. Identify whether a record is curated, collected or derived, and which producer owns it. Preserve original field types, units, identifier stability and null behavior. Record the exact revision and source observation time; update producer and consumers together rather than manually editing unrelated generated artifacts. Run cached generation only in a disposable checkout; generation may alter controlled README regions. For live collection review credentials, bounded requests and privacy first.

## 4. Acceptance criteria

Preserve supplied values and limitations. Never fill missing measures, invent benchmarks or claim clinical efficacy. Check project-specific documentation.

Compare against the actual source data, run the relevant existing validation and report the tested revision. The data catalog is an inventory, not a claim that every value has been independently verified. External-provider availability may differ from the committed snapshot.

## 5. Related references

See [data index](README.md), [data catalog](data-catalog.md), [data dictionary](data-dictionary.md), [privacy](../../PRIVACY.md), [security](../../SECURITY.md) and [profile documentation](../profile/README.md). Detailed provider and workflow operation belongs to R04; release acceptance belongs to R06.
