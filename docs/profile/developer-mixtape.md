# Developer Mixtape

Part of the [profile documentation](README.md) for Brajesh Kumar's complete Developer Profile Ecosystem. This guide documents the current main README without changing its content.

## 1. Purpose and scope

The Mixtape currently appears inside My Project Universe. The original About generator renders a 1200 × 674 cassette, two rotating reels, synchronized repository label, timeline and playlist. Its documented six-second slots split the first five tracks onto Side A and the remaining tracks onto Side B.

## 2. Placement and managed ownership

- `PROJECT-UNIVERSE-E07` — observed in the approved README.

The root [README](../../README.md) remains the presentation surface. Existing scheduled writers maintain their approved marker ranges; this guide is not a second composition source. Do not change the profile manually as part of the documentation programme.

## 3. Implementation and update flow

The public playlist is derived from repository metadata. Its equalizer uses verified contribution counts grouped into 52 seven-day bins; absent detailed calendar evidence yields a neutral baseline and unavailable label. Reduced motion leaves the first track visible and disables movement.

| Source path | Role in review |
| --- | --- |
| [`profile-system/generators/sections/about/mixtape.py`](../../profile-system/generators/sections/about/mixtape.py) | Generation or publication implementation |
| [`profile-system/generators/sections/about/generate.py`](../../profile-system/generators/sections/about/generate.py) | Generation or publication implementation |
| [`profile-system/data/public/latest-repositories.json`](../../profile-system/data/public/latest-repositories.json) | Canonical public record or collected snapshot |
| [`profile-system/data/public/contribution-calendar.json`](../../profile-system/data/public/contribution-calendar.json) | Canonical public record or collected snapshot |

## 4. Visual assets and links

Representative local assets actually referenced in the inspected region (dark/default variants; not a full inventory):

- [`profile-system/generated/about/developer-mixtape/dark/mixtape.svg`](../../profile-system/generated/about/developer-mixtape/dark/mixtape.svg)

Use the [asset manifest](../../profile-system/ASSET_MANIFEST.json) and [output ownership](../../profile-system/config/output-ownership.json) to identify the producer before changing any graphic. Preserve original files and legitimate attribution. GitHub chooses theme picture sources; an external embed is a separate dependency.

## 5. Acceptance and maintenance

Check track order, count boundaries, slot synchronization, both themes, static fallback and repository links. Confirm the README displays it once in E07.

For a proposed change, inspect the current canonical source, reproduce the relevant cached generation in an isolated checkout if needed, compare output and managed-region differences, and use the repository audit for the exact revision. Do not publish generated changes during this documentation-only phase. See [contribution policy](../../CONTRIBUTING.md), [accessibility](../../ACCESSIBILITY.md) and [security](../../SECURITY.md).

## 6. Boundaries

The cassette is visual only; the animation does not play music or measure actual listening activity. This document records implementation, not a fresh execution or independent audit. A previous passing workflow applies only to its tested revision.

## 7. Canonical references

- [developer-mixtape.md](../../profile-system/documentation/sections/about/developer-mixtape.md)
- [latest-repositories.md](../../profile-system/documentation/seo/latest-repositories.md)
