# Page 16 — AI Research Observatory

## Route and implementation

- Canonical destination: [AI Research Observatory](https://brajesh31-dev.github.io/brajesh31-dev/#research-observatory)
- Component: [ElectricResearch.tsx](../../../world/src/ElectricResearch.tsx).
- Route/section contract: [navigation.ts](../../../world/src/navigation.ts); number in [sitemap.ts](../../../world/site-information/sitemap.ts).
- React hash view within shared App and SiteHeader; not a separate HTML document.

## Purpose and scope

Architecture observatory, module and model specifications, methods and proposed research directions. This guide describes the website representation, not proof of live operation.

## Page structure

| Anchor | Section |
| --- | --- |
| [ar-top](https://brajesh31-dev.github.io/brajesh31-dev/#ar-top) | Intelligence Laboratory |
| [ar-architectures](https://brajesh31-dev.github.io/brajesh31-dev/#ar-architectures) | Architecture observatory |
| [ar-modules](https://brajesh31-dev.github.io/brajesh31-dev/#ar-modules) | Research module directory |
| [ar-specifications](https://brajesh31-dev.github.io/brajesh31-dev/#ar-specifications) | Model specification laboratory |
| [ar-methods](https://brajesh31-dev.github.io/brajesh31-dev/#ar-methods) | Research methods |
| [ar-frontier](https://brajesh31-dev.github.io/brajesh31-dev/#ar-frontier) | Research frontier |
| [ar-projects](https://brajesh31-dev.github.io/brajesh31-dev/#ar-projects) | Applied AI engineering |
| [ar-sources](https://brajesh31-dev.github.io/brajesh31-dev/#ar-sources) | Research transparency |
| [ar-next](https://brajesh31-dev.github.io/brajesh31-dev/#ar-next) | Connected knowledge |

## Implementation dependencies and interactions

Observed local component imports: `./navigation`, `./knowledge-data`, `./electric.css`, `./electric-research.css`. Direct style dependencies are the CSS entries in this inventory; global styles are supplied through App. Observed React useState bindings: `failed`, `domain`. These identify local state, not an exhaustive handler inventory. Preserve the current data interfaces and do not invent missing data when updating graphics.

## Navigation, accessibility and responsive layout

Keep the ten primary navigation links consistent, use section hashes for contextual destinations, and preserve existing footer links. Test direct entry from another view, keyboard focus, labeled controls, heading hierarchy, light/dark, desktop/mobile, reduced motion and horizontal overflow. External resource availability must be checked independently. The component and its dependencies remain canonical for design and data.

## Acceptance and maintenance

Test research module selection and anchors, source references and clarity of proposed vs demonstrated work. Use [all-page acceptance](../../../profile-system/validation/checks/verify_all_pages.mjs) and [route audit](../../../profile-system/validation/checks/verify_website_routes.mjs) against a built candidate. Record revision and outcomes, not merely screenshots. This document does not claim a fresh test pass. Keep navigation, search and sitemap synchronized when changing routes. See [website handbook](../README.md).
