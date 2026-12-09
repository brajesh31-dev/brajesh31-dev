# GitHub account statistics

## 1. Scope and meaning

The profile header consumes account and activity aggregates from GitHub REST, PR search and GraphQL. The configured GitHub period is 365 days with profile repository excluded in that integration's configured scope and includeForks false. Followers, stars, public repository counts and contributions are different units. The standalone website fallback contains login, publicRepos, followers and following.

This guide concerns the complete repository data architecture, not only the website. The main README remains protected during the documentation programme.

## 2. Canonical implementation

| Source path | Responsibility |
| --- | --- |
| [profile-system/config/integrations/github.json](../../profile-system/config/integrations/github.json) | Configuration and scope |
| [profile-system/data/analytics/status/header-snapshot.json](../../profile-system/data/analytics/status/header-snapshot.json) | Public record, curated input or source observation |
| [profile-system/data/public/github-statistics.json](../../profile-system/data/public/github-statistics.json) | Public record, curated input or source observation |
| [world/public/data/github-profile.json](../../world/public/data/github-profile.json) | Public record, curated input or source observation |

## 3. Contract and change procedure

Inspect the actual JSON field shape and consuming source before changing any data. Identify whether a record is curated, collected or derived, and which producer owns it. Preserve original field types, units, identifier stability and null behavior. Record the exact revision and source observation time; update producer and consumers together rather than manually editing unrelated generated artifacts. Run cached generation only in a disposable checkout; generation may alter controlled README regions. For live collection review credentials, bounded requests and privacy first.

## 4. Acceptance criteria

Review account identity, each aggregate's actual inclusion rules, observation date and source. Do not treat all collectors as having identical scopes.

Compare against the actual source data, run the relevant existing validation and report the tested revision. The data catalog is an inventory, not a claim that every value has been independently verified. External-provider availability may differ from the committed snapshot.

## 5. Related references

See [data index](README.md), [data catalog](data-catalog.md), [data dictionary](data-dictionary.md), [privacy](../../PRIVACY.md), [security](../../SECURITY.md) and [profile documentation](../profile/README.md). Detailed provider and workflow operation belongs to R04; release acceptance belongs to R06.
