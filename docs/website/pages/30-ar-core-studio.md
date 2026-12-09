# Page 30 — AR Core Studio

## Canonical route and implementation

- [Open case study](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/ar-core-studio/)
- [Case study source](../../../world/project-case-studies/ar-core-studio.ts); rendered by [flagship-pages.ts](../../../world/flagship-pages.ts).
- [Public project catalog](../../../profile-system/data/public/flagship-projects.json), sorted by order; numbering from [sitemap.ts](../../../world/site-information/sitemap.ts).
- Shared [case CSS](../../../world/project-case-studies/electric-case.css) and [case controls](../../../world/project-case-studies/electric-case.js). Additional [page stylesheet](../../../world/project-case-studies/ar-core.css) and [page controls](../../../world/project-case-studies/ar-core.js).
- Build-time static HTML at flagship-projects/ar-core-studio/index.html, not a standalone deployment of the featured application.

## Project scope and evidence

**Category:** Augmented Reality. Built a browser-based AR viewer and admin portal for grouping Snap lenses and serving shareable AR experiences.

**Documented contribution:** Brajesh Kumar built the browser-based AR viewer and administration portal.

**Catalog technologies:** React, TypeScript, Snap Camera Kit, PHP, MySQL, Push2Web. These are featured project technologies, not dependencies required by the static website. Keep original project descriptions and contribution boundaries in the catalog; do not invent benchmark results, live deployments, ownership or availability.

## Section directory

| Anchor | Section |
| --- | --- |
| [ar-overview](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/ar-core-studio/#ar-overview) | Engineering overview |
| [ar-lab](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/ar-core-studio/#ar-lab) | AR viewer laboratory |
| [ar-admin](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/ar-core-studio/#ar-admin) | Lens group administration |
| [ar-flow](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/ar-core-studio/#ar-flow) | Capture and chunked upload |
| [ar-architecture](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/ar-core-studio/#ar-architecture) | System architecture |
| [ar-gallery](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/ar-core-studio/#ar-gallery) | Original artwork |
| [ar-stack](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/ar-core-studio/#ar-stack) | Technology inventory |
| [ar-evidence](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/ar-core-studio/#ar-evidence) | Project evidence |
| [ar-neighbors](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/ar-core-studio/#ar-neighbors) | Project navigation |

## Interaction and design contract

Literal markup IDs observed in source (not exhaustive): `ar-grid`, `ar-glow`, `ar-top`, `ar-camera`, `ar-overlay`, `ar-camera-state`, `ar-mode`, `ar-capture`, `ar-flip`, `ar-lens-title`, `ar-lens-desc`, `ar-capture-status`, `ar-group-name`, `ar-group-count`, `ar-admin-rows`, `ar-admin-status`, `case-flow-title`, `case-flow-description`, `ar-chunks`, `ar-upload`, `ar-reset`, `ar-upload-status`, `case-node-title`, `case-node-description`, `case-art`, `case-art-status`, `case-original`. Imported source references: `../../profile-system/data/public/flagship-projects.json`. The shared static header supplies primary navigation, search, theme and motion controls; case content includes navigation and footer destinations. Keep project-specific controls local, use visible focus and accessible labels, preserve original artwork and source links, and test narrow layouts. Static demonstrations are explanatory; they must not be represented as a live backend.

## Verification and maintenance

Dedicated regression: camera toggle aria-pressed, capture status simulated, upload Simulation complete. No real camera or file upload should be assumed. Check every registered anchor, images and asset response, direct URL load and navigation back to projects. Use [all-page acceptance](../../../profile-system/validation/checks/verify_all_pages.mjs) and [route audit](../../../profile-system/validation/checks/verify_website_routes.mjs). Record actual revision and results; no new browser test was run while authoring this guide. If catalog order or IDs change, update the route contract, sitemap, search and cross-links together. See [website handbook](../README.md).
