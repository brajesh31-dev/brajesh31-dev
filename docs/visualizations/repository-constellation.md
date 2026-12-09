# Repository constellation

## 1. Purpose and interpretation

The constellation presents a limited selection from the shared E07 data. The current constellation limit is four; do not treat the displayed count as total repositories. Connections are visual relationships, not a verified dependency graph.

This guide describes the currently tracked implementation, not a redesign or a new measurement. The original main README is protected from manual changes.

## 2. Source and ownership

Canonical output prefix: `profile-system/generated/project-universe/constellation/`. The inspected tree contains 2 files here; 2 internal manifest records match the prefix. A manifest count describes registered variants, not distinct features or independent licensing grants.

- Generator: [generators/sections/project_universe/generate.py](../../profile-system/generators/sections/project_universe/generate.py)
- Publication: [update-profile-header.yml](../../.github/workflows/update-profile-header.yml)
- Configuration: [config/layout/project-universe/limits.json](../../profile-system/config/layout/project-universe/limits.json)
- Configuration: [config/layout/project-universe/design.json](../../profile-system/config/layout/project-universe/design.json)
- Configuration: [config/layout/project-universe/linguist-colors.json](../../profile-system/config/layout/project-universe/linguist-colors.json)

## 3. Tracked outputs

| Path | Format / metadata |
| --- | --- |
| [constellation/dark/visual.svg](../../profile-system/generated/project-universe/constellation/dark/visual.svg) | dark · svg · 1040 × 460 · CSS |
| [constellation/light/visual.svg](../../profile-system/generated/project-universe/constellation/light/visual.svg) | light · svg · 1040 × 460 · CSS |

## 4. Maintenance and verification

Check constellation selection, source URLs, labels and fixed theme variants.

Inspect the registered source and configuration before editing. For an internal generator reproduce cached rendering in an isolated checkout, inspect manifest and generated changes, and run the relevant unit and asset checks. For an independently published file inspect its owner and actual workflow result; do not run the shared publisher to fix its output. Compare SVG accessibility metadata, image paths and both themes where available. Check website reduced-motion behavior separately from the GitHub image renderer.

## 5. Boundaries and references

The output is a presentation of its recorded inputs or supplied artwork. It does not establish a new measurement, ownership right, or independently verified performance claim. See [visualization index](README.md), [asset manifest](../../profile-system/ASSET_MANIFEST.json), [output ownership](../../profile-system/config/output-ownership.json), [accessibility](../../ACCESSIBILITY.md), and [notices](../../NOTICE.md). Full workflow operation belongs to R04; current-release test evidence belongs to R06.
