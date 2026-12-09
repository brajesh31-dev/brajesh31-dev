# Page 11 — About Me

## Route and implementation

- Canonical destination: [About Me](https://brajesh31-dev.github.io/brajesh31-dev/#about)
- Component: [ElectricAbout.tsx](../../../world/src/ElectricAbout.tsx).
- Route/section contract: [navigation.ts](../../../world/src/navigation.ts); number in [sitemap.ts](../../../world/site-information/sitemap.ts).
- React hash view within shared App and SiteHeader; not a separate HTML document.

## Purpose and scope

Biography, focus, mindset, education and professional presence. Keep personal claims consistent with documented records. This guide describes the website representation, not proof of live operation.

## Page structure

| Anchor | Section |
| --- | --- |
| [ab-top](https://brajesh31-dev.github.io/brajesh31-dev/#ab-top) | About Me introduction |
| [ab-story](https://brajesh31-dev.github.io/brajesh31-dev/#ab-story) | Personal biography |
| [ab-focus](https://brajesh31-dev.github.io/brajesh31-dev/#ab-focus) | Professional focus |
| [ab-mindset](https://brajesh31-dev.github.io/brajesh31-dev/#ab-mindset) | Engineering mindset |
| [ab-education](https://brajesh31-dev.github.io/brajesh31-dev/#ab-education) | Education and learning |
| [ab-beliefs](https://brajesh31-dev.github.io/brajesh31-dev/#ab-beliefs) | Engineering philosophy |
| [ab-journey](https://brajesh31-dev.github.io/brajesh31-dev/#ab-journey) | Beyond the biography |
| [ab-presence](https://brajesh31-dev.github.io/brajesh31-dev/#ab-presence) | Digital presence |
| [ab-next](https://brajesh31-dev.github.io/brajesh31-dev/#ab-next) | Explore my work |
| [ab-connect](https://brajesh31-dev.github.io/brajesh31-dev/#ab-connect) | Personal collaboration |

## Implementation dependencies and interactions

Observed local component imports: `../../profile-system/config/integrations/wakatime.json`, `./navigation`, `./electric.css`, `./electric-about.css`. Direct style dependencies are the CSS entries in this inventory; global styles are supplied through App. Observed React useState bindings: `staticSrc`, `failed`, `selected`, `portraitFailed`. These identify local state, not an exhaustive handler inventory. Preserve the current data interfaces and do not invent missing data when updating graphics.

## Navigation, accessibility and responsive layout

Keep the ten primary navigation links consistent, use section hashes for contextual destinations, and preserve existing footer links. Test direct entry from another view, keyboard focus, labeled controls, heading hierarchy, light/dark, desktop/mobile, reduced motion and horizontal overflow. External resource availability must be checked independently. The component and its dependencies remain canonical for design and data.

## Acceptance and maintenance

Check principle deep links, portrait and links, typography and biography flow on mobile. Use [all-page acceptance](../../../profile-system/validation/checks/verify_all_pages.mjs) and [route audit](../../../profile-system/validation/checks/verify_website_routes.mjs) against a built candidate. Record revision and outcomes, not merely screenshots. This document does not claim a fresh test pass. Keep navigation, search and sitemap synchronized when changing routes. See [website handbook](../README.md).
