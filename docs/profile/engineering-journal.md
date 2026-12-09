# Engineering Journal

Part of the [profile documentation index](README.md). Maintainer: Brajesh Kumar. This is a reader-oriented reference for the actual approved GitHub profile, separate from the companion website.

## 1. Purpose and presentation

The Engineering Journal presents the original local header and three article cards linked to the Medium feed. The nested BLOG-POST-LIST region is updated by the hourly journal workflow. At the inspected checkpoint, the articles concerned MCP, API/email separation and Uber's scheduling approach; these titles are observations, not permanent article slots.

## 2. Scope and maintenance boundary

The observed managed region is `ENGINEERING-JOURNAL-E14` in the root profile. The [main README](../../README.md) remains protected from manual modification in the current programme. Existing authorized scheduled producers remain enabled; a documentation change does not authorize an unrelated content rewrite.

## 3. Implementation and data flow

The blog-post-workflow.yml runs at minute 0 each hour, manually, or on its own main-branch source changes. Node 22 runs profile-system/scripts/refresh-journal.mjs. The publishing script commits changed journal SVGs and the permitted README region. The website knowledge-data.ts reads the exact same marker block, decodes HTML entities and accepts HTTPS Medium hosts for article links. Its categories are derived from titles, not independently assigned publication metadata.

| Source | Role |
| --- | --- |
| [`profile-system/scripts/refresh-journal.mjs`](../../profile-system/scripts/refresh-journal.mjs) | Refresh or publishing implementation |
| [`scripts/publish-profile-files.sh`](../../scripts/publish-profile-files.sh) | Source / integration |
| [`.github/workflows/blog-post-workflow.yml`](../../.github/workflows/blog-post-workflow.yml) | Workflow definition |
| [`world/src/knowledge-data.ts`](../../world/src/knowledge-data.ts) | Source / integration |
| [`world/src/ElectricKnowledge.tsx`](../../world/src/ElectricKnowledge.tsx) | Companion page implementation |

## 4. Observed original local assets

- [`assets/engineering-journal/header.svg`](../../assets/engineering-journal/header.svg)
- [`profile-system/generated/engineering-journal/article-1.svg`](../../profile-system/generated/engineering-journal/article-1.svg)
- [`profile-system/generated/engineering-journal/article-2.svg`](../../profile-system/generated/engineering-journal/article-2.svg)
- [`profile-system/generated/engineering-journal/article-3.svg`](../../profile-system/generated/engineering-journal/article-3.svg)

The paths are taken from the inspected README and checked against the repository tree. External graphics are separate dependencies; a local path is not proof of redistribution permission. See [asset manifest](../../profile-system/ASSET_MANIFEST.json), [output ownership](../../profile-system/config/output-ownership.json) and [NOTICE.md](../../NOTICE.md).

## 5. Review and acceptance

Verify the three actual article paths, marker boundaries, article ordering, valid Medium links, alternate text and website parsing. Confirm a provider failure does not authorize an unrelated README rewrite.

When changing a source, review its canonical inputs and preserve all unrelated approved artwork. Verify actual path references and rendered behavior; test the companion website independently when it reuses the source. Use the relevant audit workflow and record the tested revision, exact check and outcome. Do not substitute a historic passing result for current evidence.

## 6. Limitations

The external feed can change or become unavailable. Article display is not evidence of peer-reviewed publication or independent verification of claims. Review [privacy](../../PRIVACY.md), [accessibility](../../ACCESSIBILITY.md) and [contribution requirements](../../CONTRIBUTING.md) before changing the presentation or provider behavior.

## 7. Further source references

- [`profile-system/generated/engineering-journal/`](../../profile-system/generated/engineering-journal/)
- [`assets/engineering-journal/`](../../assets/engineering-journal/)
