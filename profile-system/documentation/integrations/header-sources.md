# Profile header data integrations

## Snapshot and workflow

The E03 refresh extends the existing Python SVG builder and shared motion and gradient components. Existing workflows stay in place. Developer Universe's public data is a useful reference for repository scope, but its contract lacks `pushed_at`, account creation date and fields needed for the new metrics. The header uses paginated REST without per-repository language requests, and it does not modify or rerun that pipeline. The productive-time SVG is a commit-distribution card, so it cannot measure time spent on GitHub.

The version 1 snapshot stores bounded public aggregates and 90 daily npm counts. Each provider records source, status, error category, attempt time and successful collection time. Failed attempts retain the last verified observation. Documentation and display scopes distinguish counts, seconds and time windows. The [schema](../../validation/schemas/header-snapshot.schema.json) documents the envelope. Source adapters validate identities, data shapes and coverage before publishing. Private GitHub repository names and WakaTime activity detail are excluded.

[Update profile header](https://github.com/brajesh31-dev/brajesh31-dev/actions/workflows/update-profile-header.yml) runs at minute 17 every six hours UTC (05:47, 11:47, 17:47 and 23:47 IST), on manual dispatch, and for profile source changes. The shared `profile-generated-writers` group serializes it with participating writers. It validates before committing, publishes one commit per changed file in a single fast-forward push, regenerates if an independent writer advances `main`, and skips unchanged files. GitHub token pushes and trigger path filters prevent recursion. Credentials stay in the runner environment, and the collector caps requests, rejects redirects and logs only controlled status categories.

The corrected header refresh also publishes synchronized [public JSON and Markdown](../seo/README.md), full dashboards, and individual metric and repository cards. All graphical semantics and alt descriptions use the same normalization step.

## GitHub and profile views

REST reads public followers, the owned public repository count, stars on owned non-forks and account creation. The current account was created on **2025-01-27**. A historical search result surfaced an old profile, but the previous account endpoint returned 404 and no original creation date or nonoverlapping visitor baseline was verified. The active account and all scheduled GitHub queries use `brajesh31-dev`.

Pull requests are authored public PRs in the trailing 365 UTC calendar days using GitHub's search total. Contributions use the same date range from GitHub's GraphQL contribution calendar. Responses reporting restricted contributions are withheld. The collector tries the built-in Actions token first unless an optional public-read token is configured. Recently updated projects are sorted by `pushed_at`, excluding the profile repository, archived, disabled, private, forked and empty or undescribed repositories.

Komarev stays a live image. It counts badge requests subject to provider and GitHub caching and does not measure unique people. The refresh never requests the counter programmatically. The current account's existing counter continues without a historical offset or merged estimate. The legacy anime counter remains outside this header. [Komarev implementation](https://github.com/antonkomarev/github-profile-views-counter)

## WakaTime and GitHub Time

The existing WakaTime profile ID is `d55f1647-8848-4cc5-accd-7347e1a3d7b8`, with tracking shown since **2025-09-09**. The official badge returned an SVG and is used until matching authenticated all-time data is available. The collector verifies the API key's account ID and reads `all_time_since_today`. It floors accumulated seconds to hours and remaining minutes. It does not substitute recent editor summaries. [WakaTime API](https://wakatime.com/developers#all_time_since_today)

GitHub Time uses an optional authenticated HTTPS aggregate endpoint. An ActivityWatch desktop watcher, browser extension and AFK watcher can track active browser use. Configure the reporting side to count foreground `github.com` events intersected with the device's non-AFK intervals, deduplicate overlaps and mix in no editor buckets. Only the aggregate endpoint is queried by Actions. Keep the ActivityWatch server and raw URLs local and expose just an aggregate adapter. Idle handling follows the explicit AFK watcher threshold, and time before installation, across untracked devices, or in unsupported browsers is absent. [ActivityWatch data queries](https://docs.activitywatch.net/en/latest/examples/querying-data.html)

Configure `endpoint` and actual `trackingStart` in `config/integrations/github-time.json`. The endpoint must authenticate a read-only Bearer token and return `{"domain":"github.com","from":"YYYY-MM-DD","through":"YYYY-MM-DD","seconds":0}` with actual cumulative seconds. When absent, the card shows **Tracking not configured**.

## npm and local evidence

`vfx-ui-anime` matched the registry maintainer identity and package repository metadata. Public npm registry metadata provided one verified package. The neat candidate names for MechMotion, GrainMotion, PinMotion and PRISMORA returned 404 at their unscoped names. A different scoped publication would require separate provenance. The collector validates package ownership on each refresh, deduplicates configured names and requires complete daily coverage before aggregating the last 7, 30 and 90 complete UTC days. The header uses 30 days. [Verified npm metadata](https://registry.npmjs.org/vfx-ui-anime/latest) · [npm downloads API](https://github.com/npm/registry/blob/master/docs/download-counts.md)

Achievement records contain eight supplied events, six awards, three wins or track wins, two first runner-up awards, one third prize and two participation records. They are attributed to developer-supplied records. The UNSW source establishes nine attack categories plus normal traffic. It provides no evidence for this project's configuration or performance. Production reference numbers, certifications and other authors' results are excluded. [UNSW-NB15 dataset](https://research.unsw.edu.au/projects/unsw-nb15-dataset)

## Credentials

Open [Actions repository secrets](https://github.com/brajesh31-dev/brajesh31-dev/settings/secrets/actions), choose **New repository secret**, enter the exact name below, paste the credential and save it. Then run **Update profile header** from `main`.

| Secret | When needed | Scope |
| --- | --- | --- |
| `GITHUB_TOKEN` | Provided by Actions | Repository contents write for publication. No manual secret setup. |
| `PROFILE_GITHUB_READ_TOKEN` | If public contribution GraphQL is inaccessible to the built-in token | Fine-grained GitHub token with public read access and no private repository access. Used only for the GraphQL query. |
| `WAKATIME_API_KEY` | Optional native all-time WakaTime value | API key for the existing account from [WakaTime API settings](https://wakatime.com/settings/api-key). The official badge remains available without it. |
| `GITHUB_TIME_API_TOKEN` | Optional tracked GitHub Time | Read-only token for the configured aggregate reporting endpoint. |

No npm credential is needed. Existing summary, metrics and publishing credentials remain independent.
