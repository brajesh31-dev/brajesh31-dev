# Prepare release evidence

[Release candidate handbook](../releases/v1.0.0/README.md) · [Executable workflow](../../.github/workflows/prepare-release.yml)

The R07 workflow is a read-only packaging job, not a publisher. It runs on main changes to the release preparation inputs or a manual dispatch. It checks out the exact event SHA with no persisted credentials and uses contents: read. It validates the intended version, checks that the public tag is absent, and runs the repository relative-path validator.

The Python packager operates on a clean committed checkout and a new directory outside the repository. It copies only four allowlisted text files and generates a CycloneDX npm lockfile SBOM, direct workflow dependency inventory, candidate identity, manifest and SHA256SUMS. All nine output files are verified before upload. A second verification pass rejects unexpected files or mismatched hashes; the workflow also runs sha256sum -c. The temporary Actions artifact is named by version and commit and retained for 14 days. No release, tag, website binary, media bundle, source archive, or new commit is created.

A package integrity pass is not a redistribution approval or a substitute for the full audit. Check the exact SHA, artifact inventory and server-reported digest or downloaded bytes. The npm inventory includes optional platform packages and does not cover every Python, Go, container or Action transitive dependency. The release notes and rights review describe the remaining publication gates.

For recovery, examine the version/tag preflight, clean checkout, documentation links, lockfile identities, pinned action references and checksum result. Do not bypass a failed check or reuse an output directory. If the tag exists, stop and review the actual release status rather than overwrite it.
