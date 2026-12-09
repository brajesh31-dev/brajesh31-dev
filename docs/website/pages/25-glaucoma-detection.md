# Page 25 — Glaucoma Detection using Deep Learning & NSGA-II

## Canonical route and implementation

- [Open case study](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/glaucoma-detection/)
- [Case study source](../../../world/project-case-studies/glaucoma-detection.ts); rendered by [flagship-pages.ts](../../../world/flagship-pages.ts).
- [Public project catalog](../../../profile-system/data/public/flagship-projects.json), sorted by order; numbering from [sitemap.ts](../../../world/site-information/sitemap.ts).
- Shared [case CSS](../../../world/project-case-studies/electric-case.css) and [case controls](../../../world/project-case-studies/electric-case.js). Additional [page stylesheet](../../../world/project-case-studies/glaucoma.css) and [page controls](../../../world/project-case-studies/glaucoma.js).
- Build-time static HTML at flagship-projects/glaucoma-detection/index.html, not a standalone deployment of the featured application.

## Project scope and evidence

**Category:** Medical AI / Research. Retinal-image training and inference pipeline with CNN and transfer-learning support, NSGA-II hyperparameter search, and Grad-CAM++ visualizations.

**Documented contribution:** Brajesh Kumar showcases this research pipeline; no clinical validation or diagnostic-performance claim is made.

**Catalog technologies:** Python, PyTorch, TorchVision, scikit-learn, DEAP, Flask. These are featured project technologies, not dependencies required by the static website. Keep original project descriptions and contribution boundaries in the catalog; do not invent benchmark results, live deployments, ownership or availability.

## Section directory

| Anchor | Section |
| --- | --- |
| [gl-overview](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/glaucoma-detection/#gl-overview) | Research overview |
| [gl-pipeline](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/glaucoma-detection/#gl-pipeline) | Research pipeline |
| [gl-validation](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/glaucoma-detection/#gl-validation) | Five-fold cross-validation |
| [gl-optimization](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/glaucoma-detection/#gl-optimization) | NSGA-II optimization |
| [gl-explain](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/glaucoma-detection/#gl-explain) | Grad-CAM++ explainability |
| [gl-stack](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/glaucoma-detection/#gl-stack) | Technology inventory |
| [gl-evidence](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/glaucoma-detection/#gl-evidence) | Research evidence |
| [gl-gallery](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/glaucoma-detection/#gl-gallery) | Original exhibition |
| [gl-transparency](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/glaucoma-detection/#gl-transparency) | Research transparency |
| [gl-directory](https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/glaucoma-detection/#gl-directory) | Project directory |

## Interaction and design contract

Literal markup IDs observed in source (not exhaustive): `gl-heat-group`, `gl-top`, `case-node-title`, `case-node-description`, `gl-foldnote`, `gl-opt-title`, `gl-opt-text`, `gl-opacity`, `gl-opacity-value`, `gl-evidence`, `case-art`, `case-art-status`, `case-original`. Imported source references: `../../profile-system/data/public/flagship-projects.json`. The shared static header supplies primary navigation, search, theme and motion controls; case content includes navigation and footer destinations. Keep project-specific controls local, use visible focus and accessible labels, preserve original artwork and source links, and test narrow layouts. Static demonstrations are explanatory; they must not be represented as a live backend.

## Verification and maintenance

Check interactive model/optimization and heatmap illustrations; never treat them as clinical validation or medical advice. Check every registered anchor, images and asset response, direct URL load and navigation back to projects. Use [all-page acceptance](../../../profile-system/validation/checks/verify_all_pages.mjs) and [route audit](../../../profile-system/validation/checks/verify_website_routes.mjs). Record actual revision and results; no new browser test was run while authoring this guide. If catalog order or IDs change, update the route contract, sitemap, search and cross-links together. See [website handbook](../README.md).
