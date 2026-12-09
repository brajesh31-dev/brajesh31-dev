# Theme variants

## 1. Scope and behavior

The profile selects SVG variants using native picture sources. Dark and light configuration is shared in some internal generators; other section canvases use their own palettes. Theme changes should preserve source values and meaningful labels. Original or independent assets may not offer paired themes.

This guide documents current tracked output and maintenance, not a new measurement or a change to the approved main README.

## 2. Canonical implementation

This is a cross-cutting maintenance topic, not a single generated output folder.




- [profile-system/config/themes/dark.json](../../profile-system/config/themes/dark.json)
- [profile-system/config/themes/light.json](../../profile-system/config/themes/light.json)

## 3. Output inventory

Consult the full [asset manifest](../../profile-system/ASSET_MANIFEST.json), [asset inventory](../assets/asset-inventory.md) and the specific scene guides; no extra output paths are inferred.

## 4. Maintenance and acceptance

Review config/themes/dark.json and light.json, theme-specific manifest entries, actual paired paths and contrast; do not infer theme support for a GIF with a single output.

Review source and actual output ownership first. Reproduce internal cached rendering only in an isolated checkout because generation can alter managed README content. Independent outputs must be refreshed by their own authorized workflow. Examine the byte diff, theme rendering, labels, source status, meaningful image alternative and actual test evidence. Do not copy generated output into a second publication location merely to fix a link.

## 5. Limitations and related references

A rendered asset does not establish a new measurement, copyright permission or complete accessibility compliance. See [visualization catalog](README.md), [output ownership](../../profile-system/config/output-ownership.json), [asset manifest](../../profile-system/ASSET_MANIFEST.json), [accessibility](../../ACCESSIBILITY.md) and [notices](../../NOTICE.md). Full workflow operation is R04 and candidate verification is R06.
