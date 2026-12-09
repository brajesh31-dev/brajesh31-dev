# Output ownership and concurrent publication

The source of truth is [config/output-ownership.json](../../config/output-ownership.json). Independent contribution, achievement Metrics, journal and website public-data writers own explicit paths. Internal section generators publish their registered outputs, public records, controlled documentation and marked README regions, excluding independently owned output.

The [generated asset guide](../../../docs/assets/generated-assets.md) lists the actual ownership entries. The manifest is not a second ownership map. Pages deployment creates an artifact and does not commit generated dist output.

When ownership changes, identify all existing writers, consumers and validation; prevent competing writers and update machine-readable configuration and documentation together. Review concurrent changes against current main. Do not overwrite or force-push unrelated work. See [regeneration](regeneration.md), [publisher source](../../generators/utilities/publish-header.sh) and [release policy](../../../RELEASE.md).
