# Managed README boundaries

The root README is the approved public presentation, protected from manual edits in the current programme. The internal profile generators replace only their controlled marker regions; the independent journal workflow maintains the nested BLOG-POST-LIST region and article graphics. Static supplied sections and native closing text are not arbitrary regeneration targets.

The [profile structure guide](../../../docs/profile/readme-structure.md) and [profile index](../../../docs/profile/README.md) list all 21 observed PROFILE-SYSTEM regions in actual order. E14.2 appears before E14.1; E17.1 is nested inside E17. Do not renumber or flatten nested boundaries based on identifiers.

## Validation

Use validate_header_scope.py with the actual base revision and validate_readme_integration.py in the intended CI/disposable environment. Inspect full diff and exact paths; preserving a marker name is not enough if content outside scope changed. Independently owned artwork must not be republished by the internal renderer. The approved root README is not changed by this document.

See [publisher source](../../generators/utilities/publish-header.sh), [output ownership](../../config/output-ownership.json) and [contribution policy](../../../CONTRIBUTING.md).
