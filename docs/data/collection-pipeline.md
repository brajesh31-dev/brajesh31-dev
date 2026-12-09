# Collection pipeline

## 1. Scope and meaning

The six analytics modules perform bounded collection and normalization. header_sources.py implements HTTPS requests, GitHub REST, PR search, GraphQL, WakaTime, optional GitHub Time, registry and downloads. project_universe.py collects the repository inventory and selections. coding_activity.py computes commit-hour and complete-week observations. github_insights.py adds supplemental signals. engineering_evidence.py collects public releases and workflows; flagship_links.py verifies approved destinations.

This guide concerns the complete repository data architecture, not only the website. The main README remains protected during the documentation programme.

## 2. Canonical implementation

| Source path | Responsibility |
| --- | --- |
| [profile-system/generators/analytics/header_sources.py](../../profile-system/generators/analytics/header_sources.py) | Collector or derivation implementation |
| [profile-system/generators/analytics/project_universe.py](../../profile-system/generators/analytics/project_universe.py) | Collector or derivation implementation |
| [profile-system/generators/analytics/coding_activity.py](../../profile-system/generators/analytics/coding_activity.py) | Collector or derivation implementation |
| [profile-system/generators/analytics/github_insights.py](../../profile-system/generators/analytics/github_insights.py) | Collector or derivation implementation |
| [profile-system/generators/analytics/engineering_evidence.py](../../profile-system/generators/analytics/engineering_evidence.py) | Collector or derivation implementation |
| [profile-system/generators/analytics/flagship_links.py](../../profile-system/generators/analytics/flagship_links.py) | Collector or derivation implementation |

## 3. Contract and change procedure

Inspect the actual JSON field shape and consuming source before changing any data. Identify whether a record is curated, collected or derived, and which producer owns it. Preserve original field types, units, identifier stability and null behavior. Record the exact revision and source observation time; update producer and consumers together rather than manually editing unrelated generated artifacts. Run cached generation only in a disposable checkout; generation may alter controlled README regions. For live collection review credentials, bounded requests and privacy first.

## 4. Acceptance criteria

Review pagination bounds, HTTPS destination validation, account scope, optional credentials, normalization and failure handling. Reproduce cached generation first; live calls are not necessary for documentation.

Compare against the actual source data, run the relevant existing validation and report the tested revision. The data catalog is an inventory, not a claim that every value has been independently verified. External-provider availability may differ from the committed snapshot.

## 5. Related references

See [data index](README.md), [data catalog](data-catalog.md), [data dictionary](data-dictionary.md), [privacy](../../PRIVACY.md), [security](../../SECURITY.md) and [profile documentation](../profile/README.md). Detailed provider and workflow operation belongs to R04; release acceptance belongs to R06.
