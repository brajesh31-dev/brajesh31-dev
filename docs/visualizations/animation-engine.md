# Animation and motion implementation

## 1. Scope and behavior

The repository does not have one universal runtime animation engine. Internal SVGs use reusable motion helpers, section-specific CSS and in some registered cases SVG SMIL; original GIFs and independent producers have different behavior. The browser application has separate preference and still-rendering mechanisms. Do not assume SVG CSS can pause animated GIF pixels.

This guide documents current tracked output and maintenance, not a new measurement or a change to the approved main README.

## 2. Canonical implementation

This is a cross-cutting maintenance topic, not a single generated output folder.




- [profile-system/generators/components/animations/motion.py](../../profile-system/generators/components/animations/motion.py)
- [profile-system/validation/checks/verify_browser.mjs](../../profile-system/validation/checks/verify_browser.mjs)

## 3. Output inventory

Consult the full [asset manifest](../../profile-system/ASSET_MANIFEST.json), [asset inventory](../assets/asset-inventory.md) and the specific scene guides; no extra output paths are inferred.

## 4. Maintenance and acceptance

Inspect generators/components/animations/motion.py, manifest animation and accessibility fields, actual SVG definitions and browser motion verification. Validate static alternatives and motion preferences.

Review source and actual output ownership first. Reproduce internal cached rendering only in an isolated checkout because generation can alter managed README content. Independent outputs must be refreshed by their own authorized workflow. Examine the byte diff, theme rendering, labels, source status, meaningful image alternative and actual test evidence. Do not copy generated output into a second publication location merely to fix a link.

## 5. Limitations and related references

A rendered asset does not establish a new measurement, copyright permission or complete accessibility compliance. See [visualization catalog](README.md), [output ownership](../../profile-system/config/output-ownership.json), [asset manifest](../../profile-system/ASSET_MANIFEST.json), [accessibility](../../ACCESSIBILITY.md) and [notices](../../NOTICE.md). Full workflow operation is R04 and candidate verification is R06.
