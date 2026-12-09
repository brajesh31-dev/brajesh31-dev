# Notices, asset provenance and distribution boundaries

This notice supplements [LICENSE](LICENSE). It does not expand the MIT grant, transfer copyright or grant trademark, publicity or privacy rights. Brajesh Kumar maintains the original repository work described in the license.

## 1. Material categories

| Category | Distribution treatment |
| --- | --- |
| Original software, text and configuration within the LICENSE scope | Follow the MIT permission and notice conditions |
| Third-party code and Actions | Retain applicable upstream licenses and notices |
| Original or externally sourced artwork | Review the specific provenance and rights record |
| Technology logos and trademarks | Respect the relevant owner's terms; no endorsement implied |
| External badges, feeds and linked services | Provider terms and availability apply |
| Public data and generated visualizations | Review data rights, source scope and generator license |
| Personal photographs or identity material | Review copyright, privacy and publicity rights separately |
| Unknown-provenance material | Do not include in separately prepared redistributable bundles without permission |

## 2. Specific repository boundaries

The tracked assets/ directory includes badges, logos, images and animations with heterogeneous provenance. The root thoughtworks-gif_dribbble.gif file is an image asset; its filename and repository inclusion do not establish its origin or permission for redistribution. Preserve that uncertainty rather than inventing a license.

Current contribution outputs are stored under profile-system/generated/contribution-universe/. Their exact producer and output paths are recorded in profile-system/config/output-ownership.json. Older documentation may refer to retired output/ and profile-3d-contrib/ directories; those historical names do not redefine current ownership.

The original profile and website portrait is personal material. The existence of a public copy does not authorize unrelated reuse. Generated SVGs may incorporate upstream geometry, icons, fonts or provider data. Consult their manifest and source before distribution.

## 3. Manifest and evidence

Use profile-system/ASSET_MANIFEST.json and the owning workflow or generator as starting points for provenance. A manifest's generator record describes how output was produced; it does not automatically establish third-party reuse rights. Review individual assets and retain upstream notices where required.

A useful provenance entry records the exact repository path, original source or creator, license or permission reference, any changes, generator and data dependencies, attribution requirement and redistribution decision. If unknown, mark unknown.

## 4. Release requirements

Build release bundles from a reviewed immutable revision. Include applicable licenses and notices; list omitted files or classes when rights or privacy are uncertain. Do not package secrets, private evidence, personal material without appropriate permission, or unverified external artwork merely because it is present in the working tree.

GitHub's automatic tag archives reproduce repository source at the tagged revision. Their existence is not an additional license grant. Assess whether the selected revision itself is appropriate to release before creating a public tag.

Separate website binaries, generated asset archives and documentation bundles require their own review. Checksums establish byte integrity, not licensing clearance.

## 5. Reporting a concern

Report a provenance, copyright or attribution concern using the maintainer contact options or a non-sensitive issue. Identify the path and supporting rights information. The maintainer should review the evidence and correct, restrict or remove material when appropriate. Do not replace legitimate attribution with a generic project author label.

See [ACKNOWLEDGMENTS.md](ACKNOWLEDGMENTS.md) for technology acknowledgments and [AUTHORS.md](AUTHORS.md) for authorship.
