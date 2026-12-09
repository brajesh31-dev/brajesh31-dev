# GitHub and open-source activity

Part of the [profile documentation](README.md) for Brajesh Kumar's complete Developer Profile Ecosystem. This guide documents the current main README without changing its content.

## 1. Purpose and scope

GitHub & Open-Source Activity presents profile and repository observations in the header. These metrics are a public engineering snapshot, not an independent assessment of contribution quality. Repository stars, followers and package measurements have distinct definitions.

## 2. Placement and managed ownership

- `HEADER-E03` — observed in the approved README.

The root [README](../../README.md) remains the presentation surface. Existing scheduled writers maintain their approved marker ranges; this guide is not a second composition source. Do not change the profile manually as part of the documentation programme.

## 3. Implementation and update flow

Use normalized public data and keep repository eligibility explicit. npm downloads and release evidence belong to their recorded source windows. When a collection fails, retain the documented last successful record with its status instead of silently declaring it fresh.

| Source path | Role in review |
| --- | --- |
| [`profile-system/data/analytics/status/header-snapshot.json`](../../profile-system/data/analytics/status/header-snapshot.json) | Canonical public record or collected snapshot |
| [`profile-system/data/analytics/status/engineering-snapshot.json`](../../profile-system/data/analytics/status/engineering-snapshot.json) | Canonical public record or collected snapshot |
| [`profile-system/data/public/github-statistics.json`](../../profile-system/data/public/github-statistics.json) | Canonical public record or collected snapshot |
| [`profile-system/config/layout/header/statistics.json`](../../profile-system/config/layout/header/statistics.json) | Canonical configuration |
| [`profile-system/config/integrations/npm.json`](../../profile-system/config/integrations/npm.json) | Canonical configuration |

## 4. Visual assets and links

Representative local assets actually referenced in the inspected region (dark/default variants; not a full inventory):

- [`profile-system/generated/header/statistics-badges/github/followers/dark/card.svg`](../../profile-system/generated/header/statistics-badges/github/followers/dark/card.svg)
- [`profile-system/generated/header/statistics-badges/github/repositories/dark/card.svg`](../../profile-system/generated/header/statistics-badges/github/repositories/dark/card.svg)
- [`profile-system/generated/header/statistics-badges/github/profile-views/dark/card.svg`](../../profile-system/generated/header/statistics-badges/github/profile-views/dark/card.svg)
- [`profile-system/generated/header/statistics-badges/github/total-stars/dark/card.svg`](../../profile-system/generated/header/statistics-badges/github/total-stars/dark/card.svg)
- [`profile-system/generated/header/statistics-badges/github/contributions/dark/card.svg`](../../profile-system/generated/header/statistics-badges/github/contributions/dark/card.svg)
- [`profile-system/generated/header/statistics-badges/github/pull-requests/dark/card.svg`](../../profile-system/generated/header/statistics-badges/github/pull-requests/dark/card.svg)

Use the [asset manifest](../../profile-system/ASSET_MANIFEST.json) and [output ownership](../../profile-system/config/output-ownership.json) to identify the producer before changing any graphic. Preserve original files and legitimate attribution. GitHub chooses theme picture sources; an external embed is a separate dependency.

## 5. Acceptance and maintenance

Compare values to their canonical public records; check the intended repository filters, timestamps, labels and outbound evidence links.

For a proposed change, inspect the current canonical source, reproduce the relevant cached generation in an isolated checkout if needed, compare output and managed-region differences, and use the repository audit for the exact revision. Do not publish generated changes during this documentation-only phase. See [contribution policy](../../CONTRIBUTING.md), [accessibility](../../ACCESSIBILITY.md) and [security](../../SECURITY.md).

## 6. Boundaries

Avoid claiming every repository, release or download belongs to this single profile repository. This document records implementation, not a fresh execution or independent audit. A previous passing workflow applies only to its tested revision.

## 7. Canonical references

- [github-statistics.md](../../profile-system/documentation/seo/github-statistics.md)
- [published-packages.md](../../profile-system/documentation/engineering/published-packages.md)
- [public-releases.md](../../profile-system/documentation/engineering/public-releases.md)
