# Contribution lighthouse

## 1. Purpose and interpretation

The lighthouse is an internal E11 visualization driven by recorded activity. It is a metaphor, not an actual alerting or network monitoring service. Its visual state must not be presented as verified operational health.

This guide describes the currently tracked implementation, not a redesign or a new measurement. The original main README is protected from manual changes.

## 2. Source and ownership

Canonical output prefix: `profile-system/generated/contribution-universe/lighthouse/`. The inspected tree contains 2 files here; 2 internal manifest records match the prefix. A manifest count describes registered variants, not distinct features or independent licensing grants.

- Generator: [generators/sections/contribution_universe/generate.py](../../profile-system/generators/sections/contribution_universe/generate.py)
- Publication: [update-profile-header.yml](../../.github/workflows/update-profile-header.yml)


## 3. Tracked outputs

| Path | Format / metadata |
| --- | --- |
| [lighthouse/dark/visual.svg](../../profile-system/generated/contribution-universe/lighthouse/dark/visual.svg) | dark · svg · 1040 × 420 · CSS |
| [lighthouse/light/visual.svg](../../profile-system/generated/contribution-universe/lighthouse/light/visual.svg) | light · svg · 1040 × 420 · CSS |

## 4. Maintenance and verification

Inspect group and color mapping in the E11 generator, data window, animation and theme pairs.

Inspect the registered source and configuration before editing. For an internal generator reproduce cached rendering in an isolated checkout, inspect manifest and generated changes, and run the relevant unit and asset checks. For an independently published file inspect its owner and actual workflow result; do not run the shared publisher to fix its output. Compare SVG accessibility metadata, image paths and both themes where available. Check website reduced-motion behavior separately from the GitHub image renderer.

## 5. Boundaries and references

The output is a presentation of its recorded inputs or supplied artwork. It does not establish a new measurement, ownership right, or independently verified performance claim. See [visualization index](README.md), [asset manifest](../../profile-system/ASSET_MANIFEST.json), [output ownership](../../profile-system/config/output-ownership.json), [accessibility](../../ACCESSIBILITY.md), and [notices](../../NOTICE.md). Full workflow operation belongs to R04; current-release test evidence belongs to R06.
