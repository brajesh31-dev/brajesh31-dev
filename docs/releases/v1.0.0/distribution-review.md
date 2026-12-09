# v1.0.0 distribution and rights review

This is an explicit release-scope decision under [NOTICE.md](../../../NOTICE.md) and [RELEASE.md](../../../RELEASE.md). No third-party rights are transferred by the repository's MIT license.

| Material | Preparation decision |
| --- | --- |
| Original release notes, license and notice | Include in metadata evidence package |
| npm lock metadata and direct Actions pins | Include as dependency evidence, not bundled code |
| Source tree and automatic tag archives | Pending review of the exact candidate and redistribution rights |
| Compiled website / world/dist | Exclude from additional release attachments until rights review |
| Original portrait and personal photos | Exclude from metadata bundle; review consent and rights before separate redistribution |
| Root thoughtworks-gif_dribbble.gif | Provenance unresolved; exclude from metadata bundle; source archive review required |
| Generated SVG/GIF and upstream badge art | Exclude from metadata bundle; producer record is not a license |
| Technology icons/logos and external badges | Preserve existing notices; no standalone redistribution clearance |
| node_modules, local environments, caches, raw logs, tokens | Prohibited in metadata evidence package |

The package script uses a fixed input allowlist and writes outside the repository. It does not use git archive to package the repository, build a redistributable website, or include user photos, generated assets or provider responses. Manifest and checksum verification address integrity, not permission.

Before a stable tag is created, the maintainer must confirm that the tagged source itself can be publicly redistributed (GitHub automatically produces source archives), resolve unknown provenance or remove/restrict affected materials through reviewed source changes, and record any accepted limitations. Do not erase required upstream notices. The existing public Pages deployment and repository visibility do not establish all redistribution rights.
