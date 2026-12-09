# Page 28 — Arexa Website

## Canonical route and implementation

- [Open case study](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/arexa-website/)
- [Case study source](../../../world/project-case-studies/arexa-website.ts); rendered by [flagship-pages.ts](../../../world/flagship-pages.ts).
- [Public project catalog](../../../profile-system/data/public/flagship-projects.json), sorted by order; numbering from [sitemap.ts](../../../world/site-information/sitemap.ts).
- Shared [case CSS](../../../world/project-case-studies/electric-case.css) and [case controls](../../../world/project-case-studies/electric-case.js). Additional [page stylesheet](../../../world/project-case-studies/arexa.css) and [page controls](../../../world/project-case-studies/arexa.js).
- Build-time static HTML at flagship-projects/arexa-website/index.html, not a standalone deployment of the featured application.

## Project scope and evidence

**Category:** XR / Web Experience. Built the Arexa XR studio website as a multi-page React application for its services, work, industries, case studies, and contact flows.

**Documented contribution:** Brajesh Kumar built the multi-page XR studio website.

**Catalog technologies:** React, TypeScript, Vite, Tailwind CSS, Framer Motion. These are featured project technologies, not dependencies required by the static website. Keep original project descriptions and contribution boundaries in the catalog; do not invent benchmark results, live deployments, ownership or availability.

## Section directory

| Anchor | Section |
| --- | --- |
| [ax-overview](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/arexa-website/#ax-overview) | Engineering overview |
| [ax-lab](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/arexa-website/#ax-lab) | Responsive experience laboratory |
| [ax-carousel](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/arexa-website/#ax-carousel) | Media carousel |
| [ax-architecture](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/arexa-website/#ax-architecture) | Frontend architecture |
| [ax-seo](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/arexa-website/#ax-seo) | Technical SEO |
| [ax-gallery](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/arexa-website/#ax-gallery) | Original artwork |
| [ax-stack](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/arexa-website/#ax-stack) | Technology inventory |
| [ax-evidence](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/arexa-website/#ax-evidence) | Project evidence |
| [ax-neighbors](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/arexa-website/#ax-neighbors) | Project navigation |

## Interaction and design contract

Literal markup IDs observed in source (not exhaustive): `ax-grid`, `ax-grad`, `ax-top`, `ax-browser`, `ax-address`, `ax-mockbody`, `ax-route-label`, `ax-route-title`, `ax-route-desc`, `ax-device-label`, `ax-frame`, `ax-slide-num`, `ax-slide-title`, `ax-slide-desc`, `ax-prev`, `ax-next`, `case-node-title`, `case-node-description`, `case-art`, `case-art-status`, `case-original`. Imported source references: `../../profile-system/data/public/flagship-projects.json`. The shared static header supplies primary navigation, search, theme and motion controls; case content includes navigation and footer destinations. Keep project-specific controls local, use visible focus and accessible labels, preserve original artwork and source links, and test narrow layouts. Static demonstrations are explanatory; they must not be represented as a live backend.

## Verification and maintenance

Dedicated regression: choose last device, verify browser data-device; advance slide and verify slide number changes. Check every registered anchor, images and asset response, direct URL load and navigation back to projects. Use [all-page acceptance](../../../profile-system/validation/checks/verify_all_pages.mjs) and [route audit](../../../profile-system/validation/checks/verify_website_routes.mjs). Record actual revision and results; no new browser test was run while authoring this guide. If catalog order or IDs change, update the route contract, sitemap, search and cross-links together. See [website handbook](../README.md).
