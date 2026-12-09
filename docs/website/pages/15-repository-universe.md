# Page 15 — Repository Universe

## Route and implementation

- Canonical destination: [Repository Universe](https://brajesh31-dev.github.io/brajesh31-dev/#repository-universe)
- Component: [ElectricRepositoryUniverse.tsx](../../../world/src/ElectricRepositoryUniverse.tsx).
- Route/section contract: [navigation.ts](../../../world/src/navigation.ts); number in [sitemap.ts](../../../world/site-information/sitemap.ts).
- React hash view within shared App and SiteHeader; not a separate HTML document.

## Purpose and scope

Galaxy, solar system, mixtape, constellation, launch, metro and map scene navigation with repository inventory. This guide describes the website representation, not proof of live operation.

## Page structure

| Anchor | Section |
| --- | --- |
| [ru-top](https://brajesh31-dev.github.io/brajesh31-dev/#ru-top) | Repository cosmos |
| [ru-observatory](https://brajesh31-dev.github.io/brajesh31-dev/#ru-observatory) | Repository observatory |
| [ru-directory](https://brajesh31-dev.github.io/brajesh31-dev/#ru-directory) | Universe navigation |
| [ru-languages](https://brajesh31-dev.github.io/brajesh31-dev/#ru-languages) | Language solar system |
| [ru-launch](https://brajesh31-dev.github.io/brajesh31-dev/#ru-launch) | Project launch sequence |
| [ru-mixtape](https://brajesh31-dev.github.io/brajesh31-dev/#ru-mixtape) | Developer mixtape |
| [ru-connections](https://brajesh31-dev.github.io/brajesh31-dev/#ru-connections) | Connected repositories |
| [ru-inventory](https://brajesh31-dev.github.io/brajesh31-dev/#ru-inventory) | Repository directory |
| [ru-data](https://brajesh31-dev.github.io/brajesh31-dev/#ru-data) | Universe data and transparency |
| [ru-next](https://brajesh31-dev.github.io/brajesh31-dev/#ru-next) | Continue exploring repository universe |

## Implementation dependencies and interactions

Observed local component imports: `./navigation`, `./repository-universe-data`, `./electric.css`, `./electric-repository.css`. Direct style dependencies are the CSS entries in this inventory; global styles are supplied through App. Observed React useState bindings: `failed`, `scene`. These identify local state, not an exhaustive handler inventory. Preserve the current data interfaces and do not invent missing data when updating graphics.

## Navigation, accessibility and responsive layout

Keep the ten primary navigation links consistent, use section hashes for contextual destinations, and preserve existing footer links. Test direct entry from another view, keyboard focus, labeled controls, heading hierarchy, light/dark, desktop/mobile, reduced motion and horizontal overflow. External resource availability must be checked independently. The component and its dependencies remain canonical for design and data.

## Acceptance and maintenance

Check scene selectors and direct scene/repository anchors, theme asset variants, source timestamps and motion pause. Use [all-page acceptance](../../../profile-system/validation/checks/verify_all_pages.mjs) and [route audit](../../../profile-system/validation/checks/verify_website_routes.mjs) against a built candidate. Record revision and outcomes, not merely screenshots. This document does not claim a fresh test pass. Keep navigation, search and sitemap synchronized when changing routes. See [website handbook](../README.md).
