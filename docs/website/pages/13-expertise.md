# Page 13 — Technical Expertise

## Route and implementation

- Canonical destination: [Technical Expertise](https://brajesh31-dev.github.io/brajesh31-dev/#expertise)
- Component: [ElectricExpertise.tsx](../../../world/src/ElectricExpertise.tsx).
- Route/section contract: [navigation.ts](../../../world/src/navigation.ts); number in [sitemap.ts](../../../world/site-information/sitemap.ts).
- React hash view within shared App and SiteHeader; not a separate HTML document.

## Purpose and scope

Technology atlas, catalog, evidence and connected stack; technology inventory is not a certification of skill. This guide describes the website representation, not proof of live operation.

## Page structure

| Anchor | Section |
| --- | --- |
| [te-top](https://brajesh31-dev.github.io/brajesh31-dev/#te-top) | Technology atlas |
| [te-catalog](https://brajesh31-dev.github.io/brajesh31-dev/#te-catalog) | Technology exhibition |
| [te-evidence](https://brajesh31-dev.github.io/brajesh31-dev/#te-evidence) | Technology in practice |
| [te-stack](https://brajesh31-dev.github.io/brajesh31-dev/#te-stack) | Connected engineering stack |
| [te-atlas](https://brajesh31-dev.github.io/brajesh31-dev/#te-atlas) | AI Atlas |
| [te-directory](https://brajesh31-dev.github.io/brajesh31-dev/#te-directory) | Technology domain index |
| [te-transparency](https://brajesh31-dev.github.io/brajesh31-dev/#te-transparency) | Technology transparency |
| [te-next](https://brajesh31-dev.github.io/brajesh31-dev/#te-next) | Continue exploring expertise |

## Implementation dependencies and interactions

Observed local component imports: `./data`, `./navigation`, `./technical-expertise.json`, `./electric.css`, `./electric-expertise.css`. Direct style dependencies are the CSS entries in this inventory; global styles are supplied through App. Observed React useState bindings: `failed`, `failed`, `domain`, `project`, `selected`, `badgeFailed`. These identify local state, not an exhaustive handler inventory. Preserve the current data interfaces and do not invent missing data when updating graphics.

## Navigation, accessibility and responsive layout

Keep the ten primary navigation links consistent, use section hashes for contextual destinations, and preserve existing footer links. Test direct entry from another view, keyboard focus, labeled controls, heading hierarchy, light/dark, desktop/mobile, reduced motion and horizontal overflow. External resource availability must be checked independently. The component and its dependencies remain canonical for design and data.

## Acceptance and maintenance

Test technology/domain filters and deep links, search empty state, AI Atlas link and keyboard use. Use [all-page acceptance](../../../profile-system/validation/checks/verify_all_pages.mjs) and [route audit](../../../profile-system/validation/checks/verify_website_routes.mjs) against a built candidate. Record revision and outcomes, not merely screenshots. This document does not claim a fresh test pass. Keep navigation, search and sitemap synchronized when changing routes. See [website handbook](../README.md).
