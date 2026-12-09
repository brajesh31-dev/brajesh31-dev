# Quick start

For the public profile, open https://github.com/brajesh31-dev. For the interactive companion, open https://brajesh31-dev.github.io/brajesh31-dev/. For source documentation start with [the master index](README.md). No installation is needed to browse the public project.

## Local website

```sh
git clone https://github.com/brajesh31-dev/brajesh31-dev.git
cd brajesh31-dev/world
npm ci
npm run dev
```

Use Node 22 as configured in CI and the checked-in lockfile. Vite prints the local address. To verify compilation run npm run build and then npm run preview. The base path is /brajesh31-dev/. The application is private in package metadata; this is local development, not npm publication.

## Find the correct source

For profile placement use [profile documentation](profile/README.md); for data use [data catalog](data/data-catalog.md); for graphics use [visualization catalog](visualizations/README.md). The [output ownership map](../profile-system/config/output-ownership.json) identifies the producer of independent generated files. Avoid editing the root README during the current documentation programme.

## Run a scoped check

From the repository root:

```sh
python3 -B profile-system/validation/checks/audit_asset_paths.py
python3 -B profile-system/validation/checks/validate_readme_integration.py
```

For complete tests follow the current audit workflow's isolated dependency setup. Cached generators may change README and output files, so run them only in a disposable checkout while the main README is protected. Do not run CI publication scripts as local preview commands.

## Next steps

Read [installation](installation.md), [development](development.md), [configuration](configuration.md) and [architecture](architecture.md). For contributions read [CONTRIBUTING.md](../CONTRIBUTING.md). Public snapshots can be viewed without credentials; do not add tokens to local source or client builds.
