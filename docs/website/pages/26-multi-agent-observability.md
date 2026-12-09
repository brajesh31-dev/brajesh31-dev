# Page 26 — Multi-Agent Observability with OpenTelemetry

## Canonical route and implementation

- [Open case study](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/multi-agent-observability/)
- [Case study source](../../../world/project-case-studies/multi-agent-observability.ts); rendered by [flagship-pages.ts](../../../world/flagship-pages.ts).
- [Public project catalog](../../../profile-system/data/public/flagship-projects.json), sorted by order; numbering from [sitemap.ts](../../../world/site-information/sitemap.ts).
- Shared [case CSS](../../../world/project-case-studies/electric-case.css) and [case controls](../../../world/project-case-studies/electric-case.js). Additional [page stylesheet](../../../world/project-case-studies/observability.css) and [page controls](../../../world/project-case-studies/observability.js).
- Build-time static HTML at flagship-projects/multi-agent-observability/index.html, not a standalone deployment of the featured application.

## Project scope and evidence

**Category:** Agentic AI / Observability. LangGraph multi-agent reference system instrumented to trace routing decisions, tool calls, latency, token usage, and failures.

**Documented contribution:** Brajesh Kumar showcases this instrumented multi-agent reference implementation.

**Catalog technologies:** Python, LangGraph, OpenTelemetry, OTLP. These are featured project technologies, not dependencies required by the static website. Keep original project descriptions and contribution boundaries in the catalog; do not invent benchmark results, live deployments, ownership or availability.

## Section directory

| Anchor | Section |
| --- | --- |
| [ob-overview](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/multi-agent-observability/#ob-overview) | Overview |
| [ob-console](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/multi-agent-observability/#ob-console) | Observability laboratory |
| [ob-architecture](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/multi-agent-observability/#ob-architecture) | Architecture |
| [ob-telemetry](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/multi-agent-observability/#ob-telemetry) | Telemetry and JSON inspector |
| [ob-gallery](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/multi-agent-observability/#ob-gallery) | Original artwork |
| [ob-stack](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/multi-agent-observability/#ob-stack) | Technologies |
| [ob-evidence](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/multi-agent-observability/#ob-evidence) | Documentation |
| [ob-neighbors](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/multi-agent-observability/#ob-neighbors) | Project navigation |

## Interaction and design contract

Literal markup IDs observed in source (not exhaustive): `ob-grid`, `ob-top`, `ob-scenario`, `ob-run`, `ob-state`, `ob-waterfall`, `ob-scale`, `ob-span-name`, `ob-span-detail`, `ob-events`, `case-node-title`, `case-node-description`, `ob-json`, `case-art`, `case-art-status`, `case-original`. Imported source references: `../../profile-system/data/public/flagship-projects.json`. The shared static header supplies primary navigation, search, theme and motion controls; case content includes navigation and footer destinations. Keep project-specific controls local, use visible focus and accessible labels, preserve original artwork and source links, and test narrow layouts. Static demonstrations are explanatory; they must not be represented as a live backend.

## Verification and maintenance

Dedicated regression: select scenario, run, verify waterfall buttons and span details. Demonstration traces do not establish production monitoring. Check every registered anchor, images and asset response, direct URL load and navigation back to projects. Use [all-page acceptance](../../../profile-system/validation/checks/verify_all_pages.mjs) and [route audit](../../../profile-system/validation/checks/verify_website_routes.mjs). Record actual revision and results; no new browser test was run while authoring this guide. If catalog order or IDs change, update the route contract, sitemap, search and cross-links together. See [website handbook](../README.md).
