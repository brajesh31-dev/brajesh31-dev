# Asset naming and paths

The canonical generated hierarchy uses section and visual directories, with dark/light subdirectories where variants exist. Legacy original filenames may contain spaces, capitalization, parentheses or historical spelling. Preserve them unless a coordinated migration is approved.

## New files and link handling

Use lowercase kebab case for new section directories and consistent filenames for paired variants. Register internal output through the producer. Independent outputs follow the ownership map. GitHub paths are case-sensitive. Percent-encode spaces and literal parentheses in Markdown destinations without changing the underlying filename. Native HTML and Vite import paths have their own syntax. Do not duplicate a file to bypass a broken link.

## Migration and verification

Search README, configuration, data, generators, templates, website source, docs and workflows before migrating. Review output ownership and manifest, update affected consumers and validate rendering in a disposable checkout. Preserve the protected main README during this programme. See [inventory](asset-inventory.md), [manifest](asset-manifest.md) and [cleanup](asset-cleanup.md).
