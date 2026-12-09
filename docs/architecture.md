# Repository architecture — Brajesh31 Developer Profile Ecosystem

## 1. System boundary

The repository is both a public GitHub profile and a versioned generation/application system. Its presentation surfaces are the root README and the separately built Developer Universe website. The profile uses native Markdown, HTML, SVGs and external embeds. The website uses React, TypeScript and Vite, with hash-based application destinations and static HTML generated for project case studies and website information pages. No dedicated application API server or relational database is implemented by this repository.

A successful build is not a successful deployment, and a public observation is not a live provider health check. The architecture deliberately keeps these distinctions visible.

## 2. Layers and responsibilities

| Layer | Canonical path | Responsibility |
| --- | --- | --- |
| Identity and design | ../profile-system/config/ | Curated identity, integrations, layouts, themes, timing and output ownership |
| Input records | ../profile-system/data/ | Curated achievements, projects, registry and public observations |
| Collection | ../profile-system/generators/analytics/ | Public source collection and normalization |
| Rendering primitives | ../profile-system/generators/core/ and components/ | SVG construction, typography, gradients, motion, portrait and effects |
| Section composition | ../profile-system/generators/sections/ | Section-owned visual generation, public records and controlled README rendering |
| Local original graphics | ../assets/ and profile-system/resources/ | Original source artwork and cached resources; retain provenance |
| Generated artifacts | ../profile-system/generated/ | Committed section output and independently owned visualizations |
| Manifest | ../profile-system/ASSET_MANIFEST.json | Registered internal asset metadata |
| Publication | ../profile-system/generators/utilities/ and scripts/ | Scoped fast-forward commits |
| Website | ../world/ | React application, static HTML generation, data consumption and public fallback |
| Validation | ../profile-system/validation/ | Data, asset, integration, reproducibility and browser checks |
| Automation | ../.github/workflows/ | Scheduled and manual execution, validation and deployment |

## 3. Data and render flow

```text
Public providers / curated configuration
       |
       v
Bounded collectors -> source status + retained observations
       |
       v
Normalized public JSON -> section renderers -> SVG + public descriptions
       |                          |
       |                          v
       |                  manifest / validation
       |                          |
       +----> website build       +----> controlled README publication
                   |
                   v
              Pages artifact
```

The header snapshot has eight source records. Engineering evidence supplements release and workflow observations. The E07 repository inventory is shared by later language and insight views. The contribution universe derives daily observations from contribution data. Independent artwork workflows publish their own canonical paths instead of entering the internal section-generation loop. See [data architecture](data/data-architecture.md) and [output ownership](../profile-system/config/output-ownership.json).

## 4. Rendering and shared components

The standard-library XML builder loads UTF-8 JSON, constructs elements, serializes SVG and writes assets through a temporary file. Other section renderers may use their own card/canvas abstractions. Theme variants preserve the same meaning and source values while changing presentation. A manifest record is not a license certificate. The original assets and independent outputs are not all represented by the internal manifest.

The current profile has 21 managed PROFILE-SYSTEM regions, including nested E17.1; the journal has a nested BLOG-POST-LIST region. See [profile guides](profile/README.md). The main README is protected from manual edits in the current release programme. Existing authorized scheduled generators remain active.

## 5. Website data and routing

The website imports checked-in public records and original graphics. Its separate generated fallback is world/public/data/github-profile.json. Vite compiles the application and emits standalone project and information documents through world/flagship-pages.ts. The shared primary navigation is separate from supplementary destinations. Search and sitemap must reference the same registered destinations. The full website implementation will be documented in R05.

No private collection token belongs in a client bundle. Local simulations, browser session storage and public workflow refresh are separate from production network operations.

## 6. Publication ownership and concurrency

The machine-readable ownership map assigns independent contribution graphics, achievements and journal outputs to their producing workflows. The internal profile publisher runs ten section generators and their validation, stages scoped changes, and publishes fast-forward only. Its concurrent-update logic may replay validated commits over website-only changes; changes to generator inputs require regeneration. The journal publisher controls its own region and art. Pages deployment produces a hosting artifact rather than a committed dist directory.

Git author metadata reflects the authorized maintainer; the authenticated actor may be GitHub Actions. A successful commit is not proof of a successful deployment or of copyright ownership. Review [release policy](../RELEASE.md) and [security policy](../SECURITY.md).

## 7. Verification boundaries

Offline repeat generation tests determinism from one unchanged snapshot, not from changing live provider data. SVG validation, scope validation, asset checks and browser tests each establish different properties. External probes and continuous uptime are separate. Use the tested revision, exact commands and run outcomes before asserting a feature is verified. The current programme reserves full candidate verification for R06.

## 8. Further reading

- [Profile system architecture](../profile-system/ARCHITECTURE.md)
- [Installation](installation.md) and [development](development.md)
- [Configuration](configuration.md)
- [Asset management](assets/README.md)
- [Visualization catalog](visualizations/README.md)
- [Data catalog](data/README.md)
- [Release programme](release-programme.md)
