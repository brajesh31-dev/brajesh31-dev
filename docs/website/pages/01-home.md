# Page 01 — Homepage

## Route and implementation

- Canonical destination: [Homepage](https://brajesh31-dev.github.io/brajesh31-dev/#home)
- Component: [ElectricHome.tsx](../../../world/src/ElectricHome.tsx).
- Route/section contract: [navigation.ts](../../../world/src/navigation.ts); page number in [sitemap.ts](../../../world/site-information/sitemap.ts).
- Runtime: React hash view within the shared App and SiteHeader, not a separate HTML document.

## Purpose and scope

Personal portrait and entry gateway; preserve original portrait, social destinations, generated profile visuals and links into the universe. This guide documents the website representation, not a claim about the live operation of external systems.

## Page structure

| Anchor | Section |
| --- | --- |
| [e-home](https://brajesh31-dev.github.io/brajesh31-dev/#e-home) | Home |
| [e-social](https://brajesh31-dev.github.io/brajesh31-dev/#e-social) | Social presence |
| [e-impact](https://brajesh31-dev.github.io/brajesh31-dev/#e-impact) | Engineering impact |
| [e-about](https://brajesh31-dev.github.io/brajesh31-dev/#e-about) | About me |
| [e-engineering](https://brajesh31-dev.github.io/brajesh31-dev/#e-engineering) | Engineering in practice |
| [e-projects](https://brajesh31-dev.github.io/brajesh31-dev/#e-projects) | Flagship projects |
| [e-open-source](https://brajesh31-dev.github.io/brajesh31-dev/#e-open-source) | Open-source ecosystem |
| [e-universe](https://brajesh31-dev.github.io/brajesh31-dev/#e-universe) | My project universe |
| [e-skills](https://brajesh31-dev.github.io/brajesh31-dev/#e-skills) | Technical expertise |
| [e-research](https://brajesh31-dev.github.io/brajesh31-dev/#e-research) | AI research and systems observatory |
| [e-publications](https://brajesh31-dev.github.io/brajesh31-dev/#e-publications) | Research publication library |
| [e-intelligence](https://brajesh31-dev.github.io/brajesh31-dev/#e-intelligence) | Developer intelligence |
| [e-contributions](https://brajesh31-dev.github.io/brajesh31-dev/#e-contributions) | Contribution universe |
| [e-achievements](https://brajesh31-dev.github.io/brajesh31-dev/#e-achievements) | Achievement museum |
| [e-hackathons](https://brajesh31-dev.github.io/brajesh31-dev/#e-hackathons) | Hackathon hall of fame |
| [e-odyssey](https://brajesh31-dev.github.io/brajesh31-dev/#e-odyssey) | Developer odyssey |
| [e-world](https://brajesh31-dev.github.io/brajesh31-dev/#e-world) | My developer world |
| [e-playground](https://brajesh31-dev.github.io/brajesh31-dev/#e-playground) | BrajeshOS and playground |
| [e-journal](https://brajesh31-dev.github.io/brajesh31-dev/#e-journal) | Engineering journal |
| [e-now](https://brajesh31-dev.github.io/brajesh31-dev/#e-now) | Currently exploring |
| [e-lounge](https://brajesh31-dev.github.io/brajesh31-dev/#e-lounge) | Developer lounge |
| [e-gateway](https://brajesh31-dev.github.io/brajesh31-dev/#e-gateway) | Visitor gateway |
| [e-connect](https://brajesh31-dev.github.io/brajesh31-dev/#e-connect) | Engineering together |

## Implementation dependencies and interactions

Observed local imports in the component: `../../profile-system/config/integrations/wakatime.json`, `./contact-data`, `./knowledge-data`, `./lounge-data`, `./data`, `../../profile-system/data/analytics/status/header-snapshot.json`, `./electric.css`, `./navigation`. Styles imported directly: `electric.css`. Shared navigation and global styles apply through App. Observed React useState bindings: `failed`, `active`, `input`, `output`, `localPaused`, `localAppearance`, `progress`, `portraitError`, `copied`, `note`. These identify local interactive state; they are not an exhaustive event-handler inventory.

## Navigation, accessibility and responsive layout

Preserve the ten primary navigation links and use the canonical hash for supplemental destinations. Direct section hashes must resolve even from a different page. Keep heading hierarchy, accessible names, visible focus and usable keyboard operation; do not rely only on color or moving artwork. Check light/dark, desktop/mobile and reduced-motion behavior. Section/footer links must lead to real destinations, and external resources can be unavailable independently of this site. Page-specific styling and original artwork remain owned by the implementation, not this guide.

## Acceptance and maintenance

Verify all homepage sections and nine social destinations, theme/motion toggles and section navigation; compare portrait and asset paths. Run the repository [all-page acceptance](../../../profile-system/validation/checks/verify_all_pages.mjs) and [route audit](../../../profile-system/validation/checks/verify_website_routes.mjs) against a built candidate. Record exact revision and outcomes; no new browser execution is claimed by this document. Update the route catalog, search and sitemap together if a route or anchor changes. See [website handbook](../README.md).
