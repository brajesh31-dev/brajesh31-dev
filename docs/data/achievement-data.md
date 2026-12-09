# Achievement data

## 1. Scope and meaning

Curated hackathon records and supplied badge artwork are distinct from independent credential validation. achievement-milestones.json stores badge source, alt, local and displaySource, counts and Holopin metadata. The separately published Metrics achievement card is not a comprehensive credential record.

This guide concerns the complete repository data architecture, not only the website. The main README remains protected during the documentation programme.

## 2. Canonical implementation

| Source path | Responsibility |
| --- | --- |
| [profile-system/data/achievements/hackathons.json](../../profile-system/data/achievements/hackathons.json) | Public record, curated input or source observation |
| [profile-system/data/public/achievements.json](../../profile-system/data/public/achievements.json) | Public record, curated input or source observation |
| [profile-system/data/public/achievement-milestones.json](../../profile-system/data/public/achievement-milestones.json) | Public record, curated input or source observation |
| [profile-system/generators/sections/achievement_milestones/generate.py](../../profile-system/generators/sections/achievement_milestones/generate.py) | Collector or derivation implementation |

## 3. Contract and change procedure

Inspect the actual JSON field shape and consuming source before changing any data. Identify whether a record is curated, collected or derived, and which producer owns it. Preserve original field types, units, identifier stability and null behavior. Record the exact revision and source observation time; update producer and consumers together rather than manually editing unrelated generated artifacts. Run cached generation only in a disposable checkout; generation may alter controlled README regions. For live collection review credentials, bounded requests and privacy first.

## 4. Acceptance criteria

Check actual supplied wording, asset existence, local/remote classification and evidence. Do not infer prize, issuer or certification from a badge.

Compare against the actual source data, run the relevant existing validation and report the tested revision. The data catalog is an inventory, not a claim that every value has been independently verified. External-provider availability may differ from the committed snapshot.

## 5. Related references

See [data index](README.md), [data catalog](data-catalog.md), [data dictionary](data-dictionary.md), [privacy](../../PRIVACY.md), [security](../../SECURITY.md) and [profile documentation](../profile/README.md). Detailed provider and workflow operation belongs to R04; release acceptance belongs to R06.
