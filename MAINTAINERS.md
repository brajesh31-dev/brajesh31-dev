# Maintainers and ownership

## Maintainer register

| Name | GitHub identity | Responsibility |
| --- | --- | --- |
| Brajesh Kumar | [@brajesh31-dev](https://github.com/brajesh31-dev) | Repository maintenance, profile identity, design approval, automation and release decisions |

This register records the current documented maintainer. It does not assert that every dependency, contributed file or linked project was authored by the maintainer. See [AUTHORS.md](AUTHORS.md) and [NOTICE.md](NOTICE.md). Repository permissions and branch protection are controlled through GitHub settings, not granted by a Markdown file.

## Ownership by subsystem

| Subsystem | Canonical responsibility |
| --- | --- |
| Root README | Preserve approved composition; existing managed producers own their marked regions |
| profile-system/config/ | Identity, layouts, themes, animations, integration settings and output ownership |
| profile-system/data/ | Public and normalized records with provenance |
| profile-system/generators/ | Collection, rendering, shared components and safe publication |
| profile-system/generated/ | Generated files maintained by their registered producer |
| assets/ and resources/ | Original visual sources, provenance and redistribution boundaries |
| world/ | React application, static pages, shared navigation and build |
| .github/workflows/ | Scheduled execution, validation, publication and Pages deployment |
| docs/ and profile-system/documentation/ | Repository and subsystem documentation |
| Release artifacts | Selected revision, manifest, validation evidence, rights and checksums |

The precise output map lives in profile-system/config/output-ownership.json. Do not edit a generated path manually to solve a recurring producer issue.

## Routine responsibilities

Inspect failed or stale refreshes, validate public source scope, review changes to dependencies and permissions, preserve artwork, keep route and documentation links correct, and distinguish historical test results from current-revision evidence. Review both visual themes and reduced-motion behavior when changing graphics. Test changes affecting browser storage or external requests against the privacy notice.

When publishing generated changes, preserve concurrent edits, validate output scope and use fast-forward integration. Do not suppress a failed check or rewrite history to make a workflow appear successful. Store secrets in repository settings or appropriate local environment, not source or documentation.

## Release responsibility

Select the release revision, check that the proposed tag is unused, verify acceptance evidence and applicable licenses, inspect the intended public artifacts, and confirm the uploaded files. Maintain accurate release notes and record known limitations. Do not publish a stable release from incomplete validation or treat a queued run as passed.

## Contact and escalation

Use the public GitHub profile and [Contact & Collaboration](https://brajesh31-dev.github.io/brajesh31-dev/#contact-collaboration) for ordinary questions. Security and conduct reports should use the private routes in the corresponding policies. No guaranteed support timetable is implied.

## Changes in responsibility

If ownership changes, review CODEOWNERS, workflow permissions, credential rotation, output-ownership records and release authority together. Do not merely replace a name across generated files. Preserve attribution and documented historical authorship. [GOVERNANCE.md](GOVERNANCE.md) describes the decision process.
