# Minesweeper

## 1. Scope and behavior

Minesweeper displays generated contribution-themed art. It shares its independent publisher with Pac-Man, but has distinct output paths and theme variants. The separate playable website Minesweeper is not a producer of this graphic.

This guide documents current tracked output and maintenance, not a new measurement or a change to the approved main README.

## 2. Canonical implementation

The canonical output prefix is `profile-system/generated/contribution-universe/minesweeper/`. The inspected tree contains 2 files and 0 internal manifest records matching this prefix. Independent outputs need not be registered in the internal manifest.


- Publication: [pacman.yml](../../.github/workflows/pacman.yml)



## 3. Output inventory

| Tracked path | Format / metadata |
| --- | --- |
| [contribution-universe/minesweeper/minesweeper-contribution-graph-dark.svg](../../profile-system/generated/contribution-universe/minesweeper/minesweeper-contribution-graph-dark.svg) | SVG · independently tracked |
| [contribution-universe/minesweeper/minesweeper-contribution-graph.svg](../../profile-system/generated/contribution-universe/minesweeper/minesweeper-contribution-graph.svg) | SVG · independently tracked |

## 4. Maintenance and acceptance

Review the actual independent workflow output list, dark/light variants and browser animation checks. Keep local game scores separate from contribution data.

Review source and actual output ownership first. Reproduce internal cached rendering only in an isolated checkout because generation can alter managed README content. Independent outputs must be refreshed by their own authorized workflow. Examine the byte diff, theme rendering, labels, source status, meaningful image alternative and actual test evidence. Do not copy generated output into a second publication location merely to fix a link.

## 5. Limitations and related references

A rendered asset does not establish a new measurement, copyright permission or complete accessibility compliance. See [visualization catalog](README.md), [output ownership](../../profile-system/config/output-ownership.json), [asset manifest](../../profile-system/ASSET_MANIFEST.json), [accessibility](../../ACCESSIBILITY.md) and [notices](../../NOTICE.md). Full workflow operation is R04 and candidate verification is R06.
