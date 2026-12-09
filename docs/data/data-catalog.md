# Canonical data catalog

The inspected tree contains 35 JSON files across the profile data subsystem and the separate website fallback. This catalog enumerates exact paths. It does not assert that every record is fresh, independently verified or formally schema-validated. Source records and derived outputs have different ownership.

| File | Storage layer | Tracked bytes at inspection |
| --- | --- | ---: |
| [profile-system/data/achievements/hackathons.json](../../profile-system/data/achievements/hackathons.json) | Curated input | 3015 |
| [profile-system/data/analytics/status/engineering-snapshot.json](../../profile-system/data/analytics/status/engineering-snapshot.json) | Collector observation | 3857 |
| [profile-system/data/analytics/status/flagship-links.json](../../profile-system/data/analytics/status/flagship-links.json) | Collector observation | 1711 |
| [profile-system/data/analytics/status/header-snapshot.json](../../profile-system/data/analytics/status/header-snapshot.json) | Collector observation | 16942 |
| [profile-system/data/packages/registry.json](../../profile-system/data/packages/registry.json) | Curated input | 343 |
| [profile-system/data/projects/engineering-performance.json](../../profile-system/data/projects/engineering-performance.json) | Curated input | 820 |
| [profile-system/data/projects/production-metrics.json](../../profile-system/data/projects/production-metrics.json) | Curated input | 152 |
| [profile-system/data/public/achievement-milestones.json](../../profile-system/data/public/achievement-milestones.json) | Public representation | 8397 |
| [profile-system/data/public/achievements.json](../../profile-system/data/public/achievements.json) | Public representation | 5135 |
| [profile-system/data/public/coding-activity.json](../../profile-system/data/public/coding-activity.json) | Public representation | 1778 |
| [profile-system/data/public/contribution-calendar.json](../../profile-system/data/public/contribution-calendar.json) | Public representation | 5014 |
| [profile-system/data/public/contribution-universe.json](../../profile-system/data/public/contribution-universe.json) | Public representation | 21474 |
| [profile-system/data/public/decision-framework.json](../../profile-system/data/public/decision-framework.json) | Public representation | 717 |
| [profile-system/data/public/delivery-pipeline.json](../../profile-system/data/public/delivery-pipeline.json) | Public representation | 2740 |
| [profile-system/data/public/developer-activity.json](../../profile-system/data/public/developer-activity.json) | Public representation | 1565 |
| [profile-system/data/public/developer-identity.json](../../profile-system/data/public/developer-identity.json) | Public representation | 1470 |
| [profile-system/data/public/developer-passport.json](../../profile-system/data/public/developer-passport.json) | Public representation | 468 |
| [profile-system/data/public/developer-profile.json](../../profile-system/data/public/developer-profile.json) | Public representation | 5866 |
| [profile-system/data/public/engineering-evidence.json](../../profile-system/data/public/engineering-evidence.json) | Public representation | 7468 |
| [profile-system/data/public/engineering-impact.json](../../profile-system/data/public/engineering-impact.json) | Public representation | 5833 |
| [profile-system/data/public/engineering-mindset.json](../../profile-system/data/public/engineering-mindset.json) | Public representation | 1230 |
| [profile-system/data/public/engineering-profile.json](../../profile-system/data/public/engineering-profile.json) | Public representation | 465 |
| [profile-system/data/public/flagship-projects.json](../../profile-system/data/public/flagship-projects.json) | Public representation | 14913 |
| [profile-system/data/public/github-insights.json](../../profile-system/data/public/github-insights.json) | Public representation | 83372 |
| [profile-system/data/public/github-statistics.json](../../profile-system/data/public/github-statistics.json) | Public representation | 3307 |
| [profile-system/data/public/innovation-framework.json](../../profile-system/data/public/innovation-framework.json) | Public representation | 582 |
| [profile-system/data/public/language-analytics.json](../../profile-system/data/public/language-analytics.json) | Public representation | 8212 |
| [profile-system/data/public/latest-repositories.json](../../profile-system/data/public/latest-repositories.json) | Public representation | 4014 |
| [profile-system/data/public/production-metrics.json](../../profile-system/data/public/production-metrics.json) | Public representation | 2000 |
| [profile-system/data/public/project-performance.json](../../profile-system/data/public/project-performance.json) | Public representation | 2371 |
| [profile-system/data/public/project-universe.json](../../profile-system/data/public/project-universe.json) | Public representation | 18639 |
| [profile-system/data/public/research-signals.json](../../profile-system/data/public/research-signals.json) | Public representation | 2240 |
| [profile-system/data/public/security-framework.json](../../profile-system/data/public/security-framework.json) | Public representation | 865 |
| [profile-system/data/public/system-design.json](../../profile-system/data/public/system-design.json) | Public representation | 1224 |
| [world/public/data/github-profile.json](../../world/public/data/github-profile.json) | Website fallback | 5711 |

## Maintenance

Review the producer and downstream consumers before editing. For a curated input preserve provenance and supplied wording; for a collected snapshot retain source state and observation timestamps; for a derived output update the owning generator. Do not copy data between stores to make counts agree. Use the [data dictionary](data-dictionary.md) for observed field structures and [output ownership](../../profile-system/config/output-ownership.json) for publication boundaries. Do not include raw private provider records, credentials or unnecessary personal data.
