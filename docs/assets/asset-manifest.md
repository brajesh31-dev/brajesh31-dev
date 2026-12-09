# Asset manifest and registration

## Structure and contract

The canonical [ASSET_MANIFEST.json](../../profile-system/ASSET_MANIFEST.json) has version 1 and 292 asset records at inspection. Older entries declare section explicitly while some later records use subsection identifiers without section. Do not assume uniform optional metadata. Each record describes a registered output, not all repository assets.

| Field | Role |
| --- | --- |
| id | Stable registered identifier |
| section / subsection / name | Logical grouping where present |
| theme | Registered variant |
| path | Output relative to profile-system/ |
| generator | Producer relative to profile-system/ |
| configuration | Referenced input configuration |
| format / dimensions | File format and canvas geometry |
| animation | Declared CSS or SMIL behavior |
| accessibility | Declared accessibility features |
| external_runtime_dependencies | Declared per-asset external dependencies |
| status | Recorded implementation state |

## Actual manifest grouping

| Generator | Records |
| --- | ---: |
| [generators/sections/header/hero-banner/generate.py](../../profile-system/generators/sections/header/hero-banner/generate.py) | 2 |
| [generators/sections/header/professional-status/generate.py](../../profile-system/generators/sections/header/professional-status/generate.py) | 2 |
| [generators/sections/project_universe/generate.py](../../profile-system/generators/sections/project_universe/generate.py) | 14 |
| [generators/sections/technical_expertise/generate.py](../../profile-system/generators/sections/technical_expertise/generate.py) | 2 |
| [generators/sections/header/generate.py](../../profile-system/generators/sections/header/generate.py) | 66 |
| [generators/sections/about/generate.py](../../profile-system/generators/sections/about/generate.py) | 16 |
| [generators/sections/engineering/generate.py](../../profile-system/generators/sections/engineering/generate.py) | 40 |
| [generators/sections/flagship/generate.py](../../profile-system/generators/sections/flagship/generate.py) | 72 |
| [generators/sections/coding_activity/generate.py](../../profile-system/generators/sections/coding_activity/generate.py) | 8 |
| [generators/sections/language_analytics/generate.py](../../profile-system/generators/sections/language_analytics/generate.py) | 14 |
| [generators/sections/github_insights/generate.py](../../profile-system/generators/sections/github_insights/generate.py) | 44 |
| [generators/sections/contribution_universe/generate.py](../../profile-system/generators/sections/contribution_universe/generate.py) | 12 |

## Maintenance and acceptance

Inspect the producer's registration logic, confirm stable IDs and actual file paths, and preserve precise configuration and accessibility metadata. Review all theme variants. Independent workflow outputs have their own ownership map and need not be in this manifest. A manifest declaration is not proof of accessibility, provider availability or licensing clearance. Check actual file paths, SVG validation and browser behavior independently. See [inventory](asset-inventory.md) and [output ownership](../../profile-system/config/output-ownership.json). Generate only in a disposable checkout while the main README is protected.
