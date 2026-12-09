# Developer Mixtape

## 1. Purpose and interpretation

The cassette depicts repository tracks using metadata from the public playlist, six-second slots and two rotating reels. First five tracks form Side A; remaining tracks form Side B. The contribution equalizer uses the latest 52 seven-day bins when verified; otherwise it has a neutral baseline. The visual is embedded under E07 although its producer is About.

This guide describes the currently tracked implementation, not a redesign or a new measurement. The original main README is protected from manual changes.

## 2. Source and ownership

Canonical output prefix: `profile-system/generated/about/developer-mixtape/`. The inspected tree contains 2 files here; 2 internal manifest records match the prefix. A manifest count describes registered variants, not distinct features or independent licensing grants.

- Generator: [generators/sections/about/generate.py](../../profile-system/generators/sections/about/generate.py)
- Publication: [update-profile-header.yml](../../.github/workflows/update-profile-header.yml)
- Configuration: [config/layout/about/about-section.json](../../profile-system/config/layout/about/about-section.json)
- Configuration: [config/themes/dark.json](../../profile-system/config/themes/dark.json)
- Configuration: [config/themes/light.json](../../profile-system/config/themes/light.json)

## 3. Tracked outputs

| Path | Format / metadata |
| --- | --- |
| [developer-mixtape/dark/mixtape.svg](../../profile-system/generated/about/developer-mixtape/dark/mixtape.svg) | dark · svg · 1200 × 674 · CSS |
| [developer-mixtape/light/mixtape.svg](../../profile-system/generated/about/developer-mixtape/light/mixtape.svg) | light · svg · 1200 × 674 · CSS |

## 4. Maintenance and verification

Compare actual track labels, repository order and destination links; test synchronized reels, first-track still and theme variants. It has no audio playback.

Inspect the registered source and configuration before editing. For an internal generator reproduce cached rendering in an isolated checkout, inspect manifest and generated changes, and run the relevant unit and asset checks. For an independently published file inspect its owner and actual workflow result; do not run the shared publisher to fix its output. Compare SVG accessibility metadata, image paths and both themes where available. Check website reduced-motion behavior separately from the GitHub image renderer.

## 5. Boundaries and references

The output is a presentation of its recorded inputs or supplied artwork. It does not establish a new measurement, ownership right, or independently verified performance claim. See [visualization index](README.md), [asset manifest](../../profile-system/ASSET_MANIFEST.json), [output ownership](../../profile-system/config/output-ownership.json), [accessibility](../../ACCESSIBILITY.md), and [notices](../../NOTICE.md). Full workflow operation belongs to R04; current-release test evidence belongs to R06.
