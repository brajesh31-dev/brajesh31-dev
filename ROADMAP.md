# Repository roadmap

The profile README and its companion GitHub Pages application are maintained by Brajesh Kumar (@brajesh31-dev). Visual enhancements E01–E20 are implemented; the final cleanup is tracked in [ENHANCEMENT_TRACKER.md](profile-system/ENHANCEMENT_TRACKER.md).

## Final integration programme

- E21 — README integration: corrected sequence, redundant content removal, one website entry button; automated checks passed, browser and external checks remain.
- E22 — Automation: controlled publishing, explicit commit metadata, successful active workflow runs; final security and same-revision verification remain.
- E23 — Repository structure: completed and verified; canonical ownership, 109 cumulative retired tracked files, zero unclassified generated outputs, successful post-cleanup audit and refresh. Unique preview history intentionally retained.
- E24 — Functional verification complete: final audit, repeat generation, internal assets, hosted Octocat layout, motion, dependency pins and existing Pages build passed. Eight external page links could not be verified by the automated probe; comprehensive independent security/accessibility certification and common-revision reruns of every scheduled writer are not claimed. See the enhancement tracker for evidence.

Do not start the website enhancement programme until these gates are closed. Preserve approved visual artwork, original footer, research display-only behavior, third-party provenance and existing website functionality.

## Maintenance rules

Use the [architecture](docs/architecture.md) and [output ownership configuration](profile-system/config/output-ownership.json) as the current source of truth. Keep secrets in repository settings, never in generated files. Publish only real changed outputs with validated destinations. Record failures explicitly; do not infer success from skipped jobs. Avoid force pushes and history rewrites.

## Next programme

The user has now explicitly approved the Electric homepage implementation and the upload of the original portrait. The homepage is the first website phase. The user has subsequently authorized Page 02 (Developer World); the remaining eight existing environments are preserved and their redesign remains on hold.

### W01 — Electric homepage

- Implemented the approved 23-section homepage, nine social destinations, responsive header/footer, searchable command palette, appearance controls, original visual galleries and safe navigation terminal in `world/src/ElectricHome.tsx` and `world/src/electric.css`.
- Added the original user-supplied JPEG at `world/src/assets/identity/20260718_163641.jpg`, byte-identical Git blob `26926af8b7c7ae7921a2b6ad55633194afd57371` (220,077 bytes). CSS frames the image without rewriting the file.
- Updated the existing Pages workflow to fingerprint canonical homepage inputs and use the pinned Node 24 artifact uploader. Successful [deployment with the original image](https://github.com/brajesh31-dev/brajesh31-dev/actions/runs/48108125038). The downloaded deployment artifact also matched the source JPEG SHA-256.
- Browser inspection captured the new desktop hero and checked the original image dimensions/checksum, 23 sections, nine social links, hero fit and search. The expanded audit initially stopped on an ambiguous motion-button test selector; the selector was corrected in `39414bf92ba519c3215ec67bc53e3f8f9b759012`. The second audit stopped on a Node-side test reference to `location`; fixed in `055b48b175da9497aee131c9307f3944f9eec4c5`. [Latest audit](https://github.com/brajesh31-dev/brajesh31-dev/actions/runs/48108932348) completed successfully. Deployment, original-photo checksum and the expanded homepage browser checks passed.
- Website-specific future refinements (full production motion engine, independent accessibility/security assessment and redesign of the individual environments) remain separate work. Keep existing README assets and workflows intact.

### W02 — Electric Developer World

- Implemented the approved Developer World page in `world/src/ElectricWorld.tsx` and `world/src/electric-world.css`, reusing Electric homepage styling and the original Metropolis, World Connection and Space Station SVGs directly from their canonical locations. The original SVG files are unchanged. Normal animation uses the original bundled SVGs; pause/reduced-motion displays derived static copies in memory without altering source assets.
- Added a three-environment explorer, ten selectable destinations from existing `locations` data, searchable directory, contextual destination panel, Earth/orbit modules, transit experience, related routes, responsive navigation and Electric footer. The map is explicitly schematic rather than geographic or live infrastructure.
- Activated only `#world` in [e83213c](https://github.com/brajesh31-dev/brajesh31-dev/commit/e83213c4fee015e5ef2ca1e99f2aec0e979d2d6c). Homepage and remaining eight legacy routes retained. Production build and [Pages deployment 48110800419](https://github.com/brajesh31-dev/brajesh31-dev/actions/runs/48110800419) succeeded; the inventory job of [expanded audit 48110881290](https://github.com/brajesh31-dev/brajesh31-dev/actions/runs/48110881290) succeeded. Its browser job is still running at this checkpoint; do not claim complete browser acceptance until verified. The new audit checks scenes, map selection, destination search, theme, motion, responsive layout and route navigation, and captures page and map screenshots.
- Do not start W03 or other page enhancements without the user's next instruction.
