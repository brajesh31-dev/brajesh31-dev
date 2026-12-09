# Page 06 — BrajeshOS Control Center

## Route and implementation

- Canonical destination: [BrajeshOS Control Center](https://brajesh31-dev.github.io/brajesh31-dev/#control)
- Component: [ElectricControl.tsx](../../../world/src/ElectricControl.tsx).
- Route/section contract: [navigation.ts](../../../world/src/navigation.ts); page number in [sitemap.ts](../../../world/site-information/sitemap.ts).
- Runtime: React hash view within the shared App and SiteHeader, not a separate HTML document.

## Purpose and scope

Browser workspace and simulated terminal, command reference and file system; not a real shell or OS. This guide documents the website representation, not a claim about the live operation of external systems.

## Page structure

| Anchor | Section |
| --- | --- |
| [bos-top](https://brajesh31-dev.github.io/brajesh31-dev/#bos-top) | BrajeshOS overview |
| [bos-workspace](https://brajesh31-dev.github.io/brajesh31-dev/#bos-workspace) | Developer terminal and workspace |
| [bos-architecture](https://brajesh31-dev.github.io/brajesh31-dev/#bos-architecture) | Engineering command center |
| [bos-public](https://brajesh31-dev.github.io/brajesh31-dev/#bos-public) | Public engineering signals |
| [bos-commands](https://brajesh31-dev.github.io/brajesh31-dev/#bos-commands) | Command reference |
| [bos-files](https://brajesh31-dev.github.io/brajesh31-dev/#bos-files) | Engineering file system |
| [bos-system](https://brajesh31-dev.github.io/brajesh31-dev/#bos-system) | System information |
| [bos-play](https://brajesh31-dev.github.io/brajesh31-dev/#bos-play) | Developer playground |
| [bos-nextpage](https://brajesh31-dev.github.io/brajesh31-dev/#bos-nextpage) | Workspace applications |

## Implementation dependencies and interactions

Observed local imports in the component: `./data`, `./navigation`, `./electric.css`, `./electric-control.css`. Styles imported directly: `electric.css`, `electric-control.css`. Shared navigation and global styles apply through App. Observed React useState bindings: `failed`, `app`, `folder`, `galleryIndex`, `input`, `history`, `cursor`, `draft`, `entries`, `welcome`, `data`, `error`. These identify local interactive state; they are not an exhaustive event-handler inventory.

## Navigation, accessibility and responsive layout

Preserve the ten primary navigation links and use the canonical hash for supplemental destinations. Direct section hashes must resolve even from a different page. Keep heading hierarchy, accessible names, visible focus and usable keyboard operation; do not rely only on color or moving artwork. Check light/dark, desktop/mobile and reduced-motion behavior. Section/footer links must lead to real destinations, and external resources can be unavailable independently of this site. Page-specific styling and original artwork remain owned by the implementation, not this guide.

## Acceptance and maintenance

Test supported and invalid commands, command reference and navigation; ensure no arbitrary command execution or secret exposure. Run the repository [all-page acceptance](../../../profile-system/validation/checks/verify_all_pages.mjs) and [route audit](../../../profile-system/validation/checks/verify_website_routes.mjs) against a built candidate. Record exact revision and outcomes; no new browser execution is claimed by this document. Update the route catalog, search and sitemap together if a route or anchor changes. See [website handbook](../README.md).
