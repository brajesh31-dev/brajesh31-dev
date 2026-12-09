# Data schemas and validation

## 1. Scope and meaning

The checked-in header-snapshot.schema.json declares JSON Schema draft 2020-12, version 1 and exactly eight required source records: github, pullRequests, graphql, wakatime, githubTime, views, registry, downloads. Each source requires source, status, lastAttemptedAt, lastSuccessfulAt, errorCategory and data; date/error/data may be null as specified. Other records use code-defined structures and mixed version/schemaVersion fields; the header schema is not a universal schema.

This guide concerns the complete repository data architecture, not only the website. The main README remains protected during the documentation programme.

## 2. Canonical implementation

| Source path | Responsibility |
| --- | --- |
| [profile-system/validation/schemas/header-snapshot.schema.json](../../profile-system/validation/schemas/header-snapshot.schema.json) | Consumer or canonical reference |
| [profile-system/data/analytics/status/header-snapshot.json](../../profile-system/data/analytics/status/header-snapshot.json) | Public record, curated input or source observation |
| [profile-system/validation/checks/validate_readme_integration.py](../../profile-system/validation/checks/validate_readme_integration.py) | Consumer or canonical reference |

## 3. Contract and change procedure

Inspect the actual JSON field shape and consuming source before changing any data. Identify whether a record is curated, collected or derived, and which producer owns it. Preserve original field types, units, identifier stability and null behavior. Record the exact revision and source observation time; update producer and consumers together rather than manually editing unrelated generated artifacts. Run cached generation only in a disposable checkout; generation may alter controlled README regions. For live collection review credentials, bounded requests and privacy first.

## 4. Acceptance criteria

Validate required keys, allowed status values and actual type constraints. For other datasets inspect consumers and tests. Never claim every public JSON has a standalone formal schema.

Compare against the actual source data, run the relevant existing validation and report the tested revision. The data catalog is an inventory, not a claim that every value has been independently verified. External-provider availability may differ from the committed snapshot.

## 5. Related references

See [data index](README.md), [data catalog](data-catalog.md), [data dictionary](data-dictionary.md), [privacy](../../PRIVACY.md), [security](../../SECURITY.md) and [profile documentation](../profile/README.md). Detailed provider and workflow operation belongs to R04; release acceptance belongs to R06.
