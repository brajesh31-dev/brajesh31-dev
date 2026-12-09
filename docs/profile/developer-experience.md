# Developer experience and activity

Part of the [profile documentation](README.md) for Brajesh Kumar's complete Developer Profile Ecosystem. This guide documents the current main README without changing its content.

## 1. Purpose and scope

The Developer Experience & Activity section describes recorded developer activity through individual cards and shared data. It is separate from the qualitative About and Engineering content. Coding-duration providers and GitHub activity are not interchangeable.

## 2. Placement and managed ownership

- `HEADER-E03` — observed in the approved README.

The root [README](../../README.md) remains the presentation surface. Existing scheduled writers maintain their approved marker ranges; this guide is not a second composition source. Do not change the profile manually as part of the documentation programme.

## 3. Implementation and update flow

Review the header snapshot and its source state before interpreting cards. Preserve observed dates, source status and missing measurements. Public repositories, followers and stars are counts at collection time, while coding duration needs a configured provider and appropriate time scope.

| Source path | Role in review |
| --- | --- |
| [`profile-system/data/analytics/status/header-snapshot.json`](../../profile-system/data/analytics/status/header-snapshot.json) | Canonical public record or collected snapshot |
| [`profile-system/data/public/developer-activity.json`](../../profile-system/data/public/developer-activity.json) | Canonical public record or collected snapshot |
| [`profile-system/config/layout/header/statistics.json`](../../profile-system/config/layout/header/statistics.json) | Canonical configuration |
| [`profile-system/config/layout/header/dashboards.json`](../../profile-system/config/layout/header/dashboards.json) | Canonical configuration |
| [`profile-system/generators/sections/header/header_cards.py`](../../profile-system/generators/sections/header/header_cards.py) | Generation or publication implementation |

## 4. Visual assets and links

Representative local assets actually referenced in the inspected region (dark/default variants; not a full inventory):

- [`profile-system/generated/header/statistics-badges/github/followers/dark/card.svg`](../../profile-system/generated/header/statistics-badges/github/followers/dark/card.svg)
- [`profile-system/generated/header/statistics-badges/github/repositories/dark/card.svg`](../../profile-system/generated/header/statistics-badges/github/repositories/dark/card.svg)
- [`profile-system/generated/header/statistics-badges/github/profile-views/dark/card.svg`](../../profile-system/generated/header/statistics-badges/github/profile-views/dark/card.svg)
- [`profile-system/generated/header/statistics-badges/github/total-stars/dark/card.svg`](../../profile-system/generated/header/statistics-badges/github/total-stars/dark/card.svg)
- [`profile-system/generated/header/statistics-badges/github/contributions/dark/card.svg`](../../profile-system/generated/header/statistics-badges/github/contributions/dark/card.svg)
- [`profile-system/generated/header/statistics-badges/github/pull-requests/dark/card.svg`](../../profile-system/generated/header/statistics-badges/github/pull-requests/dark/card.svg)
- [`profile-system/generated/header/statistics-badges/developer-activity/wakatime/dark/card.svg`](../../profile-system/generated/header/statistics-badges/developer-activity/wakatime/dark/card.svg)
- [`profile-system/generated/header/statistics-badges/developer-activity/github-since/dark/card.svg`](../../profile-system/generated/header/statistics-badges/developer-activity/github-since/dark/card.svg)
- [`profile-system/generated/header/statistics-badges/developer-activity/github-time/dark/card.svg`](../../profile-system/generated/header/statistics-badges/developer-activity/github-time/dark/card.svg)
- [`profile-system/generated/header/dashboards/engineering-impact/dark/dashboard.svg`](../../profile-system/generated/header/dashboards/engineering-impact/dark/dashboard.svg)
- [`profile-system/generated/header/dashboards/impact-in-production/dark/dashboard.svg`](../../profile-system/generated/header/dashboards/impact-in-production/dark/dashboard.svg)
- [`profile-system/generated/header/dashboards/project-performance/dark/dashboard.svg`](../../profile-system/generated/header/dashboards/project-performance/dark/dashboard.svg)

Use the [asset manifest](../../profile-system/ASSET_MANIFEST.json) and [output ownership](../../profile-system/config/output-ownership.json) to identify the producer before changing any graphic. Preserve original files and legitimate attribution. GitHub chooses theme picture sources; an external embed is a separate dependency.

## 5. Acceptance and maintenance

Check cards and public JSON agree with source and status; verify missing values are not turned into zero. Test theme readability and accessible text.

For a proposed change, inspect the current canonical source, reproduce the relevant cached generation in an isolated checkout if needed, compare output and managed-region differences, and use the repository audit for the exact revision. Do not publish generated changes during this documentation-only phase. See [contribution policy](../../CONTRIBUTING.md), [accessibility](../../ACCESSIBILITY.md) and [security](../../SECURITY.md).

## 6. Boundaries

No employment tenure, all-time coding duration or proficiency score may be inferred from these cards. This document records implementation, not a fresh execution or independent audit. A previous passing workflow applies only to its tested revision.

## 7. Canonical references

- [developer-activity.md](../../profile-system/documentation/seo/developer-activity.md)
- [header-sources.md](../../profile-system/documentation/integrations/header-sources.md)
