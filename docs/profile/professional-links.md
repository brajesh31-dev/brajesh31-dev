# Professional link cards

Part of the [profile documentation](README.md) for Brajesh Kumar's complete Developer Profile Ecosystem. This guide documents the current main README without changing its content.

## 1. Purpose and scope

The nine professional cards connect Portfolio, GitHub, LinkedIn, YouTube, X, Medium, AI Atlas, Instagram and WakaTime. Native links wrap themed graphics so the destination is not merely decorative text. The canonical current GitHub identity is brajesh31-dev, and WakaTime is @Brajesh31.

## 2. Placement and managed ownership

- `HEADER-E03` — observed in the approved README.

The root [README](../../README.md) remains the presentation surface. Existing scheduled writers maintain their approved marker ranges; this guide is not a second composition source. Do not change the profile manually as part of the documentation programme.

## 3. Implementation and update flow

Update a destination through the identity configuration and review the card generator, public metadata and website link parity. Keep the public WakaTime URL separate from its API account identifier. A link's presence is not proof of ownership or provider availability.

| Source path | Role in review |
| --- | --- |
| [`profile-system/config/identity/professional-links.json`](../../profile-system/config/identity/professional-links.json) | Canonical configuration |
| [`profile-system/config/layout/header/professional-buttons.json`](../../profile-system/config/layout/header/professional-buttons.json) | Canonical configuration |
| [`profile-system/config/integrations/wakatime.json`](../../profile-system/config/integrations/wakatime.json) | Canonical configuration |
| [`profile-system/generators/sections/header/header_readme.py`](../../profile-system/generators/sections/header/header_readme.py) | Generation or publication implementation |
| [`world/src/contact-data.ts`](../../world/src/contact-data.ts) | Repository integration and context |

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

Use the [asset manifest](../../profile-system/ASSET_MANIFEST.json) and [output ownership](../../profile-system/config/output-ownership.json) to identify the producer before changing any graphic. Preserve original files and legitimate attribution. GitHub chooses theme picture sources; an external embed is a separate dependency.

## 5. Acceptance and maintenance

Verify nine distinct destinations, current username, meaningful link names and paired theme images. External probes can fail independently; report unverified providers.

For a proposed change, inspect the current canonical source, reproduce the relevant cached generation in an isolated checkout if needed, compare output and managed-region differences, and use the repository audit for the exact revision. Do not publish generated changes during this documentation-only phase. See [contribution policy](../../CONTRIBUTING.md), [accessibility](../../ACCESSIBILITY.md) and [security](../../SECURITY.md).

## 6. Boundaries

No token, private destination, extra social account or invented contact address should be added. This document records implementation, not a fresh execution or independent audit. A previous passing workflow applies only to its tested revision.

## 7. Canonical references

- [professional-header.md](../../profile-system/documentation/sections/header/professional-header.md)
- [developer-profile.md](../../profile-system/documentation/seo/developer-profile.md)
