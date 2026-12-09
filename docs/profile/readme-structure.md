# README structure and managed regions

Part of the [profile documentation](README.md) for Brajesh Kumar's complete Developer Profile Ecosystem. This guide documents the current main README without changing its content.

## 1. Purpose and scope

The order of managed regions follows the actual README, including E14.2 before E14.1 and nested E17.1 within E17. Enhancement numbers are identifiers, not page numbers. Unmanaged connection and closing text also exist outside the markers.

## 2. Placement and managed ownership

- `HEADER-E03` — observed in the approved README.
- `ABOUT-E04` — observed in the approved README.
- `ENGINEERING-E05` — observed in the approved README.
- `FLAGSHIP-PROJECTS-E06` — observed in the approved README.
- `PROJECT-UNIVERSE-E07` — observed in the approved README.
- `CODING-ACTIVITY-E08` — observed in the approved README.
- `LANGUAGE-ANALYTICS-E09` — observed in the approved README.
- `GITHUB-INSIGHTS-E10` — observed in the approved README.
- `CONTRIBUTION-UNIVERSE-E11` — observed in the approved README.
- `ACHIEVEMENT-MILESTONES-E12` — observed in the approved README.
- `TECHNICAL-EXPERTISE-E13` — observed in the approved README.
- `ENGINEERING-JOURNAL-E14` — observed in the approved README.
- `PUBLICATION-LIBRARY-E14.2` — observed in the approved README.
- `RESEARCH-OBSERVATORY-E14.1` — observed in the approved README.
- `HACKATHON-HALL-E14.3` — observed in the approved README.
- `DEVELOPER-ODYSSEY-E15` — observed in the approved README.
- `DEVELOPER-WORLD-E16` — observed in the approved README.
- `DEVELOPER-PLAYGROUND-E17` — observed in the approved README.
- `QUOTE-LOUNGE-E17.1` — observed in the approved README.
- `VISITOR-GATEWAY-E18` — observed in the approved README.
- `ENGINEERING-TOGETHER-E20` — observed in the approved README.

The root [README](../../README.md) remains the presentation surface. Existing scheduled writers maintain their approved marker ranges; this guide is not a second composition source. Do not change the profile manually as part of the documentation programme.

## 3. Implementation and update flow

A region start and end must stay paired. Preserve the nested journal and quote-lounge boundaries; an inner region must not be treated as a top-level replacement. A scoped publisher should modify only its allowed ranges. Existing footer and professional identity are not free-form regeneration targets.

| Source path | Role in review |
| --- | --- |
| [`README.md`](../../README.md) | Repository integration and context |
| [`profile-system/generators/sections/header/header_readme.py`](../../profile-system/generators/sections/header/header_readme.py) | Generation or publication implementation |
| [`profile-system/generators/utilities/publish-header.sh`](../../profile-system/generators/utilities/publish-header.sh) | Generation or publication implementation |
| [`profile-system/validation/checks/validate_header_scope.py`](../../profile-system/validation/checks/validate_header_scope.py) | Validation implementation |
| [`profile-system/validation/checks/validate_readme_integration.py`](../../profile-system/validation/checks/validate_readme_integration.py) | Validation implementation |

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

Compare marker counts and order, check the managed-region diff, and examine the full rendered profile for duplicate headings, broken images and links.

For a proposed change, inspect the current canonical source, reproduce the relevant cached generation in an isolated checkout if needed, compare output and managed-region differences, and use the repository audit for the exact revision. Do not publish generated changes during this documentation-only phase. See [contribution policy](../../CONTRIBUTING.md), [accessibility](../../ACCESSIBILITY.md) and [security](../../SECURITY.md).

## 6. Boundaries

Do not renumber, relocate or remove markers based on a presumed chronological enhancement order. This document records implementation, not a fresh execution or independent audit. A previous passing workflow applies only to its tested revision.

## 7. Canonical references

- [profile-readme-validation.md](../../docs/profile-readme-validation.md)
- [ENHANCEMENT_TRACKER.md](../../profile-system/ENHANCEMENT_TRACKER.md)
