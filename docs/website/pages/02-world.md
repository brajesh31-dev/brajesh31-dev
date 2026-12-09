# Page 02 — Developer World

## Route and implementation

- Canonical destination: [Developer World](https://brajesh31-dev.github.io/brajesh31-dev/#world)
- Component: [ElectricWorld.tsx](../../../world/src/ElectricWorld.tsx).
- Route/section contract: [navigation.ts](../../../world/src/navigation.ts); page number in [sitemap.ts](../../../world/site-information/sitemap.ts).
- Runtime: React hash view within the shared App and SiteHeader, not a separate HTML document.

## Purpose and scope

Connected districts, Earth/orbit imagery and transit routes; conceptual exploration rather than a physical map. This guide documents the website representation, not a claim about the live operation of external systems.

## Page structure

| Anchor | Section |
| --- | --- |
| [ew-top](https://brajesh31-dev.github.io/brajesh31-dev/#ew-top) | World explorer |
| [ew-districts](https://brajesh31-dev.github.io/brajesh31-dev/#ew-districts) | World directory |
| [ew-architecture](https://brajesh31-dev.github.io/brajesh31-dev/#ew-architecture) | Earth and orbit |
| [ew-transit](https://brajesh31-dev.github.io/brajesh31-dev/#ew-transit) | World connection |
| [ew-next](https://brajesh31-dev.github.io/brajesh31-dev/#ew-next) | Continue exploring |

## Implementation dependencies and interactions

Observed local imports in the component: `./data`, `../../assets/developer-world/metropolis.svg?url`, `../../assets/developer-world/space-station.svg?url`, `../../assets/developer-world/world-connection.svg?url`, `../../assets/developer-world/metropolis.svg?raw`, `../../assets/developer-world/space-station.svg?raw`, `../../assets/developer-world/world-connection.svg?raw`, `./electric.css`, `./electric-world.css`, `./navigation`. Styles imported directly: `electric.css`, `electric-world.css`. Shared navigation and global styles apply through App. Observed React useState bindings: `scene`, `selected`, `localPaused`, `progress`, `query`. These identify local interactive state; they are not an exhaustive event-handler inventory.

## Navigation, accessibility and responsive layout

Preserve the ten primary navigation links and use the canonical hash for supplemental destinations. Direct section hashes must resolve even from a different page. Keep heading hierarchy, accessible names, visible focus and usable keyboard operation; do not rely only on color or moving artwork. Check light/dark, desktop/mobile and reduced-motion behavior. Section/footer links must lead to real destinations, and external resources can be unavailable independently of this site. Page-specific styling and original artwork remain owned by the implementation, not this guide.

## Acceptance and maintenance

Verify district navigation and world connections reach the intended routes; check motion pause and labels. Run the repository [all-page acceptance](../../../profile-system/validation/checks/verify_all_pages.mjs) and [route audit](../../../profile-system/validation/checks/verify_website_routes.mjs) against a built candidate. Record exact revision and outcomes; no new browser execution is claimed by this document. Update the route catalog, search and sitemap together if a route or anchor changes. See [website handbook](../README.md).
