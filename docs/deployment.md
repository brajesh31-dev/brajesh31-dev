# Deployment and publishing

## Two separate presentation surfaces

The public username-matching repository renders its root README as the GitHub profile. The companion static React/Vite application is served at [Developer Universe](https://brajesh31-dev.github.io/brajesh31-dev/). A commit to main, generated file publication, website build and successful Pages deployment are different events. The root README is protected from manual documentation edits; authorized header and journal generators still operate.

## Active automation

All 14 workflows are described in the [workflow handbook](workflows/README.md). The [publication guide](workflows/publishing.md) explains canonical outputs, commit scope and concurrency. Independent graphics and fallback data are committed to main, not legacy output branches. The old productive-time and timestamp workflows are not part of the current inventory.

## Website deployment

The [Pages workflow](workflows/deploy-developer-universe.md) runs for its defined main path filters, manual dispatch and successful main completion of the twelve publishing workflows listed in YAML. It checks out main, fingerprints canonical inputs and skips an unchanged non-manual deployment if the deployed fingerprint is readable and equal. The actual build is:

```bash
cd world
npm ci
npm run build
```

CI records the fingerprint in world/dist/data/homepage-fingerprint.txt, validates the required archive inputs, and uploads the official Pages artifact in a separate build job. The dependent deploy job verifies artifact visibility, deploys via the official Pages action, and checks the fingerprint served by the live website. The archive is retained for one day. Repository Pages must be configured for GitHub Actions and the github-pages environment must allow the deployment. Actual settings are not proven by the YAML.

The built-in token's permissions are declared per workflow; Pages uses OIDC, not a separately configured deployment key. The [credentials guide](workflows/credentials.md) identifies all custom token names and provider-specific setup. The website consumes public data without needing those secrets.

## Manual execution and verification

Use the [Actions page](https://github.com/brajesh31-dev/brajesh31-dev/actions) with authorized access, select the correct workflow and main, then inspect actual checkout SHA, step results and changed output. An unchanged result can be a valid no-op. A workflow_run event with an unsuccessful upstream result skips the deploy job. An upload success is not equivalent to a deployment success. Independently check the live page and fingerprint. Built-in token writes generally do not trigger ordinary push workflows; all twelve publishing workflows are explicit upstream deploy triggers.

## Recovery and rollback

For an artifact deployment failure, inspect build, tar, artifact ID, visibility and deploy logs; review environment/permissions and artifact expiration. The recorded [failed run](https://github.com/brajesh31-dev/brajesh31-dev/actions/runs/48398155354) was followed by a workflow remediation and [successful deployment](https://github.com/brajesh31-dev/brajesh31-dev/actions/runs/48414622981) including live fingerprint verification. Verify any later candidate separately. Do not announce deployment success until verified. Restore a known-good revision via reviewed commits and a qualifying deployment; do not force-push shared main. For generated output, repair its producer or configuration before rerunning. See [troubleshooting](troubleshooting.md), [verification](workflows/verification.md) and [release programme](release-programme.md).
