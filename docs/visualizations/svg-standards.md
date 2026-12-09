# SVG standards and validation

## 1. Scope and behavior

The XML builder uses ElementTree to construct and escape elements, serialize UTF-8 XML and write assets atomically. Section renderers may build SVG strings or their own canvases. validate_svg.py and manifest records provide specific validation and metadata. A structurally valid SVG is not proof of visual correctness or safe third-party rights.

This guide documents current tracked output and maintenance, not a new measurement or a change to the approved main README.

## 2. Canonical implementation

This is a cross-cutting maintenance topic, not a single generated output folder.




- [profile-system/generators/core/svg/builder.py](../../profile-system/generators/core/svg/builder.py)
- [profile-system/validation/checks/validate_svg.py](../../profile-system/validation/checks/validate_svg.py)

## 3. Output inventory

Consult the full [asset manifest](../../profile-system/ASSET_MANIFEST.json), [asset inventory](../assets/asset-inventory.md) and the specific scene guides; no extra output paths are inferred.

## 4. Maintenance and acceptance

Review SVG root and dimensions, references, IDs, title and description, external runtime dependencies, animation and reduced-motion behavior, plus actual browser rendering.

Review source and actual output ownership first. Reproduce internal cached rendering only in an isolated checkout because generation can alter managed README content. Independent outputs must be refreshed by their own authorized workflow. Examine the byte diff, theme rendering, labels, source status, meaningful image alternative and actual test evidence. Do not copy generated output into a second publication location merely to fix a link.

## 5. Limitations and related references

A rendered asset does not establish a new measurement, copyright permission or complete accessibility compliance. See [visualization catalog](README.md), [output ownership](../../profile-system/config/output-ownership.json), [asset manifest](../../profile-system/ASSET_MANIFEST.json), [accessibility](../../ACCESSIBILITY.md) and [notices](../../NOTICE.md). Full workflow operation is R04 and candidate verification is R06.
