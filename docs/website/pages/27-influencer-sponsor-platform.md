# Page 27 — Influencer Sponsor Coordination Platform

## Canonical route and implementation

- [Open case study](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/influencer-sponsor-platform/)
- [Case study source](../../../world/project-case-studies/influencer-sponsor-platform.ts); rendered by [flagship-pages.ts](../../../world/flagship-pages.ts).
- [Public project catalog](../../../profile-system/data/public/flagship-projects.json), sorted by order; numbering from [sitemap.ts](../../../world/site-information/sitemap.ts).
- Shared [case CSS](../../../world/project-case-studies/electric-case.css) and [case controls](../../../world/project-case-studies/electric-case.js). Additional [page stylesheet](../../../world/project-case-studies/campaign.css) and [page controls](../../../world/project-case-studies/campaign.js).
- Build-time static HTML at flagship-projects/influencer-sponsor-platform/index.html, not a standalone deployment of the featured application.

## Project scope and evidence

**Category:** Campaign Management / Full-Stack. Campaign app connecting sponsor and influencer accounts through dashboards, REST APIs, and scheduled ad-request checks.

**Documented contribution:** Brajesh Kumar showcases the campaign application and its coordination workflow.

**Catalog technologies:** Python, Flask, Flask-RESTful, Flask-SQLAlchemy, SQLite, APScheduler. These are featured project technologies, not dependencies required by the static website. Keep original project descriptions and contribution boundaries in the catalog; do not invent benchmark results, live deployments, ownership or availability.

## Section directory

| Anchor | Section |
| --- | --- |
| [ic-overview](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/influencer-sponsor-platform/#ic-overview) | Project overview |
| [ic-dashboard](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/influencer-sponsor-platform/#ic-dashboard) | Campaign studio |
| [ic-workflow](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/influencer-sponsor-platform/#ic-workflow) | Campaign workflow |
| [ic-architecture](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/influencer-sponsor-platform/#ic-architecture) | Full-stack architecture |
| [ic-api](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/influencer-sponsor-platform/#ic-api) | REST API explorer |
| [ic-scheduler](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/influencer-sponsor-platform/#ic-scheduler) | Scheduled-check laboratory |
| [ic-stack](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/influencer-sponsor-platform/#ic-stack) | Technology inventory |
| [ic-evidence](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/influencer-sponsor-platform/#ic-evidence) | Project documentation |
| [ic-gallery](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/influencer-sponsor-platform/#ic-gallery) | Original exhibition |
| [ic-transparency](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/influencer-sponsor-platform/#ic-transparency) | Data and transparency |
| [ic-directory](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/influencer-sponsor-platform/#ic-directory) | Project directory |

## Interaction and design contract

Literal markup IDs observed in source (not exhaustive): `ic-grid`, `ic-top`, `ic-role-label`, `ic-role-title`, `ic-stats`, `ic-requests`, `ic-create`, `ic-reset`, `ic-action`, `case-node-title`, `case-node-description`, `ic-operation`, `ic-run-api`, `ic-request-code`, `ic-response-code`, `ic-sched-state`, `ic-runs`, `ic-scanned`, `ic-pending`, `ic-check`, `ic-clear-log`, `ic-log`, `ic-evidence`, `case-art`, `case-art-status`, `case-original`. Imported source references: `../../profile-system/data/public/flagship-projects.json`. The shared static header supplies primary navigation, search, theme and motion controls; case content includes navigation and footer destinations. Keep project-specific controls local, use visible focus and accessible labels, preserve original artwork and source links, and test narrow layouts. Static demonstrations are explanatory; they must not be represented as a live backend.

## Verification and maintenance

Check scenario and campaign coordination controls; distinguish illustrative scheduling from actual sponsor payments or messages. Check every registered anchor, images and asset response, direct URL load and navigation back to projects. Use [all-page acceptance](../../../profile-system/validation/checks/verify_all_pages.mjs) and [route audit](../../../profile-system/validation/checks/verify_website_routes.mjs). Record actual revision and results; no new browser test was run while authoring this guide. If catalog order or IDs change, update the route contract, sitemap, search and cross-links together. See [website handbook](../README.md).
