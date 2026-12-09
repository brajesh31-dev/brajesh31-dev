# Research signals

## 1. Scope and meaning

research-signals.json uses schemaVersion, title, developer, github, metrics and visualStatus. Its metric records include metricId, label, value, displayValue, unit, source, scope, measurementPeriod, lastSuccessfulAt, lastAttemptedAt, verificationStatus, status, evidenceUrl and samples. These metadata are essential for interpretation, especially for conceptual or supplied research.

This guide concerns the complete repository data architecture, not only the website. The main README remains protected during the documentation programme.

## 2. Canonical implementation

| Source path | Responsibility |
| --- | --- |
| [profile-system/data/public/research-signals.json](../../profile-system/data/public/research-signals.json) | Public record, curated input or source observation |
| [profile-system/documentation/seo/research-signals.md](../../profile-system/documentation/seo/research-signals.md) | Consumer or canonical reference |
| [world/src/knowledge-data.ts](../../world/src/knowledge-data.ts) | Consumer or canonical reference |

## 3. Contract and change procedure

Inspect the actual JSON field shape and consuming source before changing any data. Identify whether a record is curated, collected or derived, and which producer owns it. Preserve original field types, units, identifier stability and null behavior. Record the exact revision and source observation time; update producer and consumers together rather than manually editing unrelated generated artifacts. Run cached generation only in a disposable checkout; generation may alter controlled README regions. For live collection review credentials, bounded requests and privacy first.

## 4. Acceptance criteria

Check sample scope, values, evidence URL and verification status. Do not infer independent publication or experimental reproducibility.

Compare against the actual source data, run the relevant existing validation and report the tested revision. The data catalog is an inventory, not a claim that every value has been independently verified. External-provider availability may differ from the committed snapshot.

## 5. Related references

See [data index](README.md), [data catalog](data-catalog.md), [data dictionary](data-dictionary.md), [privacy](../../PRIVACY.md), [security](../../SECURITY.md) and [profile documentation](../profile/README.md). Detailed provider and workflow operation belongs to R04; release acceptance belongs to R06.
