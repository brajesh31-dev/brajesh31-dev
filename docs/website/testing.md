# Website acceptance and regression testing

## Build and test environment

Use a reviewed revision and run npm ci and npm run build in world. The [repository audit workflow](../../.github/workflows/audit-repository-structure.yml) installs Node 22 and isolated Playwright 1.65.2 with Chromium, sets PROFILE_BROWSER_MODULES and invokes the checks. Use that actual definition for local reproduction rather than adding browser tooling to the website dependencies. Record revision and runtime versions.

| Check | Scope |
| --- | --- |
| [verify_website_routes.mjs](../../profile-system/validation/checks/verify_website_routes.mjs) | 40 routes × 4 profiles = 160; unique numbered routes, declared anchors, primary navigation, visible headings, local response failures and horizontal overflow |
| [verify_all_pages.mjs](../../profile-system/validation/checks/verify_all_pages.mjs) | 40 desktop-dark page checks plus 12 targeted regressions in three additional profiles = 76 page/profile entries; additional not-found checks |
| [verify_browser.mjs](../../profile-system/validation/checks/verify_browser.mjs) | Complementary local README and website browser evidence |
| [verify_readme_external.py](../../profile-system/validation/checks/verify_readme_external.py) | External link/image service probes, separate from local routes |

Profiles are desktop-dark and desktop-light at 1440×900, plus mobile-dark-reduced and mobile-light-reduced at 390×844. The targeted functional pages are 10, 20, 22, 24, 26, 28, 30, 32, 34, 36, 38 and 40. See each [page guide](README.md) for specific test expectations. Local acceptance blocks external network requests; do not reinterpret that as proof of remote service availability.

## Evidence and limits

Capture individual page results, console/network errors, screenshots, test revision, and failing selectors or anchor IDs. Screenshots alone do not establish correct interactions. Keep historical run evidence tied to its revision. Browser test artifacts expire after seven days. Automated route checks do not replace manual keyboard, screen-reader, zoom, contrast and mobile input testing; they are not exhaustive feature tests or live-host checks.

R06 remediated the R04 deployment failure and recorded a successful live fingerprint check in run 48414622981. Browser acceptance and expanded repository audits are separately tracked against their actual revisions; R05 itself was documentation only. See [workflow verification](../workflows/verification.md).
