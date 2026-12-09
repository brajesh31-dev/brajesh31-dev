# Data provenance and evidence

## 1. Scope and meaning

A record may be curated by the maintainer, collected from an external provider, derived from a public inventory or rendered as conceptual art. These categories are not interchangeable. Source observations retain provider, status, last attempt, last success and error category where defined. Research signals also include scope, period and evidenceUrl. A public destination can be non-public at verification time without establishing an outage.

This guide concerns the complete repository data architecture, not only the website. The main README remains protected during the documentation programme.

## 2. Canonical implementation

| Source path | Responsibility |
| --- | --- |
| [profile-system/data/analytics/status/header-snapshot.json](../../profile-system/data/analytics/status/header-snapshot.json) | Public record, curated input or source observation |
| [profile-system/data/analytics/status/flagship-links.json](../../profile-system/data/analytics/status/flagship-links.json) | Public record, curated input or source observation |
| [profile-system/data/public/research-signals.json](../../profile-system/data/public/research-signals.json) | Public record, curated input or source observation |
| [profile-system/data/public/engineering-evidence.json](../../profile-system/data/public/engineering-evidence.json) | Public record, curated input or source observation |

## 3. Contract and change procedure

Inspect the actual JSON field shape and consuming source before changing any data. Identify whether a record is curated, collected or derived, and which producer owns it. Preserve original field types, units, identifier stability and null behavior. Record the exact revision and source observation time; update producer and consumers together rather than manually editing unrelated generated artifacts. Run cached generation only in a disposable checkout; generation may alter controlled README regions. For live collection review credentials, bounded requests and privacy first.

## 4. Acceptance criteria

Trace each visible claim to exact source and time; retain the original interpretation of curated or illustrative material. Do not promote a supplied claim into independently verified evidence.

Compare against the actual source data, run the relevant existing validation and report the tested revision. The data catalog is an inventory, not a claim that every value has been independently verified. External-provider availability may differ from the committed snapshot.

## 5. Related references

See [data index](README.md), [data catalog](data-catalog.md), [data dictionary](data-dictionary.md), [privacy](../../PRIVACY.md), [security](../../SECURITY.md) and [profile documentation](../profile/README.md). Detailed provider and workflow operation belongs to R04; release acceptance belongs to R06.
