# Repository roadmap

## Current programme — full repository release preparation

The complete profile ecosystem is now the release scope, not only Developer Universe. The 40 website destinations are implemented in source; historical audit outcomes must not be confused with current revision acceptance. The approved main README must not be manually changed during this programme. Existing authorized scheduled updates remain in place.

| Phase | Scope | Acceptance |
| --- | --- | --- |
| R01 | Root foundation, governance, community templates | Current policies, safe configuration, ownership and linked documentation |
| R02 | Profile documentation | Managed README sections, identity, engineering, research and achievements |
| R03 | Generators, assets and data | Canonical catalog, manifest, output ownership, visualization and schema guides |
| R04 | Automation and integrations | All existing workflows, real triggers, permissions, secrets, output and recovery |
| R05 | Developer Universe | Complete 40-page implementation and design documentation |
| R06 | Repository-wide QA | Actual profile, generator, security, accessibility, link and browser checks |
| R07 | Release engineering | Reviewed candidate, documentation, artifact rights, manifest and integrity |
| R08 | Official repository release | Verified unused tag, published release and confirmed artifacts/deployment |

Proposed stable version: v1.0.0, subject to tag availability and all release gates. Track working status in [docs/release-programme.md](docs/release-programme.md). See [RELEASE.md](RELEASE.md) for acceptance and [GOVERNANCE.md](GOVERNANCE.md) for decisions.

## Historical enhancement checkpoints

The following older entries are retained as historical implementation evidence; statements about remaining website phases reflect their original checkpoint, not current status.

The profile README and its companion GitHub Pages application are maintained by Brajesh Kumar (@brajesh31-dev). Visual enhancements E01–E20 are implemented; the final cleanup is tracked in [ENHANCEMENT_TRACKER.md](profile-system/ENHANCEMENT_TRACKER.md).

## Final integration programme

- E21 — README integration: corrected sequence, redundant content removal, one website entry button; automated checks passed, browser and external checks remain.
- E22 — Automation: controlled publishing, explicit commit metadata, successful active workflow runs; final security and same-revision verification remain.
- E23 — Repository structure: completed and verified; canonical ownership, 109 cumulative retired tracked files, zero unclassified generated outputs, successful post-cleanup audit and refresh. Unique preview history intentionally retained.
- E24 — Functional verification complete: final audit, repeat generation, internal assets, hosted Octocat layout, motion, dependency pins and existing Pages build passed. Eight external page links could not be verified by the automated probe; comprehensive independent security/accessibility certification and common-revision reruns of every scheduled writer are not claimed. See the enhancement tracker for evidence.

