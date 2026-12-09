# Header and banner

Part of the [profile documentation](README.md) for Brajesh Kumar's complete Developer Profile Ecosystem. This guide documents the current main README without changing its content.

## 1. Purpose and scope

The E03 opening presents the developer identity and four introductory statements, followed by professional destinations, GitHub activity, developer experience, achievement ecosystem and recently updated projects. The managed header is the identity and statistics entry point.

## 2. Placement and managed ownership

- `HEADER-E03` — observed in the approved README.

The root [README](../../README.md) remains the presentation surface. Existing scheduled writers maintain their approved marker ranges; this guide is not a second composition source. Do not change the profile manually as part of the documentation programme.

## 3. Implementation and update flow

Header composition, theme variants, buttons and card layouts are separate configuration concerns. The existing generation guide supports full cached rendering, --live collection and scoped --only operations. Full generation keeps public text, SVGs, manifest and README descriptions synchronized; do not manually run a producer against the protected root README during documentation work.

| Source path | Role in review |
| --- | --- |
| [`profile-system/generators/sections/header/generate.py`](../../profile-system/generators/sections/header/generate.py) | Generation or publication implementation |
| [`profile-system/generators/sections/header/header_readme.py`](../../profile-system/generators/sections/header/header_readme.py) | Generation or publication implementation |
| [`profile-system/generators/sections/header/header_art.py`](../../profile-system/generators/sections/header/header_art.py) | Generation or publication implementation |
| [`profile-system/config/layout/header/header.json`](../../profile-system/config/layout/header/header.json) | Canonical configuration |
| [`profile-system/config/layout/header/hero-banner.json`](../../profile-system/config/layout/header/hero-banner.json) | Canonical configuration |
| [`profile-system/config/identity/developer.json`](../../profile-system/config/identity/developer.json) | Canonical configuration |

## 4. Visual assets and links

Representative local assets actually referenced in the inspected region (dark/default variants; not a full inventory):

- [`profile-system/generated/header/decorations/diamond-divider/dark/divider.svg`](../../profile-system/generated/header/decorations/diamond-divider/dark/divider.svg)
- [`profile-system/generated/header/decorations/circuit-divider/dark/divider.svg`](../../profile-system/generated/header/decorations/circuit-divider/dark/divider.svg)
- [`profile-system/generated/header/decorations/pulse-divider/dark/divider.svg`](../../profile-system/generated/header/decorations/pulse-divider/dark/divider.svg)
- [`profile-system/generated/header/decorations/signal-divider/dark/divider.svg`](../../profile-system/generated/header/decorations/signal-divider/dark/divider.svg)

Use the [asset manifest](../../profile-system/ASSET_MANIFEST.json) and [output ownership](../../profile-system/config/output-ownership.json) to identify the producer before changing any graphic. Preserve original files and legitimate attribution. GitHub chooses theme picture sources; an external embed is a separate dependency.

## 5. Acceptance and maintenance

Inspect identity spelling, paired dark/light pictures, intro text, navigation destinations and card scope. Use the existing header tests and the rendering audit.

For a proposed change, inspect the current canonical source, reproduce the relevant cached generation in an isolated checkout if needed, compare output and managed-region differences, and use the repository audit for the exact revision. Do not publish generated changes during this documentation-only phase. See [contribution policy](../../CONTRIBUTING.md), [accessibility](../../ACCESSIBILITY.md) and [security](../../SECURITY.md).

## 6. Boundaries

A separate hero-banner generator or asset may exist without being the currently visible README opening; do not imply every configured asset is displayed. This document records implementation, not a fresh execution or independent audit. A previous passing workflow applies only to its tested revision.

## 7. Canonical references

- [hero-banner.md](../../profile-system/documentation/sections/header/hero-banner.md)
- [professional-header.md](../../profile-system/documentation/sections/header/professional-header.md)
- [E03-generation.md](../../profile-system/documentation/sections/header/E03-generation.md)
