# Page 05 — Developer Intelligence

## Route and implementation

- Canonical destination: [Developer Intelligence](https://brajesh31-dev.github.io/brajesh31-dev/#analytics)
- Component: [ElectricIntelligence.tsx](../../../world/src/ElectricIntelligence.tsx).
- Route/section contract: [navigation.ts](../../../world/src/navigation.ts); page number in [sitemap.ts](../../../world/site-information/sitemap.ts).
- Runtime: React hash view within the shared App and SiteHeader, not a separate HTML document.

## Purpose and scope

Language analytics, repository intelligence, coding activity, engineering health, package signals and impact; distinguish cached/unknown data from real zero. This guide documents the website representation, not a claim about the live operation of external systems.

## Page structure

| Anchor | Section |
| --- | --- |
| [ei-top](https://brajesh31-dev.github.io/brajesh31-dev/#ei-top) | Developer Intelligence overview |
| [ei-languages](https://brajesh31-dev.github.io/brajesh31-dev/#ei-languages) | Programming language analytics |
| [ei-repos](https://brajesh31-dev.github.io/brajesh31-dev/#ei-repos) | Repository intelligence |
| [ei-visuals](https://brajesh31-dev.github.io/brajesh31-dev/#ei-visuals) | Language visual laboratory |
| [ei-activity](https://brajesh31-dev.github.io/brajesh31-dev/#ei-activity) | GitHub activity observatory |
| [ei-coding](https://brajesh31-dev.github.io/brajesh31-dev/#ei-coding) | Coding activity and productivity |
| [ei-health](https://brajesh31-dev.github.io/brajesh31-dev/#ei-health) | Engineering health and operations |
| [ei-packages](https://brajesh31-dev.github.io/brajesh31-dev/#ei-packages) | Package and release intelligence |
| [ei-impact](https://brajesh31-dev.github.io/brajesh31-dev/#ei-impact) | Developer impact |
| [ei-sources](https://brajesh31-dev.github.io/brajesh31-dev/#ei-sources) | Data and transparency |
| [ei-next](https://brajesh31-dev.github.io/brajesh31-dev/#ei-next) | Continue exploring intelligence |

## Implementation dependencies and interactions

Observed local imports in the component: `../../profile-system/config/integrations/wakatime.json`, `./navigation`, `../../profile-system/data/analytics/status/header-snapshot.json`, `./electric.css`, `./electric-intelligence.css`. Styles imported directly: `electric.css`, `electric-intelligence.css`. Shared navigation and global styles apply through App. Observed React useState bindings: `frozen`, `failed`, `active`, `range`, `selectedDay`, `data`, `error`, `request`, `language`, `query`. These identify local interactive state; they are not an exhaustive event-handler inventory.

## Navigation, accessibility and responsive layout

Preserve the ten primary navigation links and use the canonical hash for supplemental destinations. Direct section hashes must resolve even from a different page. Keep heading hierarchy, accessible names, visible focus and usable keyboard operation; do not rely only on color or moving artwork. Check light/dark, desktop/mobile and reduced-motion behavior. Section/footer links must lead to real destinations, and external resources can be unavailable independently of this site. Page-specific styling and original artwork remain owned by the implementation, not this guide.

## Acceptance and maintenance

Verify chart labels, units, period and scope, responsive charts and source links; reconcile with public snapshot status. Run the repository [all-page acceptance](../../../profile-system/validation/checks/verify_all_pages.mjs) and [route audit](../../../profile-system/validation/checks/verify_website_routes.mjs) against a built candidate. Record exact revision and outcomes; no new browser execution is claimed by this document. Update the route catalog, search and sitemap together if a route or anchor changes. See [website handbook](../README.md).
