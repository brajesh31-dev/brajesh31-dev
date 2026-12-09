# Contribution snake

## 1. Scope and behavior

Snake transforms the contribution grid into animated artwork. Its two variants are independently published by snake.yml. Preserve the registered paths and the username and calendar supplied by its workflow; do not run the internal E11 generator to change these files.

This guide documents current tracked output and maintenance, not a new measurement or a change to the approved main README.

## 2. Canonical implementation

The canonical output prefix is `profile-system/generated/contribution-universe/snake/`. The inspected tree contains 2 files and 0 internal manifest records matching this prefix. Independent outputs need not be registered in the internal manifest.


- Publication: [snake.yml](../../.github/workflows/snake.yml)



## 3. Output inventory

| Tracked path | Format / metadata |
| --- | --- |
| [contribution-universe/snake/github-contribution-grid-snake-dark.svg](../../profile-system/generated/contribution-universe/snake/github-contribution-grid-snake-dark.svg) | SVG · independently tracked |
| [contribution-universe/snake/github-contribution-grid-snake.svg](../../profile-system/generated/contribution-universe/snake/github-contribution-grid-snake.svg) | SVG · independently tracked |

## 4. Maintenance and acceptance

Check the exact theme filenames, SVG readability, activity source, canonical destination and motion behavior.

Review source and actual output ownership first. Reproduce internal cached rendering only in an isolated checkout because generation can alter managed README content. Independent outputs must be refreshed by their own authorized workflow. Examine the byte diff, theme rendering, labels, source status, meaningful image alternative and actual test evidence. Do not copy generated output into a second publication location merely to fix a link.

## 5. Limitations and related references

A rendered asset does not establish a new measurement, copyright permission or complete accessibility compliance. See [visualization catalog](README.md), [output ownership](../../profile-system/config/output-ownership.json), [asset manifest](../../profile-system/ASSET_MANIFEST.json), [accessibility](../../ACCESSIBILITY.md) and [notices](../../NOTICE.md). Full workflow operation is R04 and candidate verification is R06.
