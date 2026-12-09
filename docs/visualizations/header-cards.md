# Header cards, dashboards and buttons

## 1. Purpose and interpretation

The native header combines nine professional destinations, themed statistics cards, dashboards, recent repository cards and separators. Cards share normalized header records rather than independent live API requests. The professional status and hero have their own entry points. Do not conflate a static visual with a live availability measurement.

This guide describes the currently tracked implementation, not a redesign or a new measurement. The original main README is protected from manual changes.

## 2. Source and ownership

Canonical output prefix: `profile-system/generated/header/`. The inspected tree contains 70 files here; 70 internal manifest records match the prefix. A manifest count describes registered variants, not distinct features or independent licensing grants.

- Generator: [generators/sections/header/hero-banner/generate.py](../../profile-system/generators/sections/header/hero-banner/generate.py)
- Generator: [generators/sections/header/professional-status/generate.py](../../profile-system/generators/sections/header/professional-status/generate.py)
- Generator: [generators/sections/header/generate.py](../../profile-system/generators/sections/header/generate.py)
- Publication: [update-profile-header.yml](../../.github/workflows/update-profile-header.yml)
- Configuration: [config/identity/developer.json](../../profile-system/config/identity/developer.json)
- Configuration: [config/themes/dark.json](../../profile-system/config/themes/dark.json)
- Configuration: [config/animations/hero-banner.json](../../profile-system/config/animations/hero-banner.json)
- Configuration: [config/layout/header/hero-banner.json](../../profile-system/config/layout/header/hero-banner.json)
- Configuration: [config/themes/light.json](../../profile-system/config/themes/light.json)
- Configuration: [config/identity/availability.json](../../profile-system/config/identity/availability.json)
- Configuration: [config/animations/professional-status.json](../../profile-system/config/animations/professional-status.json)
- Configuration: [config/layout/header/professional-status.json](../../profile-system/config/layout/header/professional-status.json)
- Configuration: [config/identity/professional-links.json](../../profile-system/config/identity/professional-links.json)
- Configuration: [config/layout/header/professional-buttons.json](../../profile-system/config/layout/header/professional-buttons.json)
- Configuration: [resources/icons/platforms/simple-icons.json](../../profile-system/resources/icons/platforms/simple-icons.json)
- Configuration: [config/integrations/wakatime.json](../../profile-system/config/integrations/wakatime.json)
- Configuration: [config/layout/header/statistics.json](../../profile-system/config/layout/header/statistics.json)
- Configuration: [config/layout/header/header.json](../../profile-system/config/layout/header/header.json)
- Configuration: [config/layout/header/dashboards.json](../../profile-system/config/layout/header/dashboards.json)
- Configuration: [config/layout/header/recent-activity.json](../../profile-system/config/layout/header/recent-activity.json)
- Configuration: [config/animations/header-dividers.json](../../profile-system/config/animations/header-dividers.json)
- Configuration: [config/animations/typing-animation.json](../../profile-system/config/animations/typing-animation.json)

## 3. Tracked outputs

