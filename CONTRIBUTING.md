# Contributing to the Brajesh31 Developer Profile Ecosystem

Maintainer: Brajesh Kumar ([@brajesh31-dev](https://github.com/brajesh31-dev)).

## 1. Project scope and contribution principles

This repository contains the public GitHub profile, its managed README regions, original and generated visual collections, Python-based generators and public data collectors, GitHub Actions automation, and the React/TypeScript Developer Universe companion application. The application includes static case-study and information pages generated during the Vite build. A contribution may affect several of these surfaces even when it changes only one source file.

The guiding principles are source ownership, reproducibility, accessibility, privacy, truthful metrics, preservation of approved artwork, and minimal unrelated change. Read [LICENSE](LICENSE), [NOTICE.md](NOTICE.md), [SECURITY.md](SECURITY.md), and [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) before contributing.

## 2. Select the appropriate contribution path

| Change | Primary source | Review considerations |
| --- | --- | --- |
| Identity or professional links | profile-system/config/identity/ and integration configuration | Current account identity, privacy, destination validity |
| README composition | profile-system/generators/sections/ and canonical configuration | Managed markers, ordering, original artwork and alt text |
| Generated visualization | Owning generator or workflow | Manifest registration, theme variants, stable output paths |
| Public metrics | profile-system/data/ and collector implementation | Measurement window, units, source and fallback status |
| Website interaction | world/src/ | Route registration, keyboard behavior, mobile layout |
| Static case or information page | world/project-case-studies/ or world/site-information/ and world/flagship-pages.ts | Canonical URL, shared shell, search and sitemap |
| Automation | .github/workflows/ and publishing utilities | Permission scope, triggers, output ownership, race safety |
| Documentation | docs/ or profile-system/documentation/ | Correct paths, real implementation and evidence |

Use an issue for a substantial redesign, new integration, new external dependency, changed data-collection scope, or licensing question. A narrowly scoped correction can be proposed directly.

## 3. Development setup

Clone the public repository and work from its current main revision. Use a short-lived branch for outside contributions. The maintainer may integrate small, validated changes directly to main. Never force-push shared history or use another person's identity in commit metadata.

The website uses the lockfile in world/ and npm scripts declared in world/package.json:

```sh
git clone https://github.com/brajesh31-dev/brajesh31-dev.git
cd brajesh31-dev
cd world
npm ci
npm run dev
npm run build
npm run preview
```

Use the Node version supported by the checked-in Actions configuration. Follow [installation](docs/installation.md) and the current workflow for exact runner setup. Profile generation uses Python and checked-in configuration; some collectors require optional provider credentials and some generation paths require Pillow. Use an isolated environment and the dependency versions in the workflows rather than installing arbitrary latest versions.

## 4. Protect the approved main README

The root README.md is the public profile. During the current documentation and release programme, do not manually edit it. This rule does not disable its existing authorized scheduled generation and Medium feed updates. Any future intentional composition change must be separately approved, made through the appropriate canonical generator or input, and reviewed as a complete rendered diff.

Respect the PROFILE-SYSTEM and BLOG-POST-LIST marker boundaries. Do not duplicate a managed section, remove markers, reformat the entire file, or insert a new badge into an unrelated generated region. Verify that all image paths, links and alternative text still work. Preserve the original portrait, historical evidence and artwork rather than replacing them with unverified substitutes.

## 5. Data and source integrity

Public metrics must retain their source, scope, timestamp, units and recorded collection status. Do not convert unavailable values into zero or use a target as an achieved performance result. Do not infer coding duration from contribution counts. WakaTime's public profile is https://wakatime.com/@Brajesh31; its public link does not establish authenticated all-time measurement.

Do not introduce private repository names, credentials, raw editor activity, confidential logs, unapproved personal details or fabricated research evidence into public artifacts. Flag any uncertainty about attribution or redistribution rights before adding an asset.

## 6. Generated files and canonical ownership

Consult profile-system/config/output-ownership.json and profile-system/ASSET_MANIFEST.json before changing generated output. Independently owned contribution, achievement and journal assets must remain in their designated paths. Update the owner rather than a transient scratch copy. A generation change should be repeatable and must not rewrite unrelated output.

For a generator change, inspect both dark and light variants, any still or reduced-motion representations, SVG serialization, file size and visual behavior. Do not introduce duplicate copies of original assets merely to make a link convenient. Reuse existing canonical paths where the build supports them.

## 7. Website contribution requirements

Preserve the ten-entry primary navigation and the separation of supplementary destinations, case studies and information pages. Update the appropriate canonical route definitions, global search index, HTML sitemap and static-page generator when a new destination is approved. XML sitemaps should contain canonical document URLs, not duplicate hash-only sections.

Use semantic HTML, labeled controls and visible focus. Keep interactions keyboard-operable, ensure dialogs restore focus appropriately, respect system reduced motion and the existing motion preference, and test dark/light layouts without horizontal scrolling. A local simulation must not be described as a live backend, real security mitigation, clinical tool or production benchmark.

## 8. Verification before integration

Run checks relevant to the changed source. The repository audit defines the authoritative command sequence; use its current dependency setup and read its results rather than treating a queued workflow as passed.

| Verification | Command or evidence |
| --- | --- |
| Website production build | From world/: npm ci and npm run build |
| Asset paths and ownership | python3 -B profile-system/validation/checks/audit_asset_paths.py |
| README integration | python3 -B profile-system/validation/checks/validate_readme_integration.py |
| Publishing tests | python3 -B -m unittest discover -s profile-system/validation/tests/publishing -v |
| Repeat generation | verify_repeat_generation.py using the workflow environment |
| Browser and route tests | verify_browser.mjs, verify_all_pages.mjs, verify_website_routes.mjs using isolated Playwright tooling |
| External resources | verify_readme_external.py; report unavailable probes honestly |

A build passing does not establish complete visual, manual accessibility or external-provider verification. Document exact failing checks and the revision tested. Do not silence a genuine failure simply to obtain a green workflow.

## 9. Commit and pull-request checklist

Use descriptive subjects such as docs(profile): clarify source ownership or fix(website): restore keyboard focus. Keep one file per maintainer documentation commit where practical; dependent changes may require a coherent atomic commit to avoid breaking intermediate revisions. Preserve legitimate contributor attribution. Outside contributors should use their own identity.

A proposal should explain the problem, change, affected paths and data, test commands and results, accessibility impact, any privacy or security concerns, generated output ownership, and rollback approach. Attach only redacted evidence. Review the full diff and resolve conflicts against the newest main without overwriting concurrent work.

## 10. Release and post-integration maintenance

Follow [RELEASE.md](RELEASE.md) for release acceptance. Versioned artifacts must come from a validated immutable revision, include applicable notices and contain no secrets. After integration, inspect the appropriate Actions run and deployment if the change affects published website inputs. Report regressions using [SUPPORT.md](SUPPORT.md). A generated change that recurs should be corrected in its producer, not repeatedly patched by hand.

The maintainer may decline changes that violate privacy, provenance, accessibility, reliability or the approved project direction. Good-faith questions and focused improvements are welcome.
