# Website architecture and build

## Runtime boundaries

The [package definition](../../world/package.json) declares a private React 19 / TypeScript / Vite 6 app. Use the committed [lockfile](../../world/package-lock.json) for actual dependency resolution. [main.tsx](../../world/src/main.tsx) mounts App in StrictMode and imports global styles. [App.tsx](../../world/src/App.tsx) resolves window.location.hash through navigation.ts and renders a shared SiteHeader plus one Electric view. It listens for hash changes, schedules anchor scrolling via requestAnimationFrame, and maintains theme, appearance and paused state. No backend or server-side React runtime is required.

The [Vite config](../../world/vite.config.ts) sets base /brajesh31-dev/ and combines the React plugin with [flagshipPages](../../world/flagship-pages.ts). The plugin emits static case studies from the public project catalog and case templates, supporting collection/archive pages, four static information documents, 404.html, XML sitemap, JSON and case assets. React navigation and the static document shell are two implementations of the same navigation contract, not two separate sites.

## Build and output

```sh
cd world
npm ci
npm run build
npm run preview
```

The build runs tsc -b then vite build; output is world/dist. npm run dev serves local development. The production static HTML emission and copied assets must be verified in a production build rather than assuming the dev server serves all generated routes. Use the Vite base path when testing links. The Pages workflow fingerprints selected inputs, uploads the official artifact from a build job, deploys in a dependent least-privilege-separated job and checks the live fingerprint; see [deployment workflow](../workflows/deploy-developer-universe.md).

## Source layers

| Layer | Canonical source |
| --- | --- |
| View dispatch | [App.tsx](../../world/src/App.tsx) |
| Navigation and anchors | [navigation.ts](../../world/src/navigation.ts) |
| React header/search | [SiteHeader.tsx](../../world/src/SiteHeader.tsx) |
| Static generator and shell | [flagship-pages.ts](../../world/flagship-pages.ts) |
| Numbering | [sitemap.ts](../../world/site-information/sitemap.ts) |
| Static case interactions | [electric-case.js](../../world/project-case-studies/electric-case.js) |
| Public project records | [flagship-projects.json](../../profile-system/data/public/flagship-projects.json) |

The [page directory](README.md) lists specific implementation files and anchors. The repository remains static-first; project case-study simulations do not run the featured systems. Build-time and public data sources are described separately in [data and assets](data-assets.md).
