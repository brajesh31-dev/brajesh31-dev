# Page 29 — BharatXR Ambassador Portal

## Canonical route and implementation

- [Open case study](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/bharatxr-ambassador-portal/)
- [Case study source](../../../world/project-case-studies/bharatxr-ambassador-portal.ts); rendered by [flagship-pages.ts](../../../world/flagship-pages.ts).
- [Public project catalog](../../../profile-system/data/public/flagship-projects.json), sorted by order; numbering from [sitemap.ts](../../../world/site-information/sitemap.ts).
- Shared [case CSS](../../../world/project-case-studies/electric-case.css) and [case controls](../../../world/project-case-studies/electric-case.js). Additional [page stylesheet](../../../world/project-case-studies/ambassador.css) and [page controls](../../../world/project-case-studies/ambassador.js).
- Build-time static HTML at flagship-projects/bharatxr-ambassador-portal/index.html, not a standalone deployment of the featured application.

## Project scope and evidence

**Category:** Full-Stack / Community Platform. Built a full-stack ambassador platform with student and admin dashboards for onboarding, tasks, chapters, events, and community operations.

**Documented contribution:** Brajesh Kumar built the student and administrator ambassador platform.

**Catalog technologies:** React, TypeScript, PHP, MySQL, PDO, REST APIs. These are featured project technologies, not dependencies required by the static website. Keep original project descriptions and contribution boundaries in the catalog; do not invent benchmark results, live deployments, ownership or availability.

## Section directory

| Anchor | Section |
| --- | --- |
| [amb-overview](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/bharatxr-ambassador-portal/#amb-overview) | Project overview |
| [amb-workspace](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/bharatxr-ambassador-portal/#amb-workspace) | Ambassador studio |
| [amb-lifecycle](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/bharatxr-ambassador-portal/#amb-lifecycle) | Task and proof lifecycle |
| [amb-architecture](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/bharatxr-ambassador-portal/#amb-architecture) | Full-stack architecture |
| [amb-modules](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/bharatxr-ambassador-portal/#amb-modules) | Community modules |
| [amb-auth](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/bharatxr-ambassador-portal/#amb-auth) | Authentication and access |
| [amb-stack](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/bharatxr-ambassador-portal/#amb-stack) | Technology inventory |
| [amb-live](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/bharatxr-ambassador-portal/#amb-live) | Official portal |
| [amb-gallery](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/bharatxr-ambassador-portal/#amb-gallery) | Original exhibition |
| [amb-evidence](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/bharatxr-ambassador-portal/#amb-evidence) | Project evidence |
| [amb-directory](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/bharatxr-ambassador-portal/#amb-directory) | Project directory |

## Interaction and design contract

Literal markup IDs observed in source (not exhaustive): `amb-grid`, `amb-top`, `amb-side`, `amb-role`, `amb-dash-title`, `amb-stats`, `amb-content`, `amb-reset`, `amb-status`, `case-node-title`, `case-node-description`, `amb-live`, `amb-copy`, `amb-copy-status`, `case-art`, `case-art-status`, `case-original`. Imported source references: `../../profile-system/data/public/flagship-projects.json`. The shared static header supplies primary navigation, search, theme and motion controls; case content includes navigation and footer destinations. Keep project-specific controls local, use visible focus and accessible labels, preserve original artwork and source links, and test narrow layouts. Static demonstrations are explanatory; they must not be represented as a live backend.

## Verification and maintenance

Check dashboard role/task illustrations and controls; no real student/admin authentication or data changes implied. Check every registered anchor, images and asset response, direct URL load and navigation back to projects. Use [all-page acceptance](../../../profile-system/validation/checks/verify_all_pages.mjs) and [route audit](../../../profile-system/validation/checks/verify_website_routes.mjs). Record actual revision and results; no new browser test was run while authoring this guide. If catalog order or IDs change, update the route contract, sitemap, search and cross-links together. See [website handbook](../README.md).
