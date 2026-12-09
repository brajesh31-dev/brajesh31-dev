# Developer Universe

The website is the static React/Vite companion to Brajesh Kumar's GitHub profile. The [complete website handbook](website/README.md) documents all 40 numbered pages, exact routes, canonical anchors, source dependencies, interactive controls and page-specific acceptance requirements. It distinguishes 10 main pages, 12 supplementary views, 10 case studies and eight website-information pages.

## Development

```sh
cd world
npm ci
npm run dev
# Production validation:
npm run build
npm run preview
```

The Vite base is /brajesh31-dev/. The production build emits the React application and static case study, information, archive and recovery documents. See [architecture](website/architecture.md), [navigation and design](website/navigation-design.md), [data and assets](website/data-assets.md), [testing](website/testing.md) and [maintenance](website/maintenance.md).

## Deployment and evidence

The [Pages workflow](workflows/deploy-developer-universe.md) builds world/dist and deploys its artifact. It uses defined path triggers, manual dispatch and successful completion of the twelve publishing workflows, with input fingerprinting and a separate deploy job. The website does not require provider secrets in the browser. Repository Pages and environment settings must permit deployment. See [deployment guide](deployment.md) for actual operational instructions.

Public site: https://brajesh31-dev.github.io/brajesh31-dev/

The 40-page inventory is source evidence, not a claim of live availability or fresh browser acceptance. The earlier artifact lookup failure was remediated and the new workflow passed deployment plus live fingerprint verification in run 48414622981. Later candidate revisions require their own evidence. See [release programme](release-programme.md). The root README and original design remain unchanged by this documentation phase.
