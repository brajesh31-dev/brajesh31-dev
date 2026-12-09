# Page 17 — Research Publication Library

## Route and implementation

- Canonical destination: [Research Publication Library](https://brajesh31-dev.github.io/brajesh31-dev/#publication-library)
- Component: [ElectricPublications.tsx](../../../world/src/ElectricPublications.tsx).
- Route/section contract: [navigation.ts](../../../world/src/navigation.ts); number in [sitemap.ts](../../../world/site-information/sitemap.ts).
- React hash view within shared App and SiteHeader; not a separate HTML document.

## Purpose and scope

Research collection, disciplines, chronology, reading desk and original archive; distinguish reference collection from authored publications. The website representation must not be confused with a remotely hosted service or independent verification.

## Page structure

| Anchor | Section |
| --- | --- |
| [pl-top](https://brajesh31-dev.github.io/brajesh31-dev/#pl-top) | Publication Library entrance |
| [pl-catalog](https://brajesh31-dev.github.io/brajesh31-dev/#pl-catalog) | Research collection |
| [pl-disciplines](https://brajesh31-dev.github.io/brajesh31-dev/#pl-disciplines) | Research disciplines |
| [pl-timeline](https://brajesh31-dev.github.io/brajesh31-dev/#pl-timeline) | Research chronology |
| [pl-reading](https://brajesh31-dev.github.io/brajesh31-dev/#pl-reading) | Reading desk |
| [pl-archive](https://brajesh31-dev.github.io/brajesh31-dev/#pl-archive) | Original research archive |
| [pl-transparency](https://brajesh31-dev.github.io/brajesh31-dev/#pl-transparency) | Publication transparency |
| [pl-next](https://brajesh31-dev.github.io/brajesh31-dev/#pl-next) | Continue exploring publications |
| [pl-collaboration](https://brajesh31-dev.github.io/brajesh31-dev/#pl-collaboration) | Research collaboration |

## Implementation dependencies and interactions

Observed local imports: `./navigation`, `./publication-data`, `./electric.css`, `./electric-publications.css`. CSS entries identify direct style dependencies; shared styles apply through App. Observed React useState bindings: `failed`, `query`, `saved`, `copyStatus`. These are local state bindings, not an exhaustive handler inventory. Direct browser storage calls observed: `sessionStorage.getItem`, `sessionStorage.setItem`. Review storage scope and clearing behavior in source. Preserve existing data sources and never add sensitive client-side credentials.

## Navigation, accessibility and responsive layout

Keep primary navigation stable across views, use contextual section hashes and preserve footer destinations. Test direct entry from another view, labeled keyboard controls, visible focus, heading hierarchy, mobile layout and reduced motion. Ensure local images resolve and distinguish remote-provider failures. User-entered content must remain safely rendered.

## Acceptance and maintenance

Check volume deep links, filters and reading dialogs, citation links and authorship/provenance. Use [all-page acceptance](../../../profile-system/validation/checks/verify_all_pages.mjs) and [route audit](../../../profile-system/validation/checks/verify_website_routes.mjs) against a built candidate. Record exact revision and actual outcomes. This guide is not a fresh test result. Keep navigation, search and sitemap synchronized when changing routes. See [website handbook](../README.md).
