# Page 04 — Flagship Projects

## Route and implementation

- Canonical destination: [Flagship Projects](https://brajesh31-dev.github.io/brajesh31-dev/#projects)
- Component: [ElectricProjects.tsx](../../../world/src/ElectricProjects.tsx).
- Route/section contract: [navigation.ts](../../../world/src/navigation.ts); page number in [sitemap.ts](../../../world/site-information/sitemap.ts).
- Runtime: React hash view within the shared App and SiteHeader, not a separate HTML document.

## Purpose and scope

Project exhibition and directory, with architecture spotlight; use the curated project catalog rather than claiming ownership for all showcased work. This guide documents the website representation, not a claim about the live operation of external systems.

## Page structure

| Anchor | Section |
| --- | --- |
| [ep-top](https://brajesh31-dev.github.io/brajesh31-dev/#ep-top) | Project exhibition |
| [ep-catalog](https://brajesh31-dev.github.io/brajesh31-dev/#ep-catalog) | Project catalog |
| [ep-spotlight](https://brajesh31-dev.github.io/brajesh31-dev/#ep-spotlight) | Architecture spotlight |
| [ep-directory](https://brajesh31-dev.github.io/brajesh31-dev/#ep-directory) | Project directory |
| [ep-open-source](https://brajesh31-dev.github.io/brajesh31-dev/#ep-open-source) | Open-source engineering |
| [ep-next](https://brajesh31-dev.github.io/brajesh31-dev/#ep-next) | Continue exploring projects |

## Implementation dependencies and interactions

Observed local imports in the component: `./data`, `./navigation`, `./electric.css`, `./electric-projects.css`. Styles imported directly: `electric.css`, `electric-projects.css`. Shared navigation and global styles apply through App. Observed React useState bindings: `failed`, `featured`, `filter`, `query`, `mode`, `layout`, `selected`, `caseMode`. These identify local interactive state; they are not an exhaustive event-handler inventory.

## Navigation, accessibility and responsive layout

Preserve the ten primary navigation links and use the canonical hash for supplemental destinations. Direct section hashes must resolve even from a different page. Keep heading hierarchy, accessible names, visible focus and usable keyboard operation; do not rely only on color or moving artwork. Check light/dark, desktop/mobile and reduced-motion behavior. Section/footer links must lead to real destinations, and external resources can be unavailable independently of this site. Page-specific styling and original artwork remain owned by the implementation, not this guide.

## Acceptance and maintenance

Verify filters/search, empty state, project case study destinations and external project links. Run the repository [all-page acceptance](../../../profile-system/validation/checks/verify_all_pages.mjs) and [route audit](../../../profile-system/validation/checks/verify_website_routes.mjs) against a built candidate. Record exact revision and outcomes; no new browser execution is claimed by this document. Update the route catalog, search and sitemap together if a route or anchor changes. See [website handbook](../README.md).