At this historical checkpoint, the website enhancement programme was gated on these checks. Preserve approved visual artwork, original footer, research display-only behavior, third-party provenance and existing website functionality.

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
- Activated only `#world` in [e83213c](https://github.com/brajesh31-dev/brajesh31-dev/commit/e83213c4fee015e5ef2ca1e99f2aec0e979d2d6c). Homepage and remaining eight legacy routes retained. Production build and [Pages deployment 48110800419](https://github.com/brajesh31-dev/brajesh31-dev/actions/runs/48110800419) succeeded; the inventory job of [expanded audit 48110881290](https://github.com/brajesh31-dev/brajesh31-dev/actions/runs/48110881290) succeeded. Its browser job subsequently failed because the motion test's name-based locator stopped matching after the button label changed; the shared navigation regression test now uses a stable button selector. The new audit checks scenes, map selection, destination search, theme, motion, responsive layout and route navigation, and captures page and map screenshots.
- Do not start W03 or other page enhancements without the user's next instruction.

### W02.1 — Shared website navigation

- User requested consistent main navigation on every page before further redesign. `world/src/navigation.ts` is the canonical catalog for the ten currently implemented main routes and existing section deep links. `world/src/SiteHeader.tsx` is mounted once by the main application; the former independent home, world and legacy headers are removed. All ten main links are visible in the desktop navigation row and available in the same mobile menu, with one active-page indicator. Theme and motion state are shared across main route changes. Global search includes real pages, section anchors, case studies, technologies and articles. World destination search remains a contextual action inside its directory.
- The existing generated flagship index, ten project detail pages and repository universe retain their content and obtain the same primary navigation catalog from the build template. They are secondary destinations linked from relevant homepage sections, project cards, footer and search; their static navigation does not provide the full React controls. Do not create placeholder routes for proposed pages. Register additional real main pages in the shared catalog as they are implemented.
- [Production deployment 48113033442](https://github.com/brajesh31-dev/brajesh31-dev/actions/runs/48113033442) for revision `415339315e31e2d4c209e875072e6b94ecabf3ed` succeeded. [Navigation audit 48113033724](https://github.com/brajesh31-dev/brajesh31-dev/actions/runs/48113033724): inventory passed; expanded browser checks are running at this checkpoint. The audit exercises navigation across every main page, header persistence, active route, mobile menu, contextual deep links, homepage and Developer World interactions and representative secondary pages.
- At the W02.1 checkpoint no redesign of W03 or later pages had begun. The corrected shared navigation audit [48113402535](https://github.com/brajesh31-dev/brajesh31-dev/actions/runs/48113402535) subsequently passed.

### W03 — Electric Developer Journey

- Implemented the approved Odyssey design in `world/src/ElectricJourney.tsx` and `world/src/electric-journey.css`. The page uses the existing persistent shared header, seven selectable engineering worlds, ten chapters from the existing journey dataset, five mountain checkpoints, five delivery stages, related destinations, future exploration and the Electric footer. No invented dates or proficiency scores.
- All five canonical `assets/developer-odyssey/*.svg` illustrations remain unchanged and are bundled locally. Manual pause and reduced motion use derived static SVGs in memory. Registered the eight section anchors and ten chapter anchors in the shared navigation/search catalog without adding main navbar entries.
- [Pages deployment 48115444337](https://github.com/brajesh31-dev/brajesh31-dev/actions/runs/48115444337) succeeded for `da8fe6ae35470d3f2b704a9158271c3439b5734a`. A concurrent Projects implementation was retained, not overwritten. Expanded Odyssey browser checks were added in `fe803b8abbe8dfec5466c86f27aca8cbbe9de34d`; [combined audit 48115546210](https://github.com/brajesh31-dev/brajesh31-dev/actions/runs/48115546210) at `81417073aa2009d103ca761bdd2165871c0bbb62` is in progress at this checkpoint. Full browser acceptance remains pending.

### W05 — Electric Developer Intelligence

- Implemented the approved Data Observatory in `world/src/ElectricIntelligence.tsx` and `world/src/electric-intelligence.css`, using the existing persistent shared site header. Includes dynamic language composition, primary-language repository filtering and search, original analytics galleries, contribution and coding activity, repository engineering health, npm download reporting windows, impact and source transparency. All eleven section anchors are registered in the shared navigation/search catalog; no new main navigation entries.
- Uses the generated public GitHub dataset and existing header snapshot; no hardcoded metrics or fixed repository/language list. The existing profile refresh/deployment workflow continues to supply updates. Canonical SVG artwork is unchanged, and reduced motion uses static derived SVGs. Missing source data is distinguished from zero; coding time is not inferred from commits.
- Page activated in [17c5508](https://github.com/brajesh31-dev/brajesh31-dev/commit/17c5508fb41da553243489dd5f8ee0aa10237ba7). Concurrent BrajeshOS work was preserved and shared route metadata reconciled. TypeScript/Vite production build passed in the initial audit; expanded browser checks in [175a320](https://github.com/brajesh31-dev/brajesh31-dev/commit/175a32053dd19efabed8ef68a2f15728f9f741a0) exercise data-driven filters, original artwork selection, download windows, section search, shared motion controls and layout. [Audit 48119527879](https://github.com/brajesh31-dev/brajesh31-dev/actions/runs/48119527879) and [deployment 48119682540](https://github.com/brajesh31-dev/brajesh31-dev/actions/runs/48119682540) are pending verification at this checkpoint. No later page redesign was initiated in W05.

### W08 — Electric Achievement Museum

- Implemented the approved Hall of Recognition in `world/src/ElectricMuseum.tsx` and `world/src/electric-museum.css`, preserving the persistent shared header and ten main routes. The museum includes a featured badge carousel, original Hall of Fame SVG, eight published event records (six awards and two participations), searchable original badge inventory (32 images), cloud and GSSoC collections, linked Holopin and AI Atlas, engineering milestones and source transparency.
- Data comes from the canonical achievement and badge inventory JSON files. Original local artwork remains unchanged; credential validity and developer-supplied results are not independently verified. The existing external Holopin and AI Atlas badges retain their source links and unavailable-image fallback. Manual pause and reduced motion preserve the trophy artwork via a derived static SVG.
- Registered museum section and individual exhibit deep links in the global search. Added both achievement datasets to Pages deployment triggers and input fingerprint. [Production deployment 48123140394](https://github.com/brajesh31-dev/brajesh31-dev/actions/runs/48123140394) passed. [Expanded browser audit 48123224033](https://github.com/brajesh31-dev/brajesh31-dev/actions/runs/48123224033) is pending at this checkpoint; checks include local image decoding, carousel, filters, full-size viewer, search deep links, motion and responsive layout. No later page redesign initiated in this phase.

### W10 — Electric Knowledge & Engineering Journal

- Implemented the approved Knowledge Library in `world/src/ElectricKnowledge.tsx`, `world/src/electric-knowledge.css` and `world/src/knowledge-data.ts`. The tenth main route uses the persistent shared navbar. Replaced the remaining legacy page shell without changing the other nine Electric routes. Includes editorial spotlight, searchable article categories, research architecture gallery, seven supplied research modules, searchable five-volume publication library and cover viewer, five proposed research directions, knowledge index, source transparency and collaboration.
- The canonical Medium-generated README article block is now the shared source for homepage articles, journal article cards and global search. The existing Medium refresh workflow still selects the latest three valid feed items; the Pages deployment workflow includes successful journal refreshes, README changes and the canonical research-signal dataset in its deployment fingerprint. Original illustrations are bundled locally without source modifications; reduced motion uses derived static SVGs. Research specifications and publication references retain their developer-supplied verification status.
- [Production deployment 48126410464](https://github.com/brajesh31-dev/brajesh31-dev/actions/runs/48126410464) passed for the Page 10 implementation and synchronization changes. [Browser audit 48126539487](https://github.com/brajesh31-dev/brajesh31-dev/actions/runs/48126539487) includes the new journal, artwork, research module, publication viewer, search and responsive checks; final browser acceptance remains pending at this checkpoint. All ten main Electric page implementations are present. This is not a claim that every supplementary page or full-site acceptance gate is complete.

### W12 — Electric Engineering in Practice

- Implemented the approved Engineering Studio in `world/src/ElectricEngineering.tsx`, `world/src/electric-engineering.css`, and `world/src/engineering-data.ts`. Dedicated supplementary route `#engineering-practice`, with ten section anchors under the unique `epr-` prefix (avoids existing flagship project anchor collisions). Preserves the ten-entry shared navbar and concurrent Technical Expertise changes.
- Includes five interactive engineering disciplines, three delivery stages, eight security principles, eight innovation stages, eight decision criteria, eight searchable public evidence categories, original documentation and relevant project case studies. Thirteen canonical core illustrations are bundled locally with existing light/dark variants and derived static reduced-motion versions. The reference architecture is not presented as verified production deployment evidence.
- Homepage, About Me, Journey, Knowledge Library and global search link to the dedicated page. Production TypeScript/Vite build passed in [48139664289](https://github.com/brajesh31-dev/brajesh31-dev/actions/runs/48139664289), but GitHub Pages reported an artifact metadata lookup failure after successful upload; the deployment job has been requested for retry. [Expanded browser audit 48139755622](https://github.com/brajesh31-dev/brajesh31-dev/actions/runs/48139755622) includes the new engineering page checks and remains pending verification. No additional page redesign was initiated in W12.
- Final verification: [Pages deployment 48140118018](https://github.com/brajesh31-dev/brajesh31-dev/actions/runs/48140118018) succeeded, including production build, artifact upload, and publishing. [Browser and inventory audit 48139755622](https://github.com/brajesh31-dev/brajesh31-dev/actions/runs/48139755622) completed successfully; all four browser configurations reported the thirteen original artworks and the discipline, stage, evidence filter, search, shared navigation and motion checks. The earlier Pages artifact lookup and concurrency cancellation are superseded by this successful deployment. W12 implementation and specified acceptance checks are complete.

### W16 — Electric AI Research Observatory

- Implemented the approved Intelligence Laboratory in `world/src/ElectricResearch.tsx` and `world/src/electric-research.css`. Dedicated supplementary route `#research-observatory`, nine `ar-` section anchors and individual research module inspection links. Preserves the ten-entry shared navbar and existing page implementations.
- Uses shared canonical `knowledge-data.ts` research entries and `research-signals.json` specifications; four synchronized domain views, seven searchable modules, three conceptual method pipelines, five proposed research frontiers, related project case studies and source transparency. All five original observatory illustrations are bundled locally without changing their source files; derived static SVGs support reduced motion. No independent model evaluation results are asserted.
- Homepage, Knowledge Library, Engineering in Practice and global search link to the dedicated observatory. Production build and artifact upload passed in [48146807032](https://github.com/brajesh31-dev/brajesh31-dev/actions/runs/48146807032), but publishing was superseded by concurrent workflow updates. [Subsequent deployment 48146952949](https://github.com/brajesh31-dev/brajesh31-dev/actions/runs/48146952949) and [expanded browser audit 48146952912](https://github.com/brajesh31-dev/brajesh31-dev/actions/runs/48146952912) are pending final verification at this checkpoint. No subsequent even-numbered page was initiated in this phase.

### W18 — Electric Hackathon Hall of Fame

- Implemented the approved Innovation Arena in `world/src/ElectricHackathons.tsx` and `world/src/electric-hackathons.css`. Dedicated supplementary route `#hackathon-hall-of-fame`, nine `hf-` section anchors and canonical event inspector links. Preserves the ten-entry shared navbar and concurrent Repository Universe changes.
- The public achievement dataset supplies eight event records (six awards, three wins including track wins, and two participation records). Includes a trophy carousel, award gallery, original preserved trophy museum SVG, category distribution, searchable event archive, participation showcases, five-stage illustrative workbench, source transparency and contextual navigation. New trophy graphics are explicitly decorative, not award photographs. No event dates or evidence links are fabricated.
- Homepage, Achievement Museum and global search link to the new dedicated page. [Production deployment 48150524836](https://github.com/brajesh31-dev/brajesh31-dev/actions/runs/48150524836) succeeded. [Expanded browser audit 48150711849](https://github.com/brajesh31-dev/brajesh31-dev/actions/runs/48150711849) contains the new Hall of Fame acceptance checks and is pending final verification at this checkpoint. No subsequent even-numbered page was initiated.
