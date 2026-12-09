# Safe asset cleanup

Do not remove a file merely because it is absent from the internal manifest. Independent artwork, original images, cached resources and website-specific assets have distinct ownership. This documentation programme leaves approved artwork and the main README unchanged.

## Candidate review

1. Identify the exact path and provenance.
2. Search README references, website imports, links, generator/configuration inputs, manifest, records, docs and workflow outputs.
3. Confirm whether the file is active, historical, a source resource or a generated derivative.
4. Validate removal in a disposable checkout and inspect actual rendering.
5. Obtain approval, document the reason and update affected references.
6. Run relevant build, asset paths and regression checks.

## Recovery

Do not rewrite shared history to remove obsolete files. Deleted material may remain in prior revisions. Credential exposure requires separate incident handling. Never run the CI publisher's reset command against a working checkout. See [generated assets](generated-assets.md), [provenance](asset-provenance.md) and [security](../../SECURITY.md).
