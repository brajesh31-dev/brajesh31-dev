# v1.0.0 release preparation

The first stable repository release is proposed as v1.0.0, aligned with world/package.json. No published release is implied by this directory.

- [Draft release notes](RELEASE-NOTES.md)
- [Distribution and rights review](distribution-review.md)
- [R06 verification evidence](../../release-verification.md)
- [Release policy](../../../RELEASE.md)

## Preparation workflow

The [release preparation workflow](../../../.github/workflows/prepare-release.yml) is read-only with respect to the repository. It validates the version and unused tag, checks out the exact event SHA, runs the documentation path check and prepares a metadata-only artifact. The [packager](../../../scripts/release/prepare_release.py) records the actual lockfile entries and direct pinned actions, generates a CycloneDX npm SBOM plus a separate workflow dependency inventory, copies reviewed release text and produces SHA-256 checksums and a manifest. It verifies those files before uploading the temporary Actions artifact. It never creates tags, releases or commits.

Run locally from a clean committed checkout with Python 3:
 
    python3 scripts/release/prepare_release.py --output /tmp/brajesh31-release-evidence
    python3 scripts/release/prepare_release.py --output /tmp/brajesh31-release-evidence --verify-only

Use a fresh output directory outside the repository. The npm SBOM describes locked packages (including optional platform dependencies) and resolved dependency edges, not a complete Python or Actions transitive SBOM. The separate action inventory is limited to direct references. Verify artifact contents/digests after retrieval and record the exact revision.

## Publication gate

Confirm that the immutable candidate passes the expanded audit and that the corresponding Pages deployment succeeds. Resolve or explicitly accept optional-provider and external-link limitations. Confirm source archive rights, branch/security settings and permission to publish. Publication requires explicit release authorization and an unused tag. The read-only preparation workflow is deliberately not a publishing workflow.
