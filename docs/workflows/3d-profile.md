# GitHub-Profile-3D-Contrib

[Executable workflow](../../.github/workflows/3d-profile.yml) · [Workflow runs](https://github.com/brajesh31-dev/brajesh31-dev/actions/workflows/3d-profile.yml) · [Automation index](README.md)

## Purpose and ownership

This workflow generates the upstream three-dimensional contribution visualization for Brajesh Kumar's GitHub account, `brajesh31-dev`. It is independent of the internal section generator. The canonical destination is `profile-system/generated/contribution-universe/3d-map/`, not the upstream scratch directory. The [ownership registry](../../profile-system/config/output-ownership.json) assigns its SVGs to this workflow.

## Triggers and execution

| Setting | Source definition |
| --- | --- |
| Schedule (UTC) | `45 1-23/6 * * *` — 01:45, 07:45, 13:45, 19:45 |
| Manual | workflow_dispatch |
| Push | main, changes to its own YAML |
| Runner | ubuntu-latest |
| Permissions | contents: write |
| Concurrency | profile-writer-3d-profile; does not cancel running jobs |
| Read credential | PROFILE_GITHUB_READ_TOKEN, falling back to GITHUB_TOKEN |
| Generator | yoshi389111/github-profile-3d-contrib at commit 7d95e7d4cdc028dd1e1cbd957d65f35efb12ae39 |

The job checks out main, runs the pinned generator with USERNAME set to the current account, requires both profile-night-rainbow.svg and profile-season-animate.svg to be nonempty, then copies the upstream SVG set to its owned directory. If old scratch copies are tracked, they are restored rather than committed. The [shared publisher](../../scripts/publish-profile-files.sh) validates SVG roots, stages only explicitly permitted files, commits each changed file separately and attempts a non-forced rebase and push.

## Operational verification

Review the run's generator and publication steps. Compare committed files with the preceding revision and inspect SVGs in light and dark browser contexts; a valid XML root is not a visual or motion test. Check timestamps and contribution period against the provider rather than interpreting a successful workflow as proof of complete contribution visibility. An unchanged SVG set is a valid no-op. A failed read request or missing required image should not be bypassed by committing dummy art.

## Recovery and change control

Check the account name, token access, upstream action pin and scratch filenames before rerunning. If publication conflicts, inspect the competing commit and use a fresh run rather than forcing main. Do not move generated files without updating ownership, manifest and consumers together. Review upstream license and changes before updating the pin. No token values belong in logs or issues.

This guide describes the inspected YAML, not a new successful execution. See [troubleshooting](../troubleshooting.md) and [release gates](../release-programme.md).
