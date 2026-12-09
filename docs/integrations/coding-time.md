# Coding time: WakaTime and GitHub activity aggregation

## WakaTime

Public profile: [Brajesh31](https://wakatime.com/@Brajesh31). The [integration configuration](../../profile-system/config/integrations/wakatime.json) records the account identifier and tracking start 2025-09-09. The public handle is separate from the current GitHub username. The [header collector](../../profile-system/generators/analytics/header_sources.py) uses Basic authorization derived from WAKATIME_API_KEY, checks /users/current against the configured account ID, then reads /users/current/all_time_since_today. It requires is_up_to_date true and returns seconds scoped to WakaTime account all-time.

Missing keys produce pending_setup; identity mismatch, pending provider data or other errors must not be converted into invented coding time. Tracking start is context, not proof that every coding event was recorded. Displayed units should be converted from validated seconds. Inspect lastSuccessfulAt and source status before calling a figure current.

## GitHub time

The [GitHub time configuration](../../profile-system/config/integrations/github-time.json) specifies activitywatch-aggregate and github.com. At the inspected revision endpoint and trackingStart are null. This means it is not configured, even if GITHUB_TIME_API_TOKEN exists. The collector validates the returned domain, from date, through date and seconds only when token, endpoint and tracking start are all present.

GitHub commit timestamps, contribution count and WakaTime coding time are not measurements of time spent browsing github.com. Do not estimate one from another. Only an approved aggregate source with explicit collection and privacy boundaries can supply this metric.

## Setup and checks

Configure secrets through Actions, not the browser. Verify account identity and source status in the next header refresh. Do not publish API keys, raw activity logs or account-specific telemetry beyond the approved public fields. See [credentials](../workflows/credentials.md).
