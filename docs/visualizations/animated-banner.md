# Animated hero banner

## 1. Purpose and interpretation

The independent hero renderer uses identity, theme, layout and animation JSON. Manifest entries record 1200 × 400 canvases, CSS and SMIL, title, description and reduced-motion support. The configured banner may not be embedded at the current opening of the README; use the actual profile placement, not the historical design.

This guide describes the currently tracked implementation, not a redesign or a new measurement. The original main README is protected from manual changes.

## 2. Source and ownership

Canonical output prefix: `profile-system/generated/header/hero-banner/`. The inspected tree contains 2 files here; 2 internal manifest records match the prefix. A manifest count describes registered variants, not distinct features or independent licensing grants.

- Generator: [generators/sections/header/hero-banner/generate.py](../../profile-system/generators/sections/header/hero-banner/generate.py)
- Publication: [update-profile-header.yml](../../.github/workflows/update-profile-header.yml)
- Configuration: [config/identity/developer.json](../../profile-system/config/identity/developer.json)
- Configuration: [config/themes/dark.json](../../profile-system/config/themes/dark.json)
- Configuration: [config/animations/hero-banner.json](../../profile-system/config/animations/hero-banner.json)
- Configuration: [config/layout/header/hero-banner.json](../../profile-system/config/layout/header/hero-banner.json)
- Configuration: [config/themes/light.json](../../profile-system/config/themes/light.json)

## 3. Tracked outputs

| Path | Format / metadata |
| --- | --- |
| [hero-banner/dark/hero.svg](../../profile-system/generated/header/hero-banner/dark/hero.svg) | dark · svg · 1200 × 400 · CSS, SVG SMIL |
| [hero-banner/light/hero.svg](../../profile-system/generated/header/hero-banner/light/hero.svg) | light · svg · 1200 × 400 · CSS, SVG SMIL |

## 4. Maintenance and verification

Inspect generator and renderer together; render both theme variants in isolation, validate SVG and compare typography, timing and alt text.

Inspect the registered source and configuration before editing. For an internal generator reproduce cached rendering in an isolated checkout, inspect manifest and generated changes, and run the relevant unit and asset checks. For an independently published file inspect its owner and actual workflow result; do not run the shared publisher to fix its output. Compare SVG accessibility metadata, image paths and both themes where available. Check website reduced-motion behavior separately from the GitHub image renderer.

## 5. Boundaries and references

The output is a presentation of its recorded inputs or supplied artwork. It does not establish a new measurement, ownership right, or independently verified performance claim. See [visualization index](README.md), [asset manifest](../../profile-system/ASSET_MANIFEST.json), [output ownership](../../profile-system/config/output-ownership.json), [accessibility](../../ACCESSIBILITY.md), and [notices](../../NOTICE.md). Full workflow operation belongs to R04; current-release test evidence belongs to R06.
