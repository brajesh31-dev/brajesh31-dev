# Generated-output publication and concurrent writers

## Source of truth

[Output ownership](../../profile-system/config/output-ownership.json) is the canonical assignment. [Shared publisher](../../scripts/publish-profile-files.sh) and [header publisher](../../profile-system/generators/utilities/publish-header.sh) enforce distinct execution boundaries. The Pages artifact is not a generated commit. See [ownership maintenance](../../profile-system/documentation/maintenance/output-ownership.md) for the architecture rather than duplicating the registry.

## Shared publisher

Runs from the Git root, requires arguments and an empty staging area, checks paths against explicit patterns, rejects traversal, symlinks and empty files, and validates SVG root, GIF signature, JSON parsing or README integration. It stages and checks each file independently, commits one file at a time under the configured maintainer identity, exits successfully for unchanged output, and attempts up to three fetch/rebase/non-forced pushes. A conflict or mismatched identity fails the job. The validator does not establish visual quality or full binary correctness.

## Internal profile publisher

The header job works on a disposable checkout, resets to current remote main, generates ten sections, executes matching unit suites and verifies staged scope, README integration, asset paths and protected artwork. Its allowlist excludes all independent contribution graphics and Metrics output. A staged file outside permitted patterns aborts publication. The script verifies commit identity before push and after replay. It can regenerate up to three times; website-only concurrent changes may be replayed without regenerating, subject to fresh validation. Other concurrent changes trigger regeneration. Never run this hard-reset procedure in a working directory containing personal edits.

## Interaction and risks

Per-workflow concurrency groups serialize runs of a single group, not all writers across the repository. Both the journal and header publish controlled README changes; this is a shared path, not permission to replace each other's regions. The rebase/scope guards reduce risk but do not establish global transactionality: one-file commits can expose intermediate revisions. Review consumer assumptions when updating several dependent outputs.

Built-in token pushes generally do not start new workflows. Pages now lists all twelve publishing workflows as explicit workflow_run triggers and accepts successful main completions only. Fingerprinting skips unchanged inputs; workflow-level concurrency serializes build/deploy handoff. Pending runs may be replaced, so verify actual propagation rather than assuming each publisher causes a distinct deployment. Do not add a competing Pages workflow to compensate without reviewing event and privilege boundaries.

## Recovery

Identify the writer and actual base SHA, inspect concurrent changes, preserve existing output, fix source or configuration, then rerun from reviewed main. Do not force-push, bypass path checks or treat a no-op as evidence of data freshness. Keep the root README protected from manual documentation edits.
