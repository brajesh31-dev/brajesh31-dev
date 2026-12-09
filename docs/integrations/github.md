# GitHub REST and GraphQL integration

## Implementation

The [header collector](../../profile-system/generators/analytics/header_sources.py) uses api.github.com for REST, public PR search and GraphQL contribution calendar. [GitHub configuration](../../profile-system/config/integrations/github.json) sets 365 days, excludes the profile repository from configured inventory and disables forks. That setting is scoped to consumers of this config, not a promise that every GitHub view uses identical inclusion criteria.

REST uses GITHUB_TOKEN; GraphQL prefers PROFILE_GITHUB_READ_TOKEN and falls back to GITHUB_TOKEN. Public search, API pagination, rate limits and credential visibility can affect completeness. Treat repository counts, PR counts and contribution calendar as distinct metrics. A GitHub contribution is not equivalent to a commit or an hour of work.

## Other consumers

[Project universe collector](../../profile-system/generators/analytics/project_universe.py) maintains repository inventory and language details, using a seven-day language cache subject to unchanged push time, primary language and default branch. [Coding activity](../../profile-system/generators/analytics/coding_activity.py) and [GitHub insights](../../profile-system/generators/analytics/github_insights.py) derive additional signals with cache and source boundaries. The separate [website fallback refresh](../workflows/update-developer-universe.md) publishes its own JSON, not the internal profile snapshots.

## Verification and failure

Check username, period, data scope, last successful fetch and rate-limit/schema errors. Never replace unknown or unavailable metrics with zero. A successful run can preserve cached data. Do not expand read scope just to display private repositories or activity. Inspect the public projection and not only provider responses before publishing.
