# Coding time and productivity

## 1. Scope and meaning

Authenticated coding-time collection is distinct from GitHub activity. WakaTime public profile is https://wakatime.com/@Brajesh31; the public link does not provide authenticated all-time measurements. coding-activity.json has clock and weather records. Clock data includes from/to, timezone, hours and repositories; weather uses weeks, state, change and relativeChange. The observatory sets Asia/Kolkata, 365 commit days, 8 chart weeks and 26 baseline weeks.

This guide concerns the complete repository data architecture, not only the website. The main README remains protected during the documentation programme.

## 2. Canonical implementation

| Source path | Responsibility |
| --- | --- |
| [profile-system/data/public/coding-activity.json](../../profile-system/data/public/coding-activity.json) | Public record, curated input or source observation |
| [profile-system/config/layout/coding-activity/observatory.json](../../profile-system/config/layout/coding-activity/observatory.json) | Configuration and scope |
| [profile-system/config/integrations/wakatime.json](../../profile-system/config/integrations/wakatime.json) | Configuration and scope |
| [profile-system/config/integrations/github-time.json](../../profile-system/config/integrations/github-time.json) | Configuration and scope |
| [profile-system/generators/analytics/coding_activity.py](../../profile-system/generators/analytics/coding_activity.py) | Collector or derivation implementation |

## 3. Contract and change procedure

Inspect the actual JSON field shape and consuming source before changing any data. Identify whether a record is curated, collected or derived, and which producer owns it. Preserve original field types, units, identifier stability and null behavior. Record the exact revision and source observation time; update producer and consumers together rather than manually editing unrelated generated artifacts. Run cached generation only in a disposable checkout; generation may alter controlled README regions. For live collection review credentials, bounded requests and privacy first.

## 4. Acceptance criteria

Do not convert hourly commit histogram into duration or weather labels into real weather. Check source, timeframe, local timezone and provider configuration.

Compare against the actual source data, run the relevant existing validation and report the tested revision. The data catalog is an inventory, not a claim that every value has been independently verified. External-provider availability may differ from the committed snapshot.

## 5. Related references

See [data index](README.md), [data catalog](data-catalog.md), [data dictionary](data-dictionary.md), [privacy](../../PRIVACY.md), [security](../../SECURITY.md) and [profile documentation](../profile/README.md). Detailed provider and workflow operation belongs to R04; release acceptance belongs to R06.
