# Page 12 — Engineering in Practice

## Route and implementation

- Canonical destination: [Engineering in Practice](https://brajesh31-dev.github.io/brajesh31-dev/#engineering-practice)
- Component: [ElectricEngineering.tsx](../../../world/src/ElectricEngineering.tsx).
- Route/section contract: [navigation.ts](../../../world/src/navigation.ts); number in [sitemap.ts](../../../world/site-information/sitemap.ts).
- React hash view within shared App and SiteHeader; not a separate HTML document.

## Purpose and scope

Design, delivery, security, innovation and decision-making studio with public evidence and documentation. This guide describes the website representation, not proof of live operation.

## Page structure

| Anchor | Section |
| --- | --- |
| [epr-top](https://brajesh31-dev.github.io/brajesh31-dev/#epr-top) | Engineering Studio entrance |
| [epr-design](https://brajesh31-dev.github.io/brajesh31-dev/#epr-design) | How I Design |
| [epr-delivery](https://brajesh31-dev.github.io/brajesh31-dev/#epr-delivery) | How I Ship |
| [epr-security](https://brajesh31-dev.github.io/brajesh31-dev/#epr-security) | How I Secure |
| [epr-innovation](https://brajesh31-dev.github.io/brajesh31-dev/#epr-innovation) | How I Innovate |
| [epr-decisions](https://brajesh31-dev.github.io/brajesh31-dev/#epr-decisions) | How I Make Decisions |
| [epr-evidence](https://brajesh31-dev.github.io/brajesh31-dev/#epr-evidence) | Public engineering evidence |
| [epr-documentation](https://brajesh31-dev.github.io/brajesh31-dev/#epr-documentation) | Engineering documentation |
| [epr-projects](https://brajesh31-dev.github.io/brajesh31-dev/#epr-projects) | Applied engineering |
| [epr-next](https://brajesh31-dev.github.io/brajesh31-dev/#epr-next) | Continue exploring engineering |

## Implementation dependencies and interactions

Observed local component imports: `./navigation`, `./engineering-data`, `./electric.css`, `./electric-engineering.css`. Direct style dependencies are the CSS entries in this inventory; global styles are supplied through App. Observed React useState bindings: `failed`, `discipline`, `filter`. These identify local state, not an exhaustive handler inventory. Preserve the current data interfaces and do not invent missing data when updating graphics.

## Navigation, accessibility and responsive layout

Keep the ten primary navigation links consistent, use section hashes for contextual destinations, and preserve existing footer links. Test direct entry from another view, keyboard focus, labeled controls, heading hierarchy, light/dark, desktop/mobile, reduced motion and horizontal overflow. External resource availability must be checked independently. The component and its dependencies remain canonical for design and data.

## Acceptance and maintenance

Check evidence destinations and actual project links; distinguish evidence from illustrative engineering diagrams. Use [all-page acceptance](../../../profile-system/validation/checks/verify_all_pages.mjs) and [route audit](../../../profile-system/validation/checks/verify_website_routes.mjs) against a built candidate. Record revision and outcomes, not merely screenshots. This document does not claim a fresh test pass. Keep navigation, search and sitemap synchronized when changing routes. See [website handbook](../README.md).
