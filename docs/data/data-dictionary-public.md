# Data dictionary — identity, engineering and analytics records

Observed structure at the documentation checkpoint, not a universal schema or an independent validation of values. Array sizes are snapshot observations. Inspect producer code for constraints; no raw private responses or credentials are reproduced.

## profile-system/data/public/developer-identity.json

[Canonical file](../../profile-system/data/public/developer-identity.json)

| Field | Observed type | Nested keys / observed array length |
| --- | --- | --- |
| `schemaVersion` | number |  |
| `developer` | string |  |
| `github` | string |  |
| `rows` | array | length 12; 0, 1 |
| `stats` | array | length 5; 0, 1 |
| `portfolio` | string |  |
| `avatarSource` | string |  |
| `avatarSha256` | string |  |

## profile-system/data/public/developer-passport.json

[Canonical file](../../profile-system/data/public/developer-passport.json)

| Field | Observed type | Nested keys / observed array length |
| --- | --- | --- |
| `schemaVersion` | number |  |
| `developer` | string |  |
| `github` | string |  |
| `emblem` | string |  |
| `creativeIdentity` | string |  |
| `rows` | array | length 4; 0, 1 |
| `stamps` | array | length 3 |

## profile-system/data/public/developer-profile.json

[Canonical file](../../profile-system/data/public/developer-profile.json)

| Field | Observed type | Nested keys / observed array length |
| --- | --- | --- |
| `schemaVersion` | number |  |
| `title` | string |  |
| `developer` | string |  |
| `github` | string |  |
| `identity` | object | name, username, previous_username, designation, specialization, github_url |
| `portfolio` | string |  |
| `introduction` | array | length 4 |
| `recentRepositories` | array | length 3; name, url, description, language, pushedAt, stars |
| `professionalLinks` | array | length 9; platform, identity, url |
| `avatarUrl` | string |  |
| `languages` | array | length 5; name, repositories |
| `githubSince` | string |  |
| `sourceStatus` | object | github, pullRequests, graphql, wakatime, githubTime, views, registry, downloads, achievements, project, production |

## profile-system/data/public/engineering-evidence.json

[Canonical file](../../profile-system/data/public/engineering-evidence.json)

| Field | Observed type | Nested keys / observed array length |
| --- | --- | --- |
| `schemaVersion` | number |  |
| `developer` | string |  |
| `github` | string |  |
| `cards` | array | length 8; id, category, title, description, accent, destination, scope |
| `releases` | array | length 8; repository, tag, name, url, publishedAt, prerelease |
| `workflows` | array | length 5; name, url, conclusion, updatedAt |
| `packages` | array | length 1; name, evidence |
| `research` | array | length 2; id, name, url, description, language, createdAt, stars |
| `releasesFreshness` | object | source, status, lastAttemptedAt, lastSuccessfulAt, errorCategory |
| `workflowsFreshness` | object | source, status, lastAttemptedAt, lastSuccessfulAt, errorCategory |

## profile-system/data/public/engineering-impact.json

[Canonical file](../../profile-system/data/public/engineering-impact.json)

| Field | Observed type | Nested keys / observed array length |
| --- | --- | --- |
| `schemaVersion` | number |  |
| `title` | string |  |
| `developer` | string |  |
| `github` | string |  |
| `metrics` | array | length 4; metricId, label, value, displayValue, unit, source, scope, measurementPeriod, lastSuccessfulAt, lastAttemptedAt, verificationStatus, status, evidenceUrl, samples |
| `visualStatus` | string |  |
| `packages` | array | length 1; name, evidence |
| `events` | array | length 8; event, achievementType, awardCategory, participationType, result, date, eventUrl, evidenceUrl, verificationStatus, publicationStatus |

## profile-system/data/public/engineering-mindset.json

[Canonical file](../../profile-system/data/public/engineering-mindset.json)

| Field | Observed type | Nested keys / observed array length |
| --- | --- | --- |
| `schemaVersion` | number |  |
| `developer` | string |  |
| `github` | string |  |
| `modules` | array | length 4; category, heading, accent, philosophy, description, process |

## profile-system/data/public/engineering-profile.json

[Canonical file](../../profile-system/data/public/engineering-profile.json)

| Field | Observed type | Nested keys / observed array length |
| --- | --- | --- |
| `schemaVersion` | number |  |
| `developer` | string |  |
| `github` | string |  |
| `originalTemplate` | string |  |
| `sections` | array | length 8 |
| `scope` | string |  |

## profile-system/data/public/flagship-projects.json

[Canonical file](../../profile-system/data/public/flagship-projects.json)

