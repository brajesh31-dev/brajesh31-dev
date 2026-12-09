# Data dictionary and semantic contracts

The dictionary is split into three structural volumes covering all 35 inspected JSON files. Each table shows the observed top-level field, type and nested keys or array length. A sample field type or count is not an exhaustive formal schema.

- [Curated inputs and first public records](data-dictionary-inputs.md) — 15 files.
- [Identity, engineering and analytics](data-dictionary-public.md) — 15 files.
- [Repository, research and website fallback](data-dictionary-repositories.md) — 5 files.
- [Complete data catalog](data-catalog.md).
- [Formal schema and validation](data-schemas.md).

## Shared semantics

| Field or field family | Interpretation |
| --- | --- |
| version / schemaVersion | Format-specific revision identifier; not a universal release number |
| source | Named producer/provider or documented source |
| status / verificationStatus | Actual observation or verification state; inspect the record's allowed vocabulary |
| lastAttemptedAt | Most recent recorded attempt, not necessarily successful |
| lastSuccessfulAt / lastSuccessfulRefresh | Recorded successful observation time |
| generatedAt | Output creation time; does not prove all underlying records are fresh |
| cached / inventoryCached | Retained source inventory state |
| errorCategory | Sanitized failure classification, not raw authenticated provider response |
| from / to / measurementPeriod | Scope of observed data; inspect inclusive bounds and units in source |
| value / displayValue / unit | Underlying observation, presentation and measurement unit |
| evidenceUrl | Supporting destination, not proof of independent validation |
| repositories / eligibleRepositoryCount | Inventory and filtered scope; presentation limits are separate |
| languages / totalBytes | Repository language bytes and totals; do not interpret as coding hours |
| primaryLanguages | Repository primary-language counts, a different denominator |
| daily / weekly / activeDays | Calendar observations and groupings, not a measure of hours worked |

## Use and evolution

For each proposed field change identify the owning collector or curated source, consumer, allowed type, units, missing state, version and migration. Validate the actual header snapshot schema where applicable. Other datasets rely on producer code and scoped tests; do not infer a formal schema from this inventory.

All values shown in the repository may evolve through authorized collection. No credential values, raw private activity or independent performance claims are added by these structural tables. See [freshness](data-freshness.md), [provenance](data-provenance.md) and [metric limitations](metric-limitations.md).
