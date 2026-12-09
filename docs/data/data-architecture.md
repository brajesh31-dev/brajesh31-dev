# Data architecture

## 1. Scope and meaning

Configuration, curated records, observed snapshots, derived public records and browser-local state have separate ownership. The header snapshot is a versioned source observation with eight entries; the engineering and flagship snapshots use distinct contracts. E07 repository data supports later language and GitHub insight views. The website also has a separately generated fallback JSON file. Do not treat Git history as a transactional database.

This guide concerns the complete repository data architecture, not only the website. The main README remains protected during the documentation programme.

## 2. Canonical implementation

| Source path | Responsibility |
| --- | --- |
| [profile-system/data/analytics/status/header-snapshot.json](../../profile-system/data/analytics/status/header-snapshot.json) | Public record, curated input or source observation |
| [profile-system/data/analytics/status/engineering-snapshot.json](../../profile-system/data/analytics/status/engineering-snapshot.json) | Public record, curated input or source observation |
| [profile-system/data/public/project-universe.json](../../profile-system/data/public/project-universe.json) | Public record, curated input or source observation |
| [profile-system/data/public/github-insights.json](../../profile-system/data/public/github-insights.json) | Public record, curated input or source observation |
| [world/public/data/github-profile.json](../../world/public/data/github-profile.json) | Public record, curated input or source observation |

## 3. Contract and change procedure

Inspect the actual JSON field shape and consuming source before changing any data. Identify whether a record is curated, collected or derived, and which producer owns it. Preserve original field types, units, identifier stability and null behavior. Record the exact revision and source observation time; update producer and consumers together rather than manually editing unrelated generated artifacts. Run cached generation only in a disposable checkout; generation may alter controlled README regions. For live collection review credentials, bounded requests and privacy first.

## 4. Acceptance criteria

Keep the producer and each downstream consumer aligned; changes to a derived public record should be made in the owning generator, not manually in unrelated output.

Compare against the actual source data, run the relevant existing validation and report the tested revision. The data catalog is an inventory, not a claim that every value has been independently verified. External-provider availability may differ from the committed snapshot.

## 5. Related references

See [data index](README.md), [data catalog](data-catalog.md), [data dictionary](data-dictionary.md), [privacy](../../PRIVACY.md), [security](../../SECURITY.md) and [profile documentation](../profile/README.md). Detailed provider and workflow operation belongs to R04; release acceptance belongs to R06.
