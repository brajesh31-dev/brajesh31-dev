# Cache and fallback contracts

A retained observation is useful only when its age and status remain visible. The header source record distinguishes lastAttemptedAt and lastSuccessfulAt; current, failed, pending_setup, not_configured, unavailable and live_badge have distinct meanings. Some derived records use cached or inventoryCached and their own timestamp fields. Do not generalize one schema to all providers.

## Recovery

If live collection fails, inspect sanitized errorCategory and the last successful record; retain it according to actual collector behavior. Do not fabricate zero values or recalculate a time-based metric from another unit. The project inventory and avatar cache support reproducible offline generation. The website fallback and optional public workflow refresh are separate mechanisms.

Validate both successful and missing/error paths where supported. Never expose raw private provider data or credentials. See [freshness](../../../docs/data/data-freshness.md), [data schemas](../../../docs/data/data-schemas.md), and [security](../../../SECURITY.md).
