# Contribution analytics

## 1. Scope and meaning

The contribution universe stores daily date/count entries, total, activeDays and from/to. contribution-calendar.json provides calendarWeeks and weekly arrays with distinct date windows. Commit clock and contribution calendar are different sources. Garden and fireflies have a current-year view; other scenes may use a broader observation window. A contribution is not necessarily a commit, and a calendar count is not coding duration.

This guide concerns the complete repository data architecture, not only the website. The main README remains protected during the documentation programme.

## 2. Canonical implementation

| Source path | Responsibility |
| --- | --- |
| [profile-system/data/public/contribution-universe.json](../../profile-system/data/public/contribution-universe.json) | Public record, curated input or source observation |
| [profile-system/data/public/contribution-calendar.json](../../profile-system/data/public/contribution-calendar.json) | Public record, curated input or source observation |
| [profile-system/generators/sections/contribution_universe/generate.py](../../profile-system/generators/sections/contribution_universe/generate.py) | Collector or derivation implementation |
| [profile-system/generators/analytics/header_sources.py](../../profile-system/generators/analytics/header_sources.py) | Collector or derivation implementation |

## 3. Contract and change procedure

Inspect the actual JSON field shape and consuming source before changing any data. Identify whether a record is curated, collected or derived, and which producer owns it. Preserve original field types, units, identifier stability and null behavior. Record the exact revision and source observation time; update producer and consumers together rather than manually editing unrelated generated artifacts. Run cached generation only in a disposable checkout; generation may alter controlled README regions. For live collection review credentials, bounded requests and privacy first.

## 4. Acceptance criteria

Check date ordering, sums, active-day count and exact window. Preserve incomplete/unknown source status and avoid synthetic contributions.

Compare against the actual source data, run the relevant existing validation and report the tested revision. The data catalog is an inventory, not a claim that every value has been independently verified. External-provider availability may differ from the committed snapshot.

## 5. Related references

See [data index](README.md), [data catalog](data-catalog.md), [data dictionary](data-dictionary.md), [privacy](../../PRIVACY.md), [security](../../SECURITY.md) and [profile documentation](../profile/README.md). Detailed provider and workflow operation belongs to R04; release acceptance belongs to R06.
