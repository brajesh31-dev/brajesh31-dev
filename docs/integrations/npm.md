# npm registry and downloads

The public profile combines personal packages maintained by `brajesh31` and
public releases from the `@brajesh31-dev` organization after inspecting npm registry metadata.
The [registry configuration](../../profile-system/data/packages/registry.json)
pins the personal reference and defines the maintainer and allowed scope. The
[header collector](../../profile-system/generators/analytics/header_sources.py)
deduplicates names and checks exact package name, maintainer, and scope against
npm registry records. Additional unscoped packages must also point to one of the
developer’s GitHub accounts. A package with only the `0.0.0-stage` placeholder has
no public release and is not counted.

The npm downloads API provides 7-, 30-, and 90-day windows ending yesterday
(30 days primary). Totals combine every eligible package in the same validated
inventory. Days before a package’s first public release do not contribute.
Each eligible day must be present exactly once; unavailable series are not
treated as zero. Scoped histories are requested one package at a time, with
paced requests and a bounded retry delay for rate-limit responses. These are download events, not unique users or installed copies.

See [Engineering Impact](../../profile-system/documentation/seo/engineering-impact.md#published-packages)
for the verified personal and organization package list. This collection uses
public endpoints only and does not use publishing credentials.
