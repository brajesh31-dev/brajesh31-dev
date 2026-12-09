# Language analytics

## 1. Scope and meaning

language-analytics.json contains totalBytes, languages, primaryLanguages, cohorts, coverage, matrixLimit, latestRepositoryIds and repository records. The generator derives six exhibits from E07 data. Byte totals and primary-language repository counts have different denominators; cohort membership is based on the actual defined cohort unit, not a measured history of code written.

This guide concerns the complete repository data architecture, not only the website. The main README remains protected during the documentation programme.

## 2. Canonical implementation

| Source path | Responsibility |
| --- | --- |
| [profile-system/data/public/language-analytics.json](../../profile-system/data/public/language-analytics.json) | Public record, curated input or source observation |
| [profile-system/generators/sections/language_analytics/generate.py](../../profile-system/generators/sections/language_analytics/generate.py) | Collector or derivation implementation |
| [profile-system/config/layout/language-analytics/design.json](../../profile-system/config/layout/language-analytics/design.json) | Configuration and scope |
| [profile-system/config/layout/project-universe/linguist-colors.json](../../profile-system/config/layout/project-universe/linguist-colors.json) | Configuration and scope |

## 3. Contract and change procedure

Inspect the actual JSON field shape and consuming source before changing any data. Identify whether a record is curated, collected or derived, and which producer owns it. Preserve original field types, units, identifier stability and null behavior. Record the exact revision and source observation time; update producer and consumers together rather than manually editing unrelated generated artifacts. Run cached generation only in a disposable checkout; generation may alter controlled README regions. For live collection review credentials, bounded requests and privacy first.

## 4. Acceptance criteria

Validate totals and zero denominators, ranking, aliases/color mapping, cohort unit and current inventory membership. Language bytes do not establish expertise.

Compare against the actual source data, run the relevant existing validation and report the tested revision. The data catalog is an inventory, not a claim that every value has been independently verified. External-provider availability may differ from the committed snapshot.

## 5. Related references

See [data index](README.md), [data catalog](data-catalog.md), [data dictionary](data-dictionary.md), [privacy](../../PRIVACY.md), [security](../../SECURITY.md) and [profile documentation](../profile/README.md). Detailed provider and workflow operation belongs to R04; release acceptance belongs to R06.
