# Research Publication Library

Part of the [profile documentation index](README.md). Maintainer: Brajesh Kumar. This is a reader-oriented reference for the actual approved GitHub profile, separate from the companion website.

## 1. Purpose and presentation

The README presents five supplied publication covers, the original header and archive. Topics are ML/cloud/DevOps, intelligent delivery pipelines, multimedia IoMT security, solar energy forecasting and inorganic reaction prediction. The README explicitly identifies these as supplied references with authorship and bibliographic details not independently verified.

## 2. Scope and maintenance boundary

The observed managed region is `PUBLICATION-LIBRARY-E14.2` in the root profile. The [main README](../../README.md) remains protected from manual modification in the current programme. Existing authorized scheduled producers remain enabled; a documentation change does not authorize an unrelated content rewrite.

## 3. Implementation and data flow

The website knowledge-data.ts contains the five titles and subject areas. publication-data.ts associates the existing covers with reading metadata for the separate interactive library. The README remains display-only and does not load clinical data, bibliographic APIs or research models. The website reading list is local session storage, not a publication database.

| Source | Role |
| --- | --- |
| [`world/src/knowledge-data.ts`](../../world/src/knowledge-data.ts) | Source / integration |
| [`world/src/publication-data.ts`](../../world/src/publication-data.ts) | Source / integration |
| [`world/src/ElectricPublications.tsx`](../../world/src/ElectricPublications.tsx) | Companion page implementation |
| [`world/src/ElectricKnowledge.tsx`](../../world/src/ElectricKnowledge.tsx) | Companion page implementation |
| [`world/src/navigation.ts`](../../world/src/navigation.ts) | Source / integration |

## 4. Observed original local assets

- [`assets/publication-library/header.svg`](../../assets/publication-library/header.svg)
- [`assets/publication-library/volume-1.svg`](../../assets/publication-library/volume-1.svg)
- [`assets/publication-library/volume-2.svg`](../../assets/publication-library/volume-2.svg)
- [`assets/publication-library/volume-3.svg`](../../assets/publication-library/volume-3.svg)
- [`assets/publication-library/volume-4.svg`](../../assets/publication-library/volume-4.svg)
- [`assets/publication-library/volume-5.svg`](../../assets/publication-library/volume-5.svg)
- [`assets/publication-library/archive.svg`](../../assets/publication-library/archive.svg)

The paths are taken from the inspected README and checked against the repository tree. External graphics are separate dependencies; a local path is not proof of redistribution permission. See [asset manifest](../../profile-system/ASSET_MANIFEST.json), [output ownership](../../profile-system/config/output-ownership.json) and [NOTICE.md](../../NOTICE.md).

## 5. Review and acceptance

Verify all five covers and the header/archive paths, title mapping, original supplied metadata boundaries, legacy journal deep links and the standalone reading viewer. Test keyboard dismissal and focus restoration in the website without altering the README.

When changing a source, review its canonical inputs and preserve all unrelated approved artwork. Verify actual path references and rendered behavior; test the companion website independently when it reuses the source. Use the relevant audit workflow and record the tested revision, exact check and outcome. Do not substitute a historic passing result for current evidence.

## 6. Limitations

Do not infer authorship, DOI, citation count, indexing, peer review or publication acceptance from a supplied cover. The visual is not a downloadable paper archive. Review [privacy](../../PRIVACY.md), [accessibility](../../ACCESSIBILITY.md) and [contribution requirements](../../CONTRIBUTING.md) before changing the presentation or provider behavior.

## 7. Further source references

- [`assets/publication-library/`](../../assets/publication-library/)
