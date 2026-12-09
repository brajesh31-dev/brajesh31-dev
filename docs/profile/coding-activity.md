# Coding activity and WakaTime

Part of the [profile documentation index](README.md). Maintainer: Brajesh Kumar. Source: the current main README and registered repository files; this guide does not change the original profile.

## 1. Purpose and current presentation

The Coding Activity section shows a WakaTime share graphic, original code-mode GIF, commit clock, commit weather, productive-time visual, Git Ranker and WakaTime profile graphic. It describes coding activity through multiple evidence types with different meanings.

## 2. Managed scope and architecture

The observed region is `CODING-ACTIVITY-E08` in [README.md](../../README.md). The canonical producer or approved static source controls its presentation. Existing authorized refreshes remain active. Do not manually alter this region during the documentation programme.

The coding activity generator and readme module consume canonical activity observations. WakaTime public identity is https://wakatime.com/@Brajesh31. The account/badge identifier and optional WAKATIME_API_KEY remain separate. GitHub commit timestamps are not editor session durations; the productive-time visual must retain its recorded evidence scope. External share graphics and Git Ranker may update independently.

## 3. Implementation paths

| Source | Responsibility |
| --- | --- |
| [`profile-system/generators/sections/coding_activity/generate.py`](../../profile-system/generators/sections/coding_activity/generate.py) | Generator or README adapter |
| [`profile-system/generators/sections/coding_activity/readme.py`](../../profile-system/generators/sections/coding_activity/readme.py) | Generator or README adapter |
| [`profile-system/data/public/coding-activity.json`](../../profile-system/data/public/coding-activity.json) | Canonical data / observation |
| [`profile-system/config/integrations/wakatime.json`](../../profile-system/config/integrations/wakatime.json) | Configuration and ownership |
| [`profile-system/config/integrations/github-time.json`](../../profile-system/config/integrations/github-time.json) | Configuration and ownership |

## 4. Original visual evidence

- [`profile-system/generated/coding-activity/commit-clock/dark/visual.svg`](../../profile-system/generated/coding-activity/commit-clock/dark/visual.svg)
- [`profile-system/generated/coding-activity/commit-weather/dark/visual.svg`](../../profile-system/generated/coding-activity/commit-weather/dark/visual.svg)
- [`profile-system/generated/coding-activity/wakatime-profile/dark/visual.svg`](../../profile-system/generated/coding-activity/wakatime-profile/dark/visual.svg)
- [`profile-system/generated/coding-activity/divider/dark/visual.svg`](../../profile-system/generated/coding-activity/divider/dark/visual.svg)

These are representative actual dark/default paths, not a redistribution grant. Check matching theme variants, static fallbacks and original asset provenance using [ASSET_MANIFEST.json](../../profile-system/ASSET_MANIFEST.json) and [output ownership](../../profile-system/config/output-ownership.json). External embeds have separate terms and availability.

## 5. Maintenance procedure

Identify the exact change in the source, inspect dependent configuration and data, and reproduce relevant generation only in an isolated checkout. Review the complete output diff and preserve unrelated managed sections. For public records, check scope, units, observation time and missing-state behavior. For visual changes, compare theme rendering, meaningful alternative text, motion preferences and native destinations. Use the current audit workflow's actual commands for the affected producer; do not publish generated changes during this documentation phase.

## 6. Acceptance checklist

Compare observed source states, time windows, units, link destinations and theme variants. Review missing data and retained observations rather than calculating coding duration from commits.

A successful build or prior browser run does not establish current-revision acceptance. Retain actual evidence and note external-provider failures rather than suppressing them.

## 7. Interpretation and limits

No authenticated all-time hours, leaderboard result or work productivity score is asserted by the public profile link. See [privacy](../../PRIVACY.md), [accessibility](../../ACCESSIBILITY.md) and [notices](../../NOTICE.md) for repository-wide requirements.

## 8. Canonical technical references

- [`profile-system/documentation/seo/coding-activity.md`](../../profile-system/documentation/seo/coding-activity.md)
- [`profile-system/documentation/seo/github-insights.md`](../../profile-system/documentation/seo/github-insights.md)