| Field | Observed type | Nested keys / observed array length |
| --- | --- | --- |
| `version` | number |  |
| `owner` | string |  |
| `github` | string |  |
| `portfolio` | string |  |
| `introduction` | string |  |
| `projects` | array | length 10; id, order, name, category, description, technologies, highlights, contribution, seoTitle, seoDescription, documentation, destination, destinationType, atlas, artwork |

## profile-system/data/public/github-insights.json

[Canonical file](../../profile-system/data/public/github-insights.json)

| Field | Observed type | Nested keys / observed array length |
| --- | --- | --- |
| `version` | number |  |
| `username` | string |  |
| `inventoryAt` | string |  |
| `inventoryCached` | boolean |  |
| `repositories` | array | length 15; id, name, fullName, url, description, homepage, createdAt, updatedAt, pushedAt, language, languages, languageCheckedAt, stars, forks, topics, archived, fork, disabled, visibility, defaultBranch |
| `header` | object | github, pullRequests, graphql, wakatime, githubTime, views, registry, downloads |
| `engineering` | object | releases, workflows |
| `clock` | object | status, lastSuccessfulAt, data |
| `supplemental` | object | daily, external, health, awesome |

## profile-system/data/public/github-statistics.json

[Canonical file](../../profile-system/data/public/github-statistics.json)

| Field | Observed type | Nested keys / observed array length |
| --- | --- | --- |
| `schemaVersion` | number |  |
| `title` | string |  |
| `developer` | string |  |
| `github` | string |  |
| `metrics` | array | length 6; metricId, label, value, displayValue, unit, source, scope, measurementPeriod, lastSuccessfulAt, lastAttemptedAt, verificationStatus, status, evidenceUrl |

## profile-system/data/public/innovation-framework.json

[Canonical file](../../profile-system/data/public/innovation-framework.json)

| Field | Observed type | Nested keys / observed array length |
| --- | --- | --- |
| `schemaVersion` | number |  |
| `developer` | string |  |
| `github` | string |  |
| `stages` | array | length 8; 0, 1 |

## profile-system/data/public/language-analytics.json

[Canonical file](../../profile-system/data/public/language-analytics.json)

| Field | Observed type | Nested keys / observed array length |
| --- | --- | --- |
| `version` | number |  |
| `username` | string |  |
| `source` | string |  |
| `generatedAt` | string |  |
| `cached` | boolean |  |
| `repositoryCount` | number |  |
| `totalBytes` | number |  |
| `languages` | object | Python, TypeScript, JavaScript, HTML, CSS, PowerShell, Shell, HCL, Dockerfile, SCSS, C++, CMake |
| `primaryLanguages` | object | JavaScript, Python, TypeScript, HTML, PowerShell |
| `cohortUnit` | string |  |
| `cohorts` | array | length 2; period, repositories, languages |
| `coverage` | array | length 7; group, languages, repositories |
| `matrixLimit` | number |  |
| `latestRepositoryIds` | array | length 10 |
| `repositories` | array | length 15; id, name, url, lang, created, pushed, bytes |

## profile-system/data/public/latest-repositories.json

[Canonical file](../../profile-system/data/public/latest-repositories.json)

| Field | Observed type | Nested keys / observed array length |
| --- | --- | --- |
| `schemaVersion` | number |  |
| `developer` | string |  |
| `github` | string |  |
| `lastSuccessfulAt` | string |  |
| `selection` | string |  |
| `repositories` | array | length 10; id, name, url, description, language, createdAt, stars |

## profile-system/data/public/production-metrics.json

[Canonical file](../../profile-system/data/public/production-metrics.json)

| Field | Observed type | Nested keys / observed array length |
| --- | --- | --- |
| `schemaVersion` | number |  |
| `title` | string |  |
| `developer` | string |  |
| `github` | string |  |
| `metrics` | array | length 4; metricId, label, value, displayValue, unit, source, scope, measurementPeriod, lastSuccessfulAt, lastAttemptedAt, verificationStatus, status, evidenceUrl, samples |
| `visualStatus` | string |  |

## profile-system/data/public/project-performance.json

[Canonical file](../../profile-system/data/public/project-performance.json)

| Field | Observed type | Nested keys / observed array length |
| --- | --- | --- |
| `schemaVersion` | number |  |
| `title` | string |  |
| `developer` | string |  |
| `github` | string |  |
| `metrics` | array | length 4; metricId, label, value, displayValue, unit, source, scope, measurementPeriod, lastSuccessfulAt, lastAttemptedAt, verificationStatus, status, evidenceUrl, samples |
| `visualStatus` | string |  |
| `project` | string |  |

See [data dictionary index](data-dictionary.md) for the remaining volumes and definitions.
