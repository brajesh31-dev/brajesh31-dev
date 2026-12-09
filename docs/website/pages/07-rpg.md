# Page 07 — Developer RPG Zone

## Route and implementation

- Canonical destination: [Developer RPG Zone](https://brajesh31-dev.github.io/brajesh31-dev/#rpg)
- Component: [ElectricRpg.tsx](../../../world/src/ElectricRpg.tsx).
- Route/section contract: [navigation.ts](../../../world/src/navigation.ts); page number in [sitemap.ts](../../../world/site-information/sitemap.ts).
- Runtime: React hash view within the shared App and SiteHeader, not a separate HTML document.

## Purpose and scope

Skill tree, inventory, quests and achievement exhibits; gamification is illustrative rather than independently measured ability. This guide documents the website representation, not a claim about the live operation of external systems.

## Page structure

| Anchor | Section |
| --- | --- |
| [rg-top](https://brajesh31-dev.github.io/brajesh31-dev/#rg-top) | RPG character workshop |
| [rg-skills](https://brajesh31-dev.github.io/brajesh31-dev/#rg-skills) | Engineering skill tree |
| [rg-inventory](https://brajesh31-dev.github.io/brajesh31-dev/#rg-inventory) | Equipped inventory |
| [rg-quests](https://brajesh31-dev.github.io/brajesh31-dev/#rg-quests) | Engineering quest board |
| [rg-artwork](https://brajesh31-dev.github.io/brajesh31-dev/#rg-artwork) | Original RPG workshop |
| [rg-achievements](https://brajesh31-dev.github.io/brajesh31-dev/#rg-achievements) | Achievement collection |
| [rg-arcade](https://brajesh31-dev.github.io/brajesh31-dev/#rg-arcade) | Developer arcade |
| [rg-sanctuary](https://brajesh31-dev.github.io/brajesh31-dev/#rg-sanctuary) | Developer sanctuary |
| [rg-next](https://brajesh31-dev.github.io/brajesh31-dev/#rg-next) | Next RPG destinations |

## Implementation dependencies and interactions

Observed local imports in the component: `./data`, `./navigation`, `./electric.css`, `./electric-rpg.css`. Styles imported directly: `electric.css`, `electric-rpg.css`. Shared navigation and global styles apply through App. Observed React useState bindings: `failed`, `domain`, `item`, `filter`. These identify local interactive state; they are not an exhaustive event-handler inventory.

## Navigation, accessibility and responsive layout

Preserve the ten primary navigation links and use the canonical hash for supplemental destinations. Direct section hashes must resolve even from a different page. Keep heading hierarchy, accessible names, visible focus and usable keyboard operation; do not rely only on color or moving artwork. Check light/dark, desktop/mobile and reduced-motion behavior. Section/footer links must lead to real destinations, and external resources can be unavailable independently of this site. Page-specific styling and original artwork remain owned by the implementation, not this guide.

## Acceptance and maintenance

Verify skill/quest controls and exhibit navigation; check keyboard operability and reduced motion. Run the repository [all-page acceptance](../../../profile-system/validation/checks/verify_all_pages.mjs) and [route audit](../../../profile-system/validation/checks/verify_website_routes.mjs) against a built candidate. Record exact revision and outcomes; no new browser execution is claimed by this document. Update the route catalog, search and sitemap together if a route or anchor changes. See [website handbook](../README.md).
