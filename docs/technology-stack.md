# Technology stack

The repository combines a native GitHub profile, Python-based generation and a React/Vite companion. The profile's Technical Expertise exhibit is a curated technology inventory, not the dependency list of this repository.

| Layer | Actual technology |
| --- | --- |
| Profile | Markdown, native HTML, SVG, GIF, external badges |
| Generation | Python, standard library XML/JSON, Pillow where configured |
| Visualization | SVG elements, CSS animations, SMIL in registered assets |
| Website | React 19, TypeScript 5.7-compatible configuration, Vite 6 |
| Build | npm, package-lock.json, tsc -b and vite build |
| Automation | GitHub Actions, Bash, Git, Python and Node |
| Browser tests | Playwright 1.65.2 and Chromium in current CI |
| Data | JSON, Git versioning and browser session storage |
| Hosting | GitHub profile renderer and GitHub Pages |

The versions in package.json are ranges, not exact resolved dependencies. Use the lockfile for the actual installed versions and the workflow references for runner tooling. The CI uses Node 22 and Pillow 13.0.0. A dependency's presence does not mean all of its features are used.

## Architectural boundaries

The native profile does not run React or an arbitrary terminal. Website interactive demonstrations use local application state. Original SVGs and external embeds have separate rights and runtime dependencies. Python generation runs outside the browser; its credentials must not be exposed to the client. There is no dedicated backend database or server API.

## Maintenance

For changes review lockfile, build, dependency audit, provider licensing, actual consumers and relevant tests. Do not install an unrelated technology merely because it is listed in the expertise exhibit. See [installation](installation.md), [dependencies](dependencies.md), [architecture](architecture.md) and [notices](../NOTICE.md).
