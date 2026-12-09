# Release evidence

## 1. Scope and meaning

The engineering evidence collector retrieves public release and workflow records. engineering-evidence.json has separate arrays for releases and workflows and separate freshness fields. Release entries include repository, tag, name, URL, publishedAt and prerelease. These describe the relevant public repositories, not necessarily the release of this profile ecosystem.

This guide concerns the complete repository data architecture, not only the website. The main README remains protected during the documentation programme.

## 2. Canonical implementation

| Source path | Responsibility |
| --- | --- |
| [profile-system/generators/analytics/engineering_evidence.py](../../profile-system/generators/analytics/engineering_evidence.py) | Collector or derivation implementation |
| [profile-system/data/analytics/status/engineering-snapshot.json](../../profile-system/data/analytics/status/engineering-snapshot.json) | Public record, curated input or source observation |
| [profile-system/data/public/engineering-evidence.json](../../profile-system/data/public/engineering-evidence.json) | Public record, curated input or source observation |

## 3. Contract and change procedure

Inspect the actual JSON field shape and consuming source before changing any data. Identify whether a record is curated, collected or derived, and which producer owns it. Preserve original field types, units, identifier stability and null behavior. Record the exact revision and source observation time; update producer and consumers together rather than manually editing unrelated generated artifacts. Run cached generation only in a disposable checkout; generation may alter controlled README regions. For live collection review credentials, bounded requests and privacy first.

## 4. Acceptance criteria

Confirm repository and tag identity, published date, prerelease state, and actual observation scope. Do not treat a planned tag as published.

Compare against the actual source data, run the relevant existing validation and report the tested revision. The data catalog is an inventory, not a claim that every value has been independently verified. External-provider availability may differ from the committed snapshot.

## 5. Related references

See [data index](README.md), [data catalog](data-catalog.md), [data dictionary](data-dictionary.md), [privacy](../../PRIVACY.md), [security](../../SECURITY.md) and [profile documentation](../profile/README.md). Detailed provider and workflow operation belongs to R04; release acceptance belongs to R06.