| Path | Format / metadata |
| --- | --- |
| [engineering-impact/dark/dashboard.svg](../../profile-system/generated/header/dashboards/engineering-impact/dark/dashboard.svg) | dark · svg · 1200 × 250 · static |
| [engineering-impact/light/dashboard.svg](../../profile-system/generated/header/dashboards/engineering-impact/light/dashboard.svg) | light · svg · 1200 × 250 · static |
| [impact-in-production/dark/dashboard.svg](../../profile-system/generated/header/dashboards/impact-in-production/dark/dashboard.svg) | dark · svg · 1200 × 250 · static |
| [impact-in-production/light/dashboard.svg](../../profile-system/generated/header/dashboards/impact-in-production/light/dashboard.svg) | light · svg · 1200 × 250 · static |
| [project-performance/dark/dashboard.svg](../../profile-system/generated/header/dashboards/project-performance/dark/dashboard.svg) | dark · svg · 1200 × 250 · static |
| [project-performance/light/dashboard.svg](../../profile-system/generated/header/dashboards/project-performance/light/dashboard.svg) | light · svg · 1200 × 250 · static |
| [circuit-divider/dark/divider.svg](../../profile-system/generated/header/decorations/circuit-divider/dark/divider.svg) | dark · svg · 840 × 24 · CSS |
| [circuit-divider/light/divider.svg](../../profile-system/generated/header/decorations/circuit-divider/light/divider.svg) | light · svg · 840 × 24 · CSS |
| [diamond-divider/dark/divider.svg](../../profile-system/generated/header/decorations/diamond-divider/dark/divider.svg) | dark · svg · 840 × 24 · CSS |
| [diamond-divider/light/divider.svg](../../profile-system/generated/header/decorations/diamond-divider/light/divider.svg) | light · svg · 840 × 24 · CSS |
| [pulse-divider/dark/divider.svg](../../profile-system/generated/header/decorations/pulse-divider/dark/divider.svg) | dark · svg · 840 × 24 · CSS |
| [pulse-divider/light/divider.svg](../../profile-system/generated/header/decorations/pulse-divider/light/divider.svg) | light · svg · 840 × 24 · CSS |
| [signal-divider/dark/divider.svg](../../profile-system/generated/header/decorations/signal-divider/dark/divider.svg) | dark · svg · 840 × 24 · CSS |
| [signal-divider/light/divider.svg](../../profile-system/generated/header/decorations/signal-divider/light/divider.svg) | light · svg · 840 × 24 · CSS |
| [hero-banner/dark/hero.svg](../../profile-system/generated/header/hero-banner/dark/hero.svg) | dark · svg · 1200 × 400 · CSS, SVG SMIL |
| [hero-banner/light/hero.svg](../../profile-system/generated/header/hero-banner/light/hero.svg) | light · svg · 1200 × 400 · CSS, SVG SMIL |
| [ai-atlas/dark/button.svg](../../profile-system/generated/header/professional-buttons/ai-atlas/dark/button.svg) | dark · svg · 268 × 40 · static |
| [ai-atlas/light/button.svg](../../profile-system/generated/header/professional-buttons/ai-atlas/light/button.svg) | light · svg · 268 × 40 · static |
| [github/dark/button.svg](../../profile-system/generated/header/professional-buttons/github/dark/button.svg) | dark · svg · 268 × 40 · static |
| [github/light/button.svg](../../profile-system/generated/header/professional-buttons/github/light/button.svg) | light · svg · 268 × 40 · static |
| [instagram/dark/button.svg](../../profile-system/generated/header/professional-buttons/instagram/dark/button.svg) | dark · svg · 268 × 40 · static |
| [instagram/light/button.svg](../../profile-system/generated/header/professional-buttons/instagram/light/button.svg) | light · svg · 268 × 40 · static |
| [linkedin/dark/button.svg](../../profile-system/generated/header/professional-buttons/linkedin/dark/button.svg) | dark · svg · 268 × 40 · static |
| [linkedin/light/button.svg](../../profile-system/generated/header/professional-buttons/linkedin/light/button.svg) | light · svg · 268 × 40 · static |
| [medium/dark/button.svg](../../profile-system/generated/header/professional-buttons/medium/dark/button.svg) | dark · svg · 268 × 40 · static |
| [medium/light/button.svg](../../profile-system/generated/header/professional-buttons/medium/light/button.svg) | light · svg · 268 × 40 · static |
| [portfolio/dark/button.svg](../../profile-system/generated/header/professional-buttons/portfolio/dark/button.svg) | dark · svg · 268 × 40 · static |
| [portfolio/light/button.svg](../../profile-system/generated/header/professional-buttons/portfolio/light/button.svg) | light · svg · 268 × 40 · static |
| [wakatime/dark/button.svg](../../profile-system/generated/header/professional-buttons/wakatime/dark/button.svg) | dark · svg · 268 × 40 · static |
| [wakatime/light/button.svg](../../profile-system/generated/header/professional-buttons/wakatime/light/button.svg) | light · svg · 268 × 40 · static |
| [x/dark/button.svg](../../profile-system/generated/header/professional-buttons/x/dark/button.svg) | dark · svg · 268 × 40 · static |
| [x/light/button.svg](../../profile-system/generated/header/professional-buttons/x/light/button.svg) | light · svg · 268 × 40 · static |
| [youtube/dark/button.svg](../../profile-system/generated/header/professional-buttons/youtube/dark/button.svg) | dark · svg · 268 × 40 · static |
| [youtube/light/button.svg](../../profile-system/generated/header/professional-buttons/youtube/light/button.svg) | light · svg · 268 × 40 · static |
| [professional-status/dark/status.svg](../../profile-system/generated/header/professional-status/dark/status.svg) | dark · svg · 840 × 150 · CSS |
| [professional-status/light/status.svg](../../profile-system/generated/header/professional-status/light/status.svg) | light · svg · 840 × 150 · CSS |
| [slot-1/dark/repository.svg](../../profile-system/generated/header/recent-activity/repository-cards/slot-1/dark/repository.svg) | dark · svg · 380 × 145 · static |
| [slot-1/light/repository.svg](../../profile-system/generated/header/recent-activity/repository-cards/slot-1/light/repository.svg) | light · svg · 380 × 145 · static |
| [slot-2/dark/repository.svg](../../profile-system/generated/header/recent-activity/repository-cards/slot-2/dark/repository.svg) | dark · svg · 380 × 145 · static |
| [slot-2/light/repository.svg](../../profile-system/generated/header/recent-activity/repository-cards/slot-2/light/repository.svg) | light · svg · 380 × 145 · static |
| [slot-3/dark/repository.svg](../../profile-system/generated/header/recent-activity/repository-cards/slot-3/dark/repository.svg) | dark · svg · 380 × 145 · static |
| [slot-3/light/repository.svg](../../profile-system/generated/header/recent-activity/repository-cards/slot-3/light/repository.svg) | light · svg · 380 × 145 · static |
| [hackathon-awards/dark/card.svg](../../profile-system/generated/header/statistics-badges/achievements/hackathon-awards/dark/card.svg) | dark · svg · 280 × 150 · static |
| [hackathon-awards/light/card.svg](../../profile-system/generated/header/statistics-badges/achievements/hackathon-awards/light/card.svg) | light · svg · 280 × 150 · static |
| [hackathons/dark/card.svg](../../profile-system/generated/header/statistics-badges/achievements/hackathons/dark/card.svg) | dark · svg · 280 × 150 · static |
| [hackathons/light/card.svg](../../profile-system/generated/header/statistics-badges/achievements/hackathons/light/card.svg) | light · svg · 280 × 150 · static |
| [npm-downloads/dark/card.svg](../../profile-system/generated/header/statistics-badges/achievements/npm-downloads/dark/card.svg) | dark · svg · 280 × 150 · static |
| [npm-downloads/light/card.svg](../../profile-system/generated/header/statistics-badges/achievements/npm-downloads/light/card.svg) | light · svg · 280 × 150 · static |
| [npm-packages/dark/card.svg](../../profile-system/generated/header/statistics-badges/achievements/npm-packages/dark/card.svg) | dark · svg · 280 × 150 · static |
| [npm-packages/light/card.svg](../../profile-system/generated/header/statistics-badges/achievements/npm-packages/light/card.svg) | light · svg · 280 × 150 · static |
| [github-since/dark/card.svg](../../profile-system/generated/header/statistics-badges/developer-activity/github-since/dark/card.svg) | dark · svg · 380 × 145 · static |
| [github-since/light/card.svg](../../profile-system/generated/header/statistics-badges/developer-activity/github-since/light/card.svg) | light · svg · 380 × 145 · static |
| [github-time/dark/card.svg](../../profile-system/generated/header/statistics-badges/developer-activity/github-time/dark/card.svg) | dark · svg · 380 × 145 · static |
| [github-time/light/card.svg](../../profile-system/generated/header/statistics-badges/developer-activity/github-time/light/card.svg) | light · svg · 380 × 145 · static |
| [wakatime/dark/card.svg](../../profile-system/generated/header/statistics-badges/developer-activity/wakatime/dark/card.svg) | dark · svg · 380 × 145 · static |
| [wakatime/light/card.svg](../../profile-system/generated/header/statistics-badges/developer-activity/wakatime/light/card.svg) | light · svg · 380 × 145 · static |
| [contributions/dark/card.svg](../../profile-system/generated/header/statistics-badges/github/contributions/dark/card.svg) | dark · svg · 380 × 145 · static |
| [contributions/light/card.svg](../../profile-system/generated/header/statistics-badges/github/contributions/light/card.svg) | light · svg · 380 × 145 · static |
| [followers/dark/card.svg](../../profile-system/generated/header/statistics-badges/github/followers/dark/card.svg) | dark · svg · 380 × 145 · static |
| [followers/light/card.svg](../../profile-system/generated/header/statistics-badges/github/followers/light/card.svg) | light · svg · 380 × 145 · static |
| [profile-views/dark/card.svg](../../profile-system/generated/header/statistics-badges/github/profile-views/dark/card.svg) | dark · svg · 380 × 145 · static |
| [profile-views/light/card.svg](../../profile-system/generated/header/statistics-badges/github/profile-views/light/card.svg) | light · svg · 380 × 145 · static |
| [pull-requests/dark/card.svg](../../profile-system/generated/header/statistics-badges/github/pull-requests/dark/card.svg) | dark · svg · 380 × 145 · static |
| [pull-requests/light/card.svg](../../profile-system/generated/header/statistics-badges/github/pull-requests/light/card.svg) | light · svg · 380 × 145 · static |
| [repositories/dark/card.svg](../../profile-system/generated/header/statistics-badges/github/repositories/dark/card.svg) | dark · svg · 380 × 145 · static |
| [repositories/light/card.svg](../../profile-system/generated/header/statistics-badges/github/repositories/light/card.svg) | light · svg · 380 × 145 · static |
| [total-stars/dark/card.svg](../../profile-system/generated/header/statistics-badges/github/total-stars/dark/card.svg) | dark · svg · 380 × 145 · static |
| [total-stars/light/card.svg](../../profile-system/generated/header/statistics-badges/github/total-stars/light/card.svg) | light · svg · 380 × 145 · static |
| [typing-animation/dark/typing.svg](../../profile-system/generated/header/typing-animation/dark/typing.svg) | dark · svg · 840 × 61 · CSS |
| [typing-animation/light/typing.svg](../../profile-system/generated/header/typing-animation/light/typing.svg) | light · svg · 840 × 61 · CSS |

## 4. Maintenance and verification

Check public destination identity, source state, observation window, card text and paired theme variants. Keep buttons and status separate from metrics; missing data cannot be converted to a numeric zero.

Inspect the registered source and configuration before editing. For an internal generator reproduce cached rendering in an isolated checkout, inspect manifest and generated changes, and run the relevant unit and asset checks. For an independently published file inspect its owner and actual workflow result; do not run the shared publisher to fix its output. Compare SVG accessibility metadata, image paths and both themes where available. Check website reduced-motion behavior separately from the GitHub image renderer.

## 5. Boundaries and references

The output is a presentation of its recorded inputs or supplied artwork. It does not establish a new measurement, ownership right, or independently verified performance claim. See [visualization index](README.md), [asset manifest](../../profile-system/ASSET_MANIFEST.json), [output ownership](../../profile-system/config/output-ownership.json), [accessibility](../../ACCESSIBILITY.md), and [notices](../../NOTICE.md). Full workflow operation belongs to R04; current-release test evidence belongs to R06.
