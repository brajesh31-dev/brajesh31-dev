# Developer passport

Part of the [profile documentation](README.md) for Brajesh Kumar's complete Developer Profile Ecosystem. This guide documents the current main README without changing its content.

## 1. Purpose and scope

The Developer Passport is a themed visual identity artifact within the About section. It is a portfolio metaphor, not an official identity document or credential.

## 2. Placement and managed ownership

- `ABOUT-E04` — observed in the approved README.

The root [README](../../README.md) remains the presentation surface. Existing scheduled writers maintain their approved marker ranges; this guide is not a second composition source. Do not change the profile manually as part of the documentation programme.

## 3. Implementation and update flow

Keep curated identity fields aligned with the developer configuration and public passport record. Reuse the existing passport layout, linked destinations and paired variants. Review privacy before adding any personal detail; do not derive identity data from a visual alone.

| Source path | Role in review |
| --- | --- |
| [`profile-system/data/public/developer-passport.json`](../../profile-system/data/public/developer-passport.json) | Canonical public record or collected snapshot |
| [`profile-system/config/identity/developer.json`](../../profile-system/config/identity/developer.json) | Canonical configuration |
| [`profile-system/config/layout/about/about-section.json`](../../profile-system/config/layout/about/about-section.json) | Canonical configuration |
| [`profile-system/generators/sections/about/about_art.py`](../../profile-system/generators/sections/about/about_art.py) | Generation or publication implementation |

## 4. Visual assets and links

Representative local assets actually referenced in the inspected region (dark/default variants; not a full inventory):

- [`profile-system/generated/about/developer-passport/dark/passport.svg`](../../profile-system/generated/about/developer-passport/dark/passport.svg)

Use the [asset manifest](../../profile-system/ASSET_MANIFEST.json) and [output ownership](../../profile-system/config/output-ownership.json) to identify the producer before changing any graphic. Preserve original files and legitimate attribution. GitHub chooses theme picture sources; an external embed is a separate dependency.

## 5. Acceptance and maintenance

Check label accuracy, source correspondence, theme readability and alternative text. Preserve existing identity and artwork.

For a proposed change, inspect the current canonical source, reproduce the relevant cached generation in an isolated checkout if needed, compare output and managed-region differences, and use the repository audit for the exact revision. Do not publish generated changes during this documentation-only phase. See [contribution policy](../../CONTRIBUTING.md), [accessibility](../../ACCESSIBILITY.md) and [security](../../SECURITY.md).

## 6. Boundaries

No passport number, government-issued status or sensitive identifier is represented or required. This document records implementation, not a fresh execution or independent audit. A previous passing workflow applies only to its tested revision.

## 7. Canonical references

- [developer-passport.md](../../profile-system/documentation/sections/about/developer-passport.md)
- [developer-passport.md](../../profile-system/documentation/seo/developer-passport.md)
