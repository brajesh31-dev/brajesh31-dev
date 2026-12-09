# Data dictionary — curated inputs and first public records

This is an observed structural inventory, not a replacement for the producer's schema. Array lengths and field presence refer to the inspected snapshot. Nulls are allowed only where the actual contract permits them; a sample value does not define a universal type. No credential values or raw provider payloads are reproduced.

## profile-system/data/achievements/hackathons.json

[Canonical file](../../profile-system/data/achievements/hackathons.json)

| Field | Observed type | Nested keys / observed array length |
| --- | --- | --- |
| `version` | number |  |
| `events` | array | length 8; event, achievementType, awardCategory, participationType, result, date, eventUrl, evidenceUrl, verificationStatus, publicationStatus |

## profile-system/data/analytics/status/engineering-snapshot.json

[Canonical file](../../profile-system/data/analytics/status/engineering-snapshot.json)

| Field | Observed type | Nested keys / observed array length |
| --- | --- | --- |
| `releases` | object | source, status, lastAttemptedAt, lastSuccessfulAt, errorCategory, data |
| `workflows` | object | source, status, lastAttemptedAt, lastSuccessfulAt, errorCategory, data |

## profile-system/data/analytics/status/flagship-links.json

[Canonical file](../../profile-system/data/analytics/status/flagship-links.json)

| Field | Observed type | Nested keys / observed array length |
| --- | --- | --- |
| `bharat-xr-platform` | object | website |
| `agrotech-ai` | object | repository |
| `glaucoma-detection` | object | repository |
| `multi-agent-observability` | object | repository |
| `influencer-sponsor-platform` | object | repository |
| `arexa-website` | object | website |
| `bharatxr-ambassador-portal` | object | website |
| `ar-core-studio` | object | repository |
| `self-healing-ids` | object | repository |
| `speech-emotion-detection` | object | repository |

## profile-system/data/analytics/status/header-snapshot.json

[Canonical file](../../profile-system/data/analytics/status/header-snapshot.json)

| Field | Observed type | Nested keys / observed array length |
| --- | --- | --- |
| `version` | number |  |
| `sources` | object | github, pullRequests, graphql, wakatime, githubTime, views, registry, downloads |

## profile-system/data/packages/registry.json

[Canonical file](../../profile-system/data/packages/registry.json)

| Field | Observed type | Nested keys / observed array length |
| --- | --- | --- |
| `version` | number |  |
| `packages` | array | length 1; name, maintainer, repository, evidence |
| `candidates` | array | length 4 |

## profile-system/data/projects/engineering-performance.json

[Canonical file](../../profile-system/data/projects/engineering-performance.json)

| Field | Observed type | Nested keys / observed array length |
| --- | --- | --- |
| `version` | number |  |
| `activeProject` | string |  |
| `projects` | object | autonomous-self-healing |

## profile-system/data/projects/production-metrics.json

[Canonical file](../../profile-system/data/projects/production-metrics.json)

| Field | Observed type | Nested keys / observed array length |
| --- | --- | --- |
| `version` | number |  |
| `metrics` | object | detection-trend, cost-trend, availability-bars, audit-indicators |

## profile-system/data/public/achievement-milestones.json

[Canonical file](../../profile-system/data/public/achievement-milestones.json)

| Field | Observed type | Nested keys / observed array length |
| --- | --- | --- |
| `version` | number |  |
| `username` | string |  |
| `mode` | string |  |
| `badgeCount` | number |  |
| `localCount` | number |  |
| `badges` | array | length 32; source, alt, local, displaySource |
| `holopin` | object | profile, image |
| `note` | string |  |

## profile-system/data/public/achievements.json

[Canonical file](../../profile-system/data/public/achievements.json)

| Field | Observed type | Nested keys / observed array length |
| --- | --- | --- |
| `schemaVersion` | number |  |
| `title` | string |  |
| `developer` | string |  |
| `github` | string |  |
| `metrics` | array | length 4; metricId, label, value, displayValue, unit, source, scope, measurementPeriod, lastSuccessfulAt, lastAttemptedAt, verificationStatus, status, evidenceUrl |
| `events` | array | length 8; event, achievementType, awardCategory, participationType, result, date, eventUrl, evidenceUrl, verificationStatus, publicationStatus |

## profile-system/data/public/coding-activity.json

[Canonical file](../../profile-system/data/public/coding-activity.json)

| Field | Observed type | Nested keys / observed array length |
| --- | --- | --- |
| `version` | number |  |
| `username` | string |  |
| `clock` | object | status, lastSuccessfulAt, data |
| `weather` | object | status, lastSuccessfulAt, data |
| `sources` | object | clock, weather |

## profile-system/data/public/contribution-calendar.json

[Canonical file](../../profile-system/data/public/contribution-calendar.json)

| Field | Observed type | Nested keys / observed array length |
| --- | --- | --- |
| `schemaVersion` | number |  |
| `developer` | string |  |
| `github` | string |  |
| `scope` | string |  |
| `total` | number |  |
| `from` | string |  |
| `to` | string |  |
| `activeDays` | number |  |
| `calendarWeeks` | array | length 51; from, to, count |
| `weeklyFrom` | string |  |
| `weeklyTo` | string |  |
| `weekly` | array | length 52 |

## profile-system/data/public/contribution-universe.json

[Canonical file](../../profile-system/data/public/contribution-universe.json)

| Field | Observed type | Nested keys / observed array length |
| --- | --- | --- |
| `version` | number |  |
| `username` | string |  |
| `status` | string |  |
| `source` | string |  |
| `lastSuccessfulAt` | string |  |
| `from` | string |  |
| `to` | string |  |
| `total` | number |  |
| `activeDays` | number |  |
| `daily` | array | length 365; date, count |

## profile-system/data/public/decision-framework.json

[Canonical file](../../profile-system/data/public/decision-framework.json)

| Field | Observed type | Nested keys / observed array length |
| --- | --- | --- |
| `schemaVersion` | number |  |
| `developer` | string |  |
| `github` | string |  |
| `factors` | array | length 8; 0, 1, 2 |

## profile-system/data/public/delivery-pipeline.json

[Canonical file](../../profile-system/data/public/delivery-pipeline.json)

| Field | Observed type | Nested keys / observed array length |
| --- | --- | --- |
| `schemaVersion` | number |  |
| `developer` | string |  |
| `github` | string |  |
| `travelSeconds` | number |  |
| `scenarioSeconds` | number |  |
| `stages` | array | length 16; 0, 1, 2, 3, 4 |
| `cloud` | array | length 5; 0, 1, 2, 3 |
| `legend` | array | length 6; 0, 1 |
| `scope` | string |  |

## profile-system/data/public/developer-activity.json

[Canonical file](../../profile-system/data/public/developer-activity.json)

| Field | Observed type | Nested keys / observed array length |
| --- | --- | --- |
| `schemaVersion` | number |  |
| `title` | string |  |
| `developer` | string |  |
| `github` | string |  |
| `metrics` | array | length 3; metricId, label, value, displayValue, unit, source, scope, measurementPeriod, lastSuccessfulAt, lastAttemptedAt, verificationStatus, status, evidenceUrl |

See [data dictionary index](data-dictionary.md) for the other volumes and semantic definitions. Inspect the actual producer before editing.
