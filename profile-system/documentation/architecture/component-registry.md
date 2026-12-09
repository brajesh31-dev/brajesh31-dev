# Generator and component registry

The actual generator tree contains 57 Python, shell and HTML source files. This registry identifies exact paths and responsibility by directory; detailed algorithms remain in the source. A generator's existence does not prove that it is invoked by the current scheduled workflow.

| Source | Layer |
| --- | --- |
| [generators/analytics/coding_activity.py](../../generators/analytics/coding_activity.py) | analytics / coding_activity.py |
| [generators/analytics/engineering_evidence.py](../../generators/analytics/engineering_evidence.py) | analytics / engineering_evidence.py |
| [generators/analytics/flagship_links.py](../../generators/analytics/flagship_links.py) | analytics / flagship_links.py |
| [generators/analytics/github_insights.py](../../generators/analytics/github_insights.py) | analytics / github_insights.py |
| [generators/analytics/header_sources.py](../../generators/analytics/header_sources.py) | analytics / header_sources.py |
| [generators/analytics/project_universe.py](../../generators/analytics/project_universe.py) | analytics / project_universe.py |
| [generators/components/animations/motion.py](../../generators/components/animations/motion.py) | components / animations |
| [generators/components/effects/filters.py](../../generators/components/effects/filters.py) | components / effects |
| [generators/components/gradients/stops.py](../../generators/components/gradients/stops.py) | components / gradients |
| [generators/components/portraits/avatar.py](../../generators/components/portraits/avatar.py) | components / portraits |
| [generators/components/typography/text.py](../../generators/components/typography/text.py) | components / typography |
| [generators/core/svg/builder.py](../../generators/core/svg/builder.py) | core / svg |
| [generators/sections/about/about_art.py](../../generators/sections/about/about_art.py) | sections / about |
| [generators/sections/about/generate.py](../../generators/sections/about/generate.py) | sections / about |
| [generators/sections/about/mindset.py](../../generators/sections/about/mindset.py) | sections / about |
| [generators/sections/about/mixtape.py](../../generators/sections/about/mixtape.py) | sections / about |
| [generators/sections/achievement_milestones/gallery.py](../../generators/sections/achievement_milestones/gallery.py) | sections / achievement_milestones |
| [generators/sections/achievement_milestones/generate.py](../../generators/sections/achievement_milestones/generate.py) | sections / achievement_milestones |
| [generators/sections/achievement_milestones/import_images.py](../../generators/sections/achievement_milestones/import_images.py) | sections / achievement_milestones |
| [generators/sections/coding_activity/commit_clock.py](../../generators/sections/coding_activity/commit_clock.py) | sections / coding_activity |
| [generators/sections/coding_activity/commit_weather.py](../../generators/sections/coding_activity/commit_weather.py) | sections / coding_activity |
| [generators/sections/coding_activity/generate.py](../../generators/sections/coding_activity/generate.py) | sections / coding_activity |
| [generators/sections/coding_activity/layout.py](../../generators/sections/coding_activity/layout.py) | sections / coding_activity |
| [generators/sections/coding_activity/readme.py](../../generators/sections/coding_activity/readme.py) | sections / coding_activity |
| [generators/sections/coding_activity/weather_states.py](../../generators/sections/coding_activity/weather_states.py) | sections / coding_activity |
| [generators/sections/contribution_universe/generate.py](../../generators/sections/contribution_universe/generate.py) | sections / contribution_universe |
| [generators/sections/contribution_universe/readme.py](../../generators/sections/contribution_universe/readme.py) | sections / contribution_universe |
| [generators/sections/engineering/diagrams.py](../../generators/sections/engineering/diagrams.py) | sections / engineering |
| [generators/sections/engineering/generate.py](../../generators/sections/engineering/generate.py) | sections / engineering |
| [generators/sections/engineering/pipeline.py](../../generators/sections/engineering/pipeline.py) | sections / engineering |
| [generators/sections/engineering/templates/original-engineering-content.html](../../generators/sections/engineering/templates/original-engineering-content.html) | sections / engineering |
| [generators/sections/flagship/artwork.py](../../generators/sections/flagship/artwork.py) | sections / flagship |
| [generators/sections/flagship/generate.py](../../generators/sections/flagship/generate.py) | sections / flagship |
| [generators/sections/flagship/header_art.py](../../generators/sections/flagship/header_art.py) | sections / flagship |
| [generators/sections/github_insights/generate.py](../../generators/sections/github_insights/generate.py) | sections / github_insights |
| [generators/sections/github_insights/readme.py](../../generators/sections/github_insights/readme.py) | sections / github_insights |
| [generators/sections/header/generate.py](../../generators/sections/header/generate.py) | sections / header |
| [generators/sections/header/header_art.py](../../generators/sections/header/header_art.py) | sections / header |
| [generators/sections/header/header_cards.py](../../generators/sections/header/header_cards.py) | sections / header |
| [generators/sections/header/header_public.py](../../generators/sections/header/header_public.py) | sections / header |
| [generators/sections/header/header_readme.py](../../generators/sections/header/header_readme.py) | sections / header |
| [generators/sections/header/hero-banner/generate.py](../../generators/sections/header/hero-banner/generate.py) | sections / header |
| [generators/sections/header/hero-banner/renderer.py](../../generators/sections/header/hero-banner/renderer.py) | sections / header |
| [generators/sections/header/professional-status/generate.py](../../generators/sections/header/professional-status/generate.py) | sections / header |
| [generators/sections/header/professional-status/renderer.py](../../generators/sections/header/professional-status/renderer.py) | sections / header |
| [generators/sections/language_analytics/generate.py](../../generators/sections/language_analytics/generate.py) | sections / language_analytics |
| [generators/sections/language_analytics/readme.py](../../generators/sections/language_analytics/readme.py) | sections / language_analytics |
| [generators/sections/project_universe/canvas.py](../../generators/sections/project_universe/canvas.py) | sections / project_universe |
| [generators/sections/project_universe/constellation.py](../../generators/sections/project_universe/constellation.py) | sections / project_universe |
| [generators/sections/project_universe/galaxy.py](../../generators/sections/project_universe/galaxy.py) | sections / project_universe |
| [generators/sections/project_universe/generate.py](../../generators/sections/project_universe/generate.py) | sections / project_universe |
| [generators/sections/project_universe/launch.py](../../generators/sections/project_universe/launch.py) | sections / project_universe |
| [generators/sections/project_universe/map.py](../../generators/sections/project_universe/map.py) | sections / project_universe |
| [generators/sections/project_universe/metro.py](../../generators/sections/project_universe/metro.py) | sections / project_universe |
| [generators/sections/project_universe/solar.py](../../generators/sections/project_universe/solar.py) | sections / project_universe |
| [generators/sections/technical_expertise/generate.py](../../generators/sections/technical_expertise/generate.py) | sections / technical_expertise |
| [generators/utilities/publish-header.sh](../../generators/utilities/publish-header.sh) | utilities / publish-header.sh |

## Shared implementation

The SVG builder supplies node, local_ref, load_config, serialize and write_asset. ElementTree handles XML serialization and text escaping; write_asset uses temporary output replacement. The components tree contains motion, effects, gradients, portrait and typography helpers. Analytics collectors supply normalized public values; section renderers also have specific canvas/diagram modules. Do not assume all section artwork uses one renderer implementation.

See [generation pipeline](generation-pipeline.md), [regeneration](../maintenance/regeneration.md) and [asset manifest](../../ASSET_MANIFEST.json).
