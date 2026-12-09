# Configuration reference

## 1. Organization

Canonical configuration resides under profile-system/config/. Separate identity, provider details, theme values, timing and section layout so changes can be reviewed independently of rendering. The website has its own package, Vite and TypeScript configuration. Generated output is not a configuration source.

| Group | Purpose |
| --- | --- |
| identity/ | Developer identity, availability and professional links |
| integrations/ | GitHub, WakaTime, GitHub Time, npm, view provider and component destinations |
| themes/ | Dark and light palettes |
| animations/ | Header divider, hero, professional status and typing timing |
| layout/header/ | Header composition, dashboard, cards, recent activity, banner and buttons |
| layout/about/ | Identity, passport, Mixtape and mindset layouts |
| layout/engineering/ | Framework layouts and original content records |
| layout/flagship-projects/ | Curated project definitions |
| layout/project-universe/ | Design, limits and language color mappings |
| layout/coding-activity/ | Observatory window, timezone and weather thresholds |
| layout/language-analytics/ | Language exhibit design |
| output-ownership.json | Machine-readable independent publication destinations |

See the [configuration inventory](../profile-system/documentation/architecture/configuration-reference.md) for exact files and field shapes. Do not manually modify the root README in the current programme.

## 2. Actual configuration examples

The GitHub integration defines periodDays 365, excludes the profile repository in its configured scope and sets includeForks false. The project universe limit file separately defines constellation 4, launch 6, galaxy 10, moons 10, comets 3, metro 10 and map 10. These are presentation limits, not repository totals. The coding observatory defines Asia/Kolkata, a 365-day commit window, eight chart weeks and 26 baseline weeks. Its thresholds are classification settings, not scientific weather measurements.

## 3. Sensitive values

Public integration configuration may contain identifiers and URLs. Secrets belong in the runner environment and repository settings, never in tracked JSON. The WakaTime profile is https://wakatime.com/@Brajesh31; badge account identifiers and authenticated API access remain separate. See [.env.example](../.env.example) for supported names.

## 4. Validation and change procedure

Inspect the consuming generator before editing a key. Confirm type, unit, bounds, default and dependencies. Check both theme variants and accessibility. Generate in an isolated copy, examine changed assets and public data, and validate scope before any authorized publication. Avoid global search/replace across historical data or artwork. For output ownership changes, inspect every workflow using the path and prevent competing writers.

## 5. Versioning

The header snapshot schema has version 1; configuration files do not all share one version scheme. Do not invent a global configuration schema. Keep changes backward-compatible where practical and document intentional migrations. Full workflow credential setup is R04; full release validation is R06.
