# Internal generation pipeline

## Inputs and order

The actual publish-header.sh executes ten sections in order: header, about, engineering, flagship, project_universe, coding_activity, language_analytics, github_insights, contribution_universe and achievement_milestones. Header uses live collection, About refreshes the avatar, Engineering/Flagship/Project Universe/Coding/Language/Insights use their documented live flags; E11 contribution and achievement use default invocation. Inspect the current script for exact arguments.

| Stage | Input or output |
| --- | --- |
| Header | Source snapshot, statistics, buttons, dashboard and recent cards |
| About | Shared header and identity, cached/avatar resource, identity/passport/mindset/Mixtape |
| Engineering | Shared inventory, evidence and preserved original content |
| Flagship | Curated project records and approved destination verification |
| Project universe | Normalized public repository inventory, themed scenes |
| Coding activity | Commit-hour and weekly contribution observations |
| Language analytics | Shared repository inventory and language byte derivation |
| GitHub insights | Shared observations and supplemental evidence |
| Contribution universe | Derived daily contribution calendar and internal scenes |
| Achievements | Original badge records and gallery |

## Validation and publication

The publisher runs the associated ten unit test suites, scope validation, README integration and asset path audit before publishing. It uses a disposable CI checkout, authorized author/committer metadata and fast-forward commits. Concurrent website-only changes may be replayed with validation; other changed inputs require regeneration from current main. The independent owner map prevents competing writes.

The offline repeat-generation check runs the same ten default-mode generators from a fixed committed input snapshot; external changes are not expected to be byte-identical. It is not a live provider test.

See [publisher source](../../generators/utilities/publish-header.sh), [repeat generation](../../validation/checks/verify_repeat_generation.py), [ownership](../../config/output-ownership.json) and [regeneration](../maintenance/regeneration.md). No publication is authorized by this guide.
