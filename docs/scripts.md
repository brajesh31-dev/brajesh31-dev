# Generator and maintenance commands

Run profile generation only in an isolated, disposable checkout while the main README is protected. Generation may write public records, SVGs, documentation, manifest and controlled README sections. Never run the CI publisher as a local preview command.

## Current repeat-generation sequence

From the repository root:

```sh
python3 -B profile-system/generators/sections/header/generate.py
python3 -B profile-system/generators/sections/about/generate.py
python3 -B profile-system/generators/sections/engineering/generate.py
python3 -B profile-system/generators/sections/flagship/generate.py
python3 -B profile-system/generators/sections/project_universe/generate.py
python3 -B profile-system/generators/sections/coding_activity/generate.py
python3 -B profile-system/generators/sections/language_analytics/generate.py
python3 -B profile-system/generators/sections/github_insights/generate.py
python3 -B profile-system/generators/sections/contribution_universe/generate.py
python3 -B profile-system/generators/sections/achievement_milestones/generate.py
```

The above is the sequence in verify_repeat_generation.py. Default/offline rendering uses one committed snapshot. The live publication script uses --live where supported and --refresh-avatar for About. The hero, professional status and technical expertise have separate entry points but are not additional steps in this repeat sequence.

## Auxiliary scripts

| Source | Role |
| --- | --- |
| [refresh-journal.mjs](../profile-system/scripts/refresh-journal.mjs) | Medium feed and journal artwork refresh |
| [generate-public-data.mjs](../scripts/developer-universe/generate-public-data.mjs) | Website public fallback |
| [publish-profile-files.sh](../scripts/publish-profile-files.sh) | Independent output publishing |
| [publish-header.sh](../profile-system/generators/utilities/publish-header.sh) | Internal producer sequence, scoped validation and CI publication |
| [recolor_blue.py](../scripts/recolor_blue.py) | Existing artwork maintenance utility; inspect exact input/output before running |

The internal publisher resets its disposable CI checkout and pushes fast-forward commits. Do not use it in a working directory containing uncommitted changes.

## Verification

Use the exact audit setup for Python, Pillow, Node and isolated Playwright. The checks include SVG, path, README integration, publishing tests, repeat generation, browser routes and external resources. See [installation](installation.md), [development](development.md) and [regeneration](../profile-system/documentation/maintenance/regeneration.md). No check is asserted to have run in this documentation-only phase.
