# Page 24 — AgroTech AI

## Canonical route and implementation

- [Open case study](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/agrotech-ai/)
- [Case study source](../../../world/project-case-studies/agrotech-ai.ts); rendered by [flagship-pages.ts](../../../world/flagship-pages.ts).
- [Public project catalog](../../../profile-system/data/public/flagship-projects.json), sorted by order; numbering from [sitemap.ts](../../../world/site-information/sitemap.ts).
- Shared [case CSS](../../../world/project-case-studies/electric-case.css) and [case controls](../../../world/project-case-studies/electric-case.js). No separate page-specific CSS/JS is registered in the static generator for this case; use the shared controls.
- Build-time static HTML at flagship-projects/agrotech-ai/index.html, not a standalone deployment of the featured application.

## Project scope and evidence

**Category:** AI / Agriculture. Multi-service agriculture platform combining disease and crop APIs with an AI assistant, quiz app, and frontend.

**Documented contribution:** The project is included in Brajesh Kumar’s curated portfolio; the description identifies the system’s components rather than an ownership or deployment claim.

**Catalog technologies:** React, Vite, Node.js, Express, MongoDB, Gemini API, Docker. These are featured project technologies, not dependencies required by the static website. Keep original project descriptions and contribution boundaries in the catalog; do not invent benchmark results, live deployments, ownership or availability.

## Section directory

| Anchor | Section |
| --- | --- |
| [ag-overview](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/agrotech-ai/#ag-overview) | Overview |
| [ag-features](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/agrotech-ai/#ag-features) | Features |
| [ag-architecture](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/agrotech-ai/#ag-architecture) | Architecture |
| [ag-gallery](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/agrotech-ai/#ag-gallery) | Gallery |
| [ag-stack](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/agrotech-ai/#ag-stack) | Technologies |
| [ag-flow](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/agrotech-ai/#ag-flow) | Walkthrough |
| [ag-evidence](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/agrotech-ai/#ag-evidence) | Documentation |
| [ag-neighbors](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/agrotech-ai/#ag-neighbors) | Project navigation |

## Interaction and design contract

Literal markup IDs observed in source (not exhaustive): `ag-grid`, `ag-leaf`, `ag-top`, `case-feature-title`, `case-feature-description`, `case-node-title`, `case-node-description`, `case-art`, `case-art-status`, `case-original`, `case-flow-title`, `case-flow-description`. Imported source references: `../../profile-system/data/public/flagship-projects.json`. The shared static header supplies primary navigation, search, theme and motion controls; case content includes navigation and footer destinations. Keep project-specific controls local, use visible focus and accessible labels, preserve original artwork and source links, and test narrow layouts. Static demonstrations are explanatory; they must not be represented as a live backend.

## Verification and maintenance

Dedicated regression: select second data-case-feature and data-case-node, verify aria-pressed true in all four profiles. Do not imply the case study runs agriculture services. Check every registered anchor, images and asset response, direct URL load and navigation back to projects. Use [all-page acceptance](../../../profile-system/validation/checks/verify_all_pages.mjs) and [route audit](../../../profile-system/validation/checks/verify_website_routes.mjs). Record actual revision and results; no new browser test was run while authoring this guide. If catalog order or IDs change, update the route contract, sitemap, search and cross-links together. See [website handbook](../README.md).
