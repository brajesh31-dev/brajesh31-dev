# Recently updated projects

Part of the [profile documentation](README.md) for Brajesh Kumar's complete Developer Profile Ecosystem. This guide documents the current main README without changing its content.

## 1. Purpose and scope

Recently Updated Projects is an ordered header view of the collected repository observations. It is not the same as latest-created repositories in the project universe or the curated flagship list.

## 2. Placement and managed ownership

- `HEADER-E03` — observed in the approved README.

The root [README](../../README.md) remains the presentation surface. Existing scheduled writers maintain their approved marker ranges; this guide is not a second composition source. Do not change the profile manually as part of the documentation programme.

## 3. Implementation and update flow

Use the recent-activity configuration and latest-repositories public representation. Inspect the actual sort field and selection criteria in the producer before changing the list. Keep links and dates attached to the corresponding repository rather than to an unrelated cached graphic.

| Source path | Role in review |
| --- | --- |
| [`profile-system/config/layout/header/recent-activity.json`](../../profile-system/config/layout/header/recent-activity.json) | Canonical configuration |
| [`profile-system/data/public/latest-repositories.json`](../../profile-system/data/public/latest-repositories.json) | Canonical public record or collected snapshot |
| [`profile-system/generators/sections/header/header_cards.py`](../../profile-system/generators/sections/header/header_cards.py) | Generation or publication implementation |
| [`profile-system/generators/sections/header/header_public.py`](../../profile-system/generators/sections/header/header_public.py) | Generation or publication implementation |

## 4. Visual assets and links

Representative local assets actually referenced in the inspected region (dark/default variants; not a full inventory):

- [`profile-system/generated/header/recent-activity/repository-cards/slot-1/dark/repository.svg`](../../profile-system/generated/header/recent-activity/repository-cards/slot-1/dark/repository.svg)
- [`profile-system/generated/header/recent-activity/repository-cards/slot-2/dark/repository.svg`](../../profile-system/generated/header/recent-activity/repository-cards/slot-2/dark/repository.svg)
- [`profile-system/generated/header/recent-activity/repository-cards/slot-3/dark/repository.svg`](../../profile-system/generated/header/recent-activity/repository-cards/slot-3/dark/repository.svg)

Use the [asset manifest](../../profile-system/ASSET_MANIFEST.json) and [output ownership](../../profile-system/config/output-ownership.json) to identify the producer before changing any graphic. Preserve original files and legitimate attribution. GitHub chooses theme picture sources; an external embed is a separate dependency.

## 5. Acceptance and maintenance

Verify eligible public entries, ordering, no duplicates, link targets and agreement between card text and public records. Check behavior if fewer records are available.

For a proposed change, inspect the current canonical source, reproduce the relevant cached generation in an isolated checkout if needed, compare output and managed-region differences, and use the repository audit for the exact revision. Do not publish generated changes during this documentation-only phase. See [contribution policy](../../CONTRIBUTING.md), [accessibility](../../ACCESSIBILITY.md) and [security](../../SECURITY.md).

## 6. Boundaries

Do not label a recently pushed repository as newly created unless creation data supports it. This document records implementation, not a fresh execution or independent audit. A previous passing workflow applies only to its tested revision.

## 7. Canonical references

- [latest-repositories.md](../../profile-system/documentation/seo/latest-repositories.md)
- [E03-generation.md](../../profile-system/documentation/sections/header/E03-generation.md)
