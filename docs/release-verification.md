# R06 — Repository verification and release gates

## Scope

Maintainer: Brajesh Kumar. R06 began at 205fdb96eff4e624ee804fe6a3a1e1b15dd382c5. The tested remediation revision is 3b9634fe4a62dc3de746ea4c3a9979ea46f4aeac. This is a verification checkpoint, not a stable release tag. Later documentation commits and authorized scheduled refreshes may advance main.

## Remediation and execution evidence

- [Pages fix 8bc9cc4](https://github.com/brajesh31-dev/brajesh31-dev/commit/8bc9cc4e65db0ea6eecb3a823494d1804634d3e8): split build/deploy, pinned official artifact uploader, job-specific permissions, completed-build artifact handoff, live fingerprint verification, explicit triggers for all twelve publishers.
- [Documentation validation 01adcaf](https://github.com/brajesh31-dev/brajesh31-dev/commit/01adcafb646e80d19c24409cf7d4252253c631a7): read-only tracked relative Markdown target check.
- [Audit expansion 3b9634f](https://github.com/brajesh31-dev/brajesh31-dev/commit/3b9634fe4a62dc3de746ea4c3a9979ea46f4aeac): all ten section suites, additional source triggers, documentation checks.
- [Successful Pages run 48414622981](https://github.com/brajesh31-dev/brajesh31-dev/actions/runs/48414622981), checkout 8bc9cc4, artifact 16339882723.
- [Successful Pages run 48414952279](https://github.com/brajesh31-dev/brajesh31-dev/actions/runs/48414952279), checkout 3b9634f, artifact 16340395820. Both jobs and live fingerprint verification passed. This resolves the observed earlier deployment failure in these executions; future availability is not guaranteed.
- [Expanded audit 48414952274](https://github.com/brajesh31-dev/brajesh31-dev/actions/runs/48414952274), checkout 3b9634f, inventory job 148700978249 passed. Both jobs completed successfully with no reported browser/route errors. The earlier run 48414623472 was superseded/cancelled.

## Inventory and test outcomes

| Gate | Observed evidence |
| --- | --- |
| Ownership and retired paths | Passed; no unclassified generated assets or literal consumers, no retired paths present |
| Manifest | 292 registered assets; zero invalid internal SVGs or missing generator/config references |
| README integration | 21 managed sections; 510 image references, 607 relative references, 414 unique local paths |
| Publisher fixtures | 5 passed, including per-file commit identity, no-op, invalid SVG, unknown paths and symlink rejection |
| Generator section unit tests | 77 passed in ten suites |
| Repeat generation | Passed on committed snapshot |
| Direct workflow action pins | 14 definitions checked; no unpinned direct actions |
| npm lockfile | 121 entries excluding root; no missing integrity values |
| Documentation | 290 documents, 3,109 relative inline link/image targets checked, zero missing |
| Website locked dependency installation, npm audit and build | Passed in current audit |
| All-page browser acceptance | 76/76 passed; zero failures, including page 10 journal deep links across all four configurations and additional recovery checks |
| Complementary local image/browser and exhaustive route checks | Passed; 160 route/profile combinations, no reported errors |
| Latest deployment and live fingerprint | Passed at tested revision |

The documentation check covers tracked relative Markdown inline destinations outside code, not arbitrary HTML, reference-style links, anchors or external URLs.

## Workflow operation

The latest observed completed runs for the independent publishers were successful: Snake 48392635692, public fallback 48379698321, Achievements 48350146281, Medium 48345336730, City 48327710733, 3D 48314749808, Koi 48297124048, Space Shooter 48253864478, Breakout 48250295840, Pacman/Minesweeper 48247594367, Skyline 48246680578. These are historical executions across different revisions, not a single-revision rerun of every producer. Header refresh 48414902466 subsequently completed successfully; its authorized generated updates advanced main. A subsequent Pages run 48415482685 passed both jobs including live fingerprint verification. Audit and Pages are recorded above.

## External references and public data

Both historical audit 48395675966 and fresh audit 48414952274 probed 297 external references: 288 successful, nine HTTP responses requiring separate review. Seven responses were 403 (portfolio root/contact, three Medium articles, Medium profile, X); Instagram returned 429 and LinkedIn returned 999. These were link responses, not image failures. These statuses do not establish that a page was deleted, and the root README must not be rewritten to conceal unverified destinations. Recheck in a normal visitor browser if possible.

Header status at R06 start and after the latest refresh: GitHub REST, PR search, GraphQL, npm registry and downloads current (last successful observation 2026-12-09T21:59:34Z (latest refresh)); WakaTime pending_setup (no recorded successful observation); GitHub-time aggregate not_configured; profile views live_badge. The public WakaTime link is not a credential. Configure WAKATIME_API_KEY privately in repository Actions secrets; do not paste a key in public documentation. GitHub-time requires approved endpoint, tracking start and credential; do not invent duration. No secret values were inspected or modified.

## Security, privacy and accessibility

A tracked-path inventory found no common credential-file names other than the empty environment example, and no tracked node_modules, dist or __pycache__ directories. This is filename screening only, not content/history secret scanning. The ruleset list was empty; direct branch protection details returned a permission error. Actual repository secret scope and branch protection remain unverified. Direct action pins and locked dependency audit do not prove transitive or upstream safety.

Scoped source inspection covered contact draft/clipboard behavior, simulated control terminal, public status refresh, named session-storage removal, shared static controls, search and recovery. User input is handled locally in those inspected paths; no independent penetration test or exhaustive injection review is claimed.

The browser acceptance suite covers four desktop/mobile color/motion configurations and targeted accessibility controls including keyboard practice and contrast calculator. Manual screen-reader, keyboard-only, zoom/reflow, contrast inventory and other browser-engine testing remain separate. The 7.38 MB Contribution City SVG is a performance-review item, not evidence of a broken page; its original producer owns it.

## Remaining release gates

- The expanded audit completed successfully at 3b9634f. Compare the chosen candidate to the tested source and data; the authorized refresh and documentation updates advanced main afterward.
- Verify actual provider configuration/permissions and explicitly accept or resolve unavailable optional metrics; do not claim current WakaTime/GitHub-time data.
- Review asset rights and privacy under [NOTICE](../NOTICE.md), including the root thoughtworks GIF and personal portrait. Unknown rights are not cleared by this verification.
- Verify repository security settings with maintainer access and review any dependency proposals. No automatic dependency merges authorized.
- Freeze the immutable release candidate and review archive contents, license, manifest, checksums and actual publication under [release policy](../RELEASE.md).

The [release programme](release-programme.md), [website testing](website/testing.md) and [workflow verification](workflows/verification.md) provide the canonical phase and operations references. No stable release has been published.
