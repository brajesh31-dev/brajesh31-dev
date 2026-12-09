# Safe regeneration and reproducibility

## Before running

Use a disposable clone with the intended revision, actual Python and dependency setup from the audit. Confirm git status is clean. The current documentation programme protects the main README; do not regenerate directly in a working checkout. Offline/default mode is the correct first check because it uses committed observations.

## Commands

The [scripts guide](../../../docs/scripts.md) lists the ten exact default generator invocations in repeat-generation order. The audit installs Pillow 13.0.0 in an isolated target when required. For live behavior, inspect publish-header.sh and the entry point's argument parser; not every generator accepts the same flags. Optional credentials should be passed only in the intended environment.

## Inspect outputs

Check public data and manifest, exact SVG paths, theme pairs, source freshness, native image descriptions and managed README scope. Run the owning unit tests and relevant checks. verify_repeat_generation.py compares repeated cached output from one snapshot, not live provider results. Independent art must use its actual workflow.

Do not run publish-header.sh locally: it contains git reset --hard and Git pushes for disposable CI. No force-push is a normal recovery step. Preserve original art and unrelated work. See [generation pipeline](../architecture/generation-pipeline.md), [output ownership](../../config/output-ownership.json) and [security](../../../SECURITY.md).
