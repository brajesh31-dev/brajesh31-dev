# Dependencies and reproducibility

## Website

The actual declared package is private, version 1.0.0, under world/package.json. It declares React, React DOM, TypeScript, Vite, the Vite React plugin and React/DOM/Node type packages. The lockfile defines resolved versions. Run npm ci rather than updating dependencies during a reproducibility check. The audit runs npm audit --audit-level=high; a passing result is not complete supply-chain assurance.

## Generator and test tools

The low-level SVG builder uses Python's standard library. Avatar/image work uses Pillow where configured; the current audit installs Pillow==13.0.0 into a temporary target and sets PYTHONPATH. Browser tooling is installed separately from the website with Playwright 1.65.2 and Chromium. Node 22 is configured by the workflow. Follow the checked-in YAML for exact setup rather than relying on undocumented global packages.

## Remote services and upstream generators

Profile embeds, badge providers, public APIs and independently generated contribution visuals have their own runtime and licensing dependencies. Review each workflow's actual uses references, permissions and output paths. No single asset manifest enumerates all software dependencies. The manifest's external_runtime_dependencies field applies to individual registered visuals, not the whole repository.

## Update procedure

Review proposed Dependabot changes, compare lockfile and workflow references, inspect breaking changes and applicable licenses, rebuild and rerun relevant tests. Do not automatically merge changes based only on a bot proposal. A release SBOM should be generated from actual resolved dependency evidence and reviewed for coverage; no SBOM is asserted by this guide.

See [security](../SECURITY.md), [technology stack](technology-stack.md) and [release policy](../RELEASE.md).
