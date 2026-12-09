# Page 31 — Self-Healing Intrusion Detection System

## Canonical route and implementation

- [Open case study](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/self-healing-ids/)
- [Case study source](../../../world/project-case-studies/self-healing-ids.ts); rendered by [flagship-pages.ts](../../../world/flagship-pages.ts).
- [Public project catalog](../../../profile-system/data/public/flagship-projects.json), sorted by order; numbering from [sitemap.ts](../../../world/site-information/sitemap.ts).
- Shared [case CSS](../../../world/project-case-studies/electric-case.css) and [case controls](../../../world/project-case-studies/electric-case.js). Additional [page stylesheet](../../../world/project-case-studies/ids.css) and [page controls](../../../world/project-case-studies/ids.js).
- Build-time static HTML at flagship-projects/self-healing-ids/index.html, not a standalone deployment of the featured application.

## Project scope and evidence

**Category:** AI / Cybersecurity. Built a Streamlit IDS prototype that runs bundled demo flows through XGBoost detection and decision-tree playbook selection, then visualizes simulated response actions.

**Documented contribution:** Brajesh Kumar built the prototype. Response actions are simulations.

**Catalog technologies:** Python, Streamlit, XGBoost, scikit-learn, pandas, joblib. These are featured project technologies, not dependencies required by the static website. Keep original project descriptions and contribution boundaries in the catalog; do not invent benchmark results, live deployments, ownership or availability.

## Section directory

| Anchor | Section |
| --- | --- |
| [ids-overview](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/self-healing-ids/#ids-overview) | Project overview |
| [ids-architecture](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/self-healing-ids/#ids-architecture) | Three-tier architecture |
| [ids-lab](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/self-healing-ids/#ids-lab) | Security operations center |
| [ids-playbooks](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/self-healing-ids/#ids-playbooks) | Response playbooks |
| [ids-evaluation](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/self-healing-ids/#ids-evaluation) | Demonstration and evaluation |
| [ids-stack](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/self-healing-ids/#ids-stack) | Technology inventory |
| [ids-research](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/self-healing-ids/#ids-research) | Project documentation |
| [ids-gallery](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/self-healing-ids/#ids-gallery) | Original exhibition |
| [ids-evidence](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/self-healing-ids/#ids-evidence) | Data and transparency |
| [ids-directory](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/self-healing-ids/#ids-directory) | Project directory |

## Interaction and design contract

Literal markup IDs observed in source (not exhaustive): `ids-grid`, `ids-glow`, `ids-top`, `case-node-title`, `case-node-description`, `ids-status`, `ids-scenario`, `ids-single`, `ids-batch`, `ids-reset`, `ids-counters`, `ids-distribution`, `ids-network-status`, `ids-decision`, `ids-action-desc`, `ids-packets`, `ids-log-filter`, `ids-log`, `ids-copy-log`, `ids-copy-status`, `ids-single-jump`, `ids-batch-jump`, `ids-research`, `case-art`, `case-art-status`, `case-original`. Imported source references: `../../profile-system/data/public/flagship-projects.json`. The shared static header supplies primary navigation, search, theme and motion controls; case content includes navigation and footer destinations. Keep project-specific controls local, use visible focus and accessible labels, preserve original artwork and source links, and test narrow layouts. Static demonstrations are explanatory; they must not be represented as a live backend.

## Verification and maintenance

Check model/flow and mitigation demonstration controls; response is simulated, not a live firewall action. Preserve dataset and performance evidence boundaries. Check every registered anchor, images and asset response, direct URL load and navigation back to projects. Use [all-page acceptance](../../../profile-system/validation/checks/verify_all_pages.mjs) and [route audit](../../../profile-system/validation/checks/verify_website_routes.mjs). Record actual revision and results; no new browser test was run while authoring this guide. If catalog order or IDs change, update the route contract, sitemap, search and cross-links together. See [website handbook](../README.md).
