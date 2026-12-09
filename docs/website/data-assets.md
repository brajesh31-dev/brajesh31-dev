# Website public data, assets and trust boundaries

## Data layers

The website consumes repository public snapshots and static local data modules. The [public project catalog](../../profile-system/data/public/flagship-projects.json) is shared by React data mapping, build-time case generation and numbered sitemap order. [Project universe records](../../profile-system/data/public/project-universe.json), [achievement records](../../profile-system/data/public/achievements.json), [achievement milestones](../../profile-system/data/public/achievement-milestones.json) and related public snapshots describe defined collection scopes. See [data handbook](../data/README.md) for schemas and provenance. Do not edit the website to fabricate missing metrics.

The [fallback data producer](../../scripts/developer-universe/generate-public-data.mjs) separately writes world/public/data/github-profile.json. It does not own the internal profile snapshots. Read [workflow guide](../workflows/update-developer-universe.md) for refresh and propagation limits. Public data may be historical, cached or unavailable; a successful build is not a fresh collection. Use timestamps, measurement units and source status, not visual impressions, when assessing freshness.

## Assets

Original assets and generated assets have distinct owners; consult [asset handbook](../assets/README.md), [manifest](../../profile-system/ASSET_MANIFEST.json) and [ownership registry](../../profile-system/config/output-ownership.json). Case generator emits theme and still artwork variants; the shared script chooses light/dark and paused variants and provides an original-link fallback. Preserve original artwork paths, attribution and redistribution constraints. Do not infer image rights from a public URL.

## Privacy and local state

Browser interactions are local unless source explicitly opens an external destination. Contact draft preparation is not automatic delivery, terminal is not a real OS, and case demonstrations do not execute the showcased backend. Some components use browser storage; inspect page source and [privacy policy](../../PRIVACY.md) before adding keys or retaining user input. No provider secrets should enter the Vite browser bundle. The public [privacy page](https://brajesh31-dev.github.io/brajesh31-dev/privacy-policy/) and [data transparency page](https://brajesh31-dev.github.io/brajesh31-dev/data-transparency/) describe these boundaries, not external provider guarantees.
