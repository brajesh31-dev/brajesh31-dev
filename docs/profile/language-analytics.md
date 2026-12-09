# Programming language analytics

Part of the [profile documentation index](README.md). Maintainer: Brajesh Kumar. Source: the current main README and registered repository files; this guide does not change the original profile.

## 1. Purpose and current presentation

The six exhibits are language spectrum, repository distribution, language timeline, activity radar, latest projects matrix and language territory. Each answers a different question about the public repository inventory.

## 2. Managed scope and architecture

The observed region is `LANGUAGE-ANALYTICS-E09` in [README.md](../../README.md). The canonical producer or approved static source controls its presentation. Existing authorized refreshes remain active. Do not manually alter this region during the documentation programme.

Language analytics consumes normalized repository and language records. Distinguish language bytes, repository counts, primary language, time-window membership and latest projects. Use canonical colors and preserve the reported denominator. When the public inventory changes, allow new languages to enter the presentation according to source configuration rather than hard-coding a frozen list.

## 3. Implementation paths

| Source | Responsibility |
| --- | --- |
| [`profile-system/generators/sections/language_analytics/generate.py`](../../profile-system/generators/sections/language_analytics/generate.py) | Generator or README adapter |
| [`profile-system/generators/sections/language_analytics/readme.py`](../../profile-system/generators/sections/language_analytics/readme.py) | Generator or README adapter |
| [`profile-system/data/public/language-analytics.json`](../../profile-system/data/public/language-analytics.json) | Canonical data / observation |
| [`profile-system/data/public/project-universe.json`](../../profile-system/data/public/project-universe.json) | Canonical data / observation |
| [`profile-system/config/layout/project-universe/linguist-colors.json`](../../profile-system/config/layout/project-universe/linguist-colors.json) | Configuration and ownership |

## 4. Original visual evidence

- [`profile-system/generated/language-analytics/language-spectrum/dark/visual.svg`](../../profile-system/generated/language-analytics/language-spectrum/dark/visual.svg)
- [`profile-system/generated/language-analytics/repository-distribution/dark/visual.svg`](../../profile-system/generated/language-analytics/repository-distribution/dark/visual.svg)
- [`profile-system/generated/language-analytics/language-timeline/dark/visual.svg`](../../profile-system/generated/language-analytics/language-timeline/dark/visual.svg)
- [`profile-system/generated/language-analytics/activity-radar/dark/visual.svg`](../../profile-system/generated/language-analytics/activity-radar/dark/visual.svg)
- [`profile-system/generated/language-analytics/latest-projects-matrix/dark/visual.svg`](../../profile-system/generated/language-analytics/latest-projects-matrix/dark/visual.svg)
- [`profile-system/generated/language-analytics/language-territory/dark/visual.svg`](../../profile-system/generated/language-analytics/language-territory/dark/visual.svg)
- [`profile-system/generated/language-analytics/divider/dark/visual.svg`](../../profile-system/generated/language-analytics/divider/dark/visual.svg)

These are representative actual dark/default paths, not a redistribution grant. Check matching theme variants, static fallbacks and original asset provenance using [ASSET_MANIFEST.json](../../profile-system/ASSET_MANIFEST.json) and [output ownership](../../profile-system/config/output-ownership.json). External embeds have separate terms and availability.

## 5. Maintenance procedure

Identify the exact change in the source, inspect dependent configuration and data, and reproduce relevant generation only in an isolated checkout. Review the complete output diff and preserve unrelated managed sections. For public records, check scope, units, observation time and missing-state behavior. For visual changes, compare theme rendering, meaningful alternative text, motion preferences and native destinations. Use the current audit workflow's actual commands for the affected producer; do not publish generated changes during this documentation phase.

## 6. Acceptance checklist

Check six exhibits, source scope, numerical labels, language aliases/colors, nonzero denominator handling and corresponding documentation anchors. Review both themes and motion.

A successful build or prior browser run does not establish current-revision acceptance. Retain actual evidence and note external-provider failures rather than suppressing them.

## 7. Interpretation and limits

Language bytes do not measure proficiency, time spent, lines written or individual ownership of code. See [privacy](../../PRIVACY.md), [accessibility](../../ACCESSIBILITY.md) and [notices](../../NOTICE.md) for repository-wide requirements.

## 8. Canonical technical references

- [`profile-system/documentation/seo/language-analytics.md`](../../profile-system/documentation/seo/language-analytics.md)
- [`profile-system/documentation/seo/project-universe.md`](../../profile-system/documentation/seo/project-universe.md)
