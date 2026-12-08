# Repository roadmap

The profile README and its companion GitHub Pages application are maintained by Brajesh Kumar (@brajesh31-dev). Visual enhancements E01–E20 are implemented; the final cleanup is tracked in [ENHANCEMENT_TRACKER.md](profile-system/ENHANCEMENT_TRACKER.md).

## Final integration programme

- E21 — README integration: corrected sequence, redundant content removal, one website entry button; automated checks passed, browser and external checks remain.
- E22 — Automation: controlled publishing, explicit commit metadata, successful active workflow runs; final security and same-revision verification remain.
- E23 — Repository structure: completed and verified; canonical ownership, 109 cumulative retired tracked files, zero unclassified generated outputs, successful post-cleanup audit and refresh. Unique preview history intentionally retained.
- E24 — Next (not started): end-to-end verification, repeatable generation, workflow execution, asset references, identity, security, responsiveness, motion, external dependencies and Pages build.

Do not start the website enhancement programme until these gates are closed. Preserve approved visual artwork, original footer, research display-only behavior, third-party provenance and existing website functionality.

## Maintenance rules

Use the [architecture](docs/architecture.md) and [output ownership configuration](profile-system/config/output-ownership.json) as the current source of truth. Keep secrets in repository settings, never in generated files. Publish only real changed outputs with validated destinations. Record failures explicitly; do not infer success from skipped jobs. Avoid force pushes and history rewrites.

## Next programme

After E24, separately plan improvements to the existing React/Vite Developer Universe website. No website redesign is authorized by the profile cleanup alone.
