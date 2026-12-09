# Frequently asked questions

## What does this repository contain?

The complete Brajesh31 Developer Profile Ecosystem includes the approved GitHub profile README, original and generated visuals, Python generators, curated records and public analytics, GitHub Actions automation, documentation and the 40-destination Developer Universe companion website. See [architecture](architecture.md) and [profile documentation](profile/README.md).

## Is Developer Universe a web application?

Yes. It is a React/TypeScript application built with Vite and deployed as static GitHub Pages content. It also generates standalone case-study and information documents. It does not implement a dedicated application server, production authentication backend or relational database. The public JSON records and local browser demonstrations should not be described as a remote write API. See [API](api.md) and [storage](database.md).

## Why is the main README protected?

The root README is the native GitHub profile presentation. The current documentation and release programme explicitly excludes manual edits to that file. Existing authorized generation and the independent journal refresh may still maintain their scoped markers. The profile guides document those markers rather than replacing the composition.

## Can I preview the project without installing anything?

The public profile and deployed website can be opened directly. A local Markdown/SVG viewer is enough to inspect checked-in content, although external image caching and GitHub-specific HTML rendering may differ. For a local website build, use Node and npm with the checked-in lockfile; for generator work, use Python and the dependencies specified by the audit. See [installation](installation.md) and [quick start](quick-start.md).

## How do I safely regenerate a visual?

Locate the owning producer in the [manifest](../profile-system/ASSET_MANIFEST.json) and [ownership map](../profile-system/config/output-ownership.json). Internal generators can also update data, documentation and controlled README regions, so reproduce cached generation in a disposable checkout. Independently owned outputs have their own workflows. Do not use the CI publisher as a local preview command. See [regeneration](../profile-system/documentation/maintenance/regeneration.md).

## Does every workflow create a commit?

No. Publication depends on changed output, validation, scope and the actual job outcome. A cancelled, skipped or failed job is not a successful refresh. Successful collection of one provider does not establish freshness for every other source. The Pages deployment produces a hosting artifact instead of committing the website dist directory.

## Which credentials are needed?

Viewing the public profile and local cached website does not require private provider credentials. Optional collection variables depend on the actual workflow. The names-only [.env.example](../.env.example) and [environment guide](environment-variables.md) identify current names, including the optional WakaTime key. Never place secrets in a client bundle or tracked configuration.

## Does the WakaTime profile prove all-time coding hours?

No. The public URL is https://wakatime.com/@Brajesh31. Authenticated measurements and the provider account identifier are distinct. A GitHub contribution or hourly commit count does not measure editor session duration. See [coding-time reference](data/coding-time.md).

## Why is a metric stale or an image unavailable?

Inspect exact source status, timestamps and scope. A retained observation may be displayed after a failed refresh. Remote badge or image availability is separate from local asset validation. Check capitalization, tracked path and producer. See [data freshness](data/data-freshness.md) and [asset inventory](assets/asset-inventory.md).

## Can I reuse artwork?

Review the exact source, applicable license, permission and required attribution. MIT does not automatically cover every third-party image, logo, portrait or generated asset. Unknown provenance requires further review before redistribution. See [NOTICE.md](../NOTICE.md) and [asset licensing](assets/asset-licensing.md).

## What has been verified?

Historical audit results apply only to their tested revision and configuration. Source inventory, structural validation, rendering, browser interaction and external availability establish different properties. The full release acceptance remains governed by [RELEASE.md](../RELEASE.md) and the [programme tracker](release-programme.md). No continuous uptime or independent certification is implied.

## How do I report a problem?

Use the appropriate issue form or maintainer contact and include reproducible, redacted evidence. For sensitive vulnerability reports follow [SECURITY.md](../SECURITY.md). See [SUPPORT.md](../SUPPORT.md) and [ACCESSIBILITY.md](../ACCESSIBILITY.md).
