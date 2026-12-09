# Data dictionary — repository, research and website records

Observed structure at the documentation checkpoint; array lengths are snapshot observations, not universal constraints. Inspect producer code for types, scopes and validation.

## profile-system/data/public/project-universe.json

[Canonical file](../../profile-system/data/public/project-universe.json)

| Field | Observed type | Nested keys / observed array length |
| --- | --- | --- |
| `version` | number |  |
| `username` | string |  |
| `displayName` | string |  |
| `profileUrl` | string |  |
| `avatarUrl` | string |  |
| `publicRepositoryCount` | number |  |
| `repositories` | array | length 15; id, name, fullName, url, description, homepage, createdAt, updatedAt, pushedAt, language, languages, languageCheckedAt, stars, forks, topics, archived, fork, disabled, visibility, defaultBranch |
| `generatedAt` | string |  |
| `lastSuccessfulRefresh` | string |  |
| `cached` | boolean |  |
| `eligibleRepositoryCount` | number |  |
| `eligibleRepositoryStars` | number |  |
| `artworkSha256` | string |  |

## profile-system/data/public/research-signals.json

[Canonical file](../../profile-system/data/public/research-signals.json)

| Field | Observed type | Nested keys / observed array length |
| --- | --- | --- |
| `schemaVersion` | number |  |
| `title` | string |  |
| `developer` | string |  |
| `github` | string |  |
| `metrics` | array | length 4; metricId, label, value, displayValue, unit, source, scope, measurementPeriod, lastSuccessfulAt, lastAttemptedAt, verificationStatus, status, evidenceUrl, samples |
| `visualStatus` | string |  |

## profile-system/data/public/security-framework.json

[Canonical file](../../profile-system/data/public/security-framework.json)

| Field | Observed type | Nested keys / observed array length |
| --- | --- | --- |
| `schemaVersion` | number |  |
| `developer` | string |  |
| `github` | string |  |
| `practices` | array | length 8; 0, 1, 2 |

## profile-system/data/public/system-design.json

[Canonical file](../../profile-system/data/public/system-design.json)

| Field | Observed type | Nested keys / observed array length |
| --- | --- | --- |
| `schemaVersion` | number |  |
| `developer` | string |  |
| `github` | string |  |
| `inputs` | array | length 4; 0, 1 |
| `layers` | array | length 5; 0, 1, 2, 3, 4 |
| `outputs` | array | length 4; 0, 1 |
| `workflow` | array | length 5 |

## world/public/data/github-profile.json

[Canonical file](../../world/public/data/github-profile.json)

| Field | Observed type | Nested keys / observed array length |
| --- | --- | --- |
| `generatedAt` | string |  |
| `source` | string |  |
| `profile` | object | login, publicRepos, followers, following |
| `repositories` | array | length 15; name, url, description, stars, forks, language, updatedAt |
| `languages` | object | TypeScript, Python, JavaScript, CSS, Shell, HTML, HCL, Dockerfile, PowerShell, SCSS, C++, CMake |

See [dictionary index](data-dictionary.md).
