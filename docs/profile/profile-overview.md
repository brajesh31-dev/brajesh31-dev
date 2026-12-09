# Profile ecosystem overview

Part of the [profile documentation](README.md) for Brajesh Kumar's complete Developer Profile Ecosystem. This guide documents the current main README without changing its content.

## 1. Purpose and scope

A public profile is the presentation layer of a larger engineering system. Its approved composition joins static Markdown, native HTML and theme-specific graphics. The data collectors and generators produce local artifacts; external image providers remain separate dependencies. The companion website is a second presentation surface, not the source of truth for the README.

## 2. Placement and managed ownership

- `HEADER-E03` — observed in the approved README.
- `ABOUT-E04` — observed in the approved README.
- `ENGINEERING-E05` — observed in the approved README.
- `FLAGSHIP-PROJECTS-E06` — observed in the approved README.

The root [README](../../README.md) remains the presentation surface. Existing scheduled writers maintain their approved marker ranges; this guide is not a second composition source. Do not change the profile manually as part of the documentation programme.

## 3. Implementation and update flow

Read the profile from its opening identity through technical evidence and project exhibits. Maintain the difference between a curated profile statement, a measured observation and a demonstration. The README links to a single Developer Universe entry in the project universe; the independent site provides navigation and interactions unavailable in GitHub Markdown.

| Source path | Role in review |
| --- | --- |
| [`README.md`](../../README.md) | Repository integration and context |
| [`profile-system/README.md`](../../profile-system/README.md) | Repository integration and context |
| [`profile-system/ARCHITECTURE.md`](../../profile-system/ARCHITECTURE.md) | Repository integration and context |
| [`profile-system/ASSET_MANIFEST.json`](../../profile-system/ASSET_MANIFEST.json) | Repository integration and context |
| [`profile-system/config/output-ownership.json`](../../profile-system/config/output-ownership.json) | Canonical configuration |
| [`world/src/App.tsx`](../../world/src/App.tsx) | Repository integration and context |

## 4. Visual assets and links

Representative local assets actually referenced in the inspected region (dark/default variants; not a full inventory):

- [`profile-system/generated/header/professional-buttons/portfolio/dark/button.svg`](../../profile-system/generated/header/professional-buttons/portfolio/dark/button.svg)
- [`profile-system/generated/header/professional-buttons/github/dark/button.svg`](../../profile-system/generated/header/professional-buttons/github/dark/button.svg)
- [`profile-system/generated/header/professional-buttons/linkedin/dark/button.svg`](../../profile-system/generated/header/professional-buttons/linkedin/dark/button.svg)
- [`profile-system/generated/header/professional-buttons/youtube/dark/button.svg`](../../profile-system/generated/header/professional-buttons/youtube/dark/button.svg)
- [`profile-system/generated/header/professional-buttons/x/dark/button.svg`](../../profile-system/generated/header/professional-buttons/x/dark/button.svg)
- [`profile-system/generated/header/professional-buttons/medium/dark/button.svg`](../../profile-system/generated/header/professional-buttons/medium/dark/button.svg)
- [`profile-system/generated/header/professional-buttons/ai-atlas/dark/button.svg`](../../profile-system/generated/header/professional-buttons/ai-atlas/dark/button.svg)
- [`profile-system/generated/header/professional-buttons/instagram/dark/button.svg`](../../profile-system/generated/header/professional-buttons/instagram/dark/button.svg)
- [`profile-system/generated/header/professional-buttons/wakatime/dark/button.svg`](../../profile-system/generated/header/professional-buttons/wakatime/dark/button.svg)
- [`profile-system/generated/header/decorations/diamond-divider/dark/divider.svg`](../../profile-system/generated/header/decorations/diamond-divider/dark/divider.svg)
- [`profile-system/generated/header/statistics-badges/github/followers/dark/card.svg`](../../profile-system/generated/header/statistics-badges/github/followers/dark/card.svg)
- [`profile-system/generated/header/statistics-badges/github/repositories/dark/card.svg`](../../profile-system/generated/header/statistics-badges/github/repositories/dark/card.svg)

Use the [asset manifest](../../profile-system/ASSET_MANIFEST.json) and [output ownership](../../profile-system/config/output-ownership.json) to identify the producer before changing any graphic. Preserve original files and legitimate attribution. GitHub chooses theme picture sources; an external embed is a separate dependency.

## 5. Acceptance and maintenance

Preserve section order, original assets, public links and managed markers. Inspect both native GitHub themes. The checked-in profile is not a live browser application.

For a proposed change, inspect the current canonical source, reproduce the relevant cached generation in an isolated checkout if needed, compare output and managed-region differences, and use the repository audit for the exact revision. Do not publish generated changes during this documentation-only phase. See [contribution policy](../../CONTRIBUTING.md), [accessibility](../../ACCESSIBILITY.md) and [security](../../SECURITY.md).

## 6. Boundaries

Do not use generator output changes as evidence of new work or new performance metrics. This document records implementation, not a fresh execution or independent audit. A previous passing workflow applies only to its tested revision.

## 7. Canonical references

- [architecture.md](../../docs/architecture.md)
- [developer-profile.md](../../profile-system/documentation/seo/developer-profile.md)
