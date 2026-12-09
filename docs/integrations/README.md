# Provider integrations

This handbook describes actual collection and rendering boundaries, not a list of services that merely appear in project technology badges. Provider-specific credentials stay on the runner. Public static output is a separate trust boundary.

| Provider | Guide |
| --- | --- |
| GitHub REST, GraphQL and public PR search | [GitHub](github.md) |
| WakaTime and configured GitHub-time aggregation | [Coding time](coding-time.md) |
| npm registry and downloads | [npm](npm.md) |
| Medium feed | [Medium](medium.md) |
| External badges and links | [External displays](external-displays.md) |

The [header collector](../../profile-system/generators/analytics/header_sources.py) records source, status, lastAttemptedAt, lastSuccessfulAt, errorCategory and data. Failure preserves the last valid data when present, rather than inventing measurements. A missing configuration may produce pending_setup, not_configured or unavailable; a live badge can be identified as live_badge rather than a numeric snapshot. See [data handbook](../data/README.md), [credentials](../workflows/credentials.md) and [automation index](../workflows/README.md).
