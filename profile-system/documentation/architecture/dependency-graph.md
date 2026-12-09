# Dependency graph and consumers

The system shares observations rather than collecting a separate copy for every chart. The following is a conceptual dependency map based on the inspected collectors, generator order and public records. Consult each source module for exact dependencies.

```text
header_sources -> header-snapshot -> header cards + about
header-snapshot -> engineering_evidence -> engineering-snapshot
curated project definitions -> flagship_links -> flagship public records
project_universe collector -> project-universe.json
project-universe + calendar -> coding_activity
project-universe -> language_analytics
inventory + header + engineering + supplemental signals -> github_insights
github-insights -> contribution-universe
curated achievement / original badge inputs -> achievement gallery
public records + tracked artwork -> README and website consumers
```

The journal feed has an independent writer and the website parses its nested README marker. Independently generated contribution art has a separate output map. The website fallback is collected by its own Node script; do not conflate it with the full E07 inventory.

## Maintenance implications

If a shared collector changes, inspect all consumers of its public records and cached status. Preserve field types and missing-value semantics. If a visual changes without data change, review its registered output and avoid unrelated data collection. Check actual import paths and test the downstream website if it consumes the altered record. See [data catalog](../../../docs/data/data-catalog.md) and [component registry](component-registry.md).
