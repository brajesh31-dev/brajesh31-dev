# APIs and public data interfaces

## 1. Interface boundary

This project does not implement a dedicated HTTP API server, authentication middleware or external service SLA. It does consume external APIs through runner-side collectors and exposes committed public JSON files as static resources. The website also supports a user-initiated public Actions refresh. These are distinct interfaces with distinct trust boundaries.

## 2. External source adapters

| Adapter | Source | Scope |
| --- | --- | --- |
| header_sources.py | GitHub REST, PR search and GraphQL | Bounded public account and contribution aggregates |
| header_sources.py | WakaTime and optional GitHub Time | Configured aggregate coding activity |
| header_sources.py | npm registry and downloads | Package metadata and defined download windows |
| project_universe.py | GitHub repository inventory | Normalized public repository records and language observations |
| coding_activity.py | GitHub REST and GraphQL | Default-branch commit hours and complete contribution weeks |
| github_insights.py | Public supplemental GitHub signals | Repository indicators, contribution series and external sources |
| engineering_evidence.py | GitHub release and workflow metadata | Public records with separate freshness |
| flagship_links.py | Approved HTTPS and repository destinations | Recorded access/verification status |

See [collector catalog](data/collection-pipeline.md) and [schema guide](data/data-schemas.md). Providers can fail, rate-limit or change independently; source status is part of the contract.

## 3. Canonical static data

Public records under profile-system/data/public/ are versioned JSON consumed by generators and website components. Some use version and others schemaVersion; inspect actual schema before adding a field. No universal REST compatibility promise is made. The website's separate world/public/data/github-profile.json contains generatedAt, source, profile, repositories and languages. It is a bounded static snapshot, not a live endpoint with query parameters.

## 4. Source observations

The header schema requires eight named sources, each with source, status, lastAttemptedAt, lastSuccessfulAt, errorCategory and data. Consumers must distinguish last attempt and last success. Missing or not configured records are not zero. Engineering and link snapshots have their own structures; do not force them into an unrelated schema.

## 5. Browser requests and storage

The Website Status page can explicitly request up to 30 public Actions runs through GitHub's API without credentials; it retains existing observations on failure and does not persist the sample. Contact preparation is local and is not a POST to a backend. Session storage is documented in [storage architecture](database.md).

Never embed collection secrets in public JSON, SVG URLs or Vite variables. Use the credential names in [.env.example](../.env.example) and inspect the workflow definitions; provider setup remains optional for offline viewing.

## 6. Changing an interface

Record producer, consumers, field types, null behavior, units, scope, version and migration plan. Update relevant tests and documentation together. Do not publish a private record merely because its shape matches an existing schema. Detailed provider setup and permissions belong to R04.
