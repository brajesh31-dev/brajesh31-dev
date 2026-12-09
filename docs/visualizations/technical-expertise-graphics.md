# Technical expertise graphics

## 1. Scope and behavior

The registered engineering-stack artwork and original premium domain banners are separate assets. The actual README combines the original domain inventory and technology icons. A technology list is not a proficiency ranking or a repository dependency manifest.

This guide documents current tracked output and maintenance, not a new measurement or a change to the approved main README.

## 2. Canonical implementation

The canonical output prefix is `profile-system/generated/technical-expertise/`. The inspected tree contains 2 files and 2 internal manifest records matching this prefix. Independent outputs need not be registered in the internal manifest.

- Generator: [generators/sections/technical_expertise/generate.py](../../profile-system/generators/sections/technical_expertise/generate.py)
- Publication: [update-profile-header.yml](../../.github/workflows/update-profile-header.yml)

- [assets/technical-expertise/premium](../../assets/technical-expertise/premium)
- [docs/profile/technical-expertise.md](../../docs/profile/technical-expertise.md)

## 3. Output inventory

| Tracked path | Format / metadata |
| --- | --- |
| [engineering-stack/dark/visual.svg](../../profile-system/generated/technical-expertise/engineering-stack/dark/visual.svg) | dark · svg · 840 × 452 · CSS |
| [engineering-stack/light/visual.svg](../../profile-system/generated/technical-expertise/engineering-stack/light/visual.svg) | light · svg · 840 × 452 · CSS |

## 4. Maintenance and acceptance

Inspect the actual expertise section, generator, original assets/technical-expertise/premium/ and external icon terms; compare semantic labels and theme variants.

Review source and actual output ownership first. Reproduce internal cached rendering only in an isolated checkout because generation can alter managed README content. Independent outputs must be refreshed by their own authorized workflow. Examine the byte diff, theme rendering, labels, source status, meaningful image alternative and actual test evidence. Do not copy generated output into a second publication location merely to fix a link.

## 5. Limitations and related references

A rendered asset does not establish a new measurement, copyright permission or complete accessibility compliance. See [visualization catalog](README.md), [output ownership](../../profile-system/config/output-ownership.json), [asset manifest](../../profile-system/ASSET_MANIFEST.json), [accessibility](../../ACCESSIBILITY.md) and [notices](../../NOTICE.md). Full workflow operation is R04 and candidate verification is R06.
