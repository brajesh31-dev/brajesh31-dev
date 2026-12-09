# Current repository directory structure

This inventory describes actual tracked directories, not the historical future blueprint. The profile and website share canonical data and artwork. Preserve the root README during the documentation programme.

| Directory | Tracked files below it |
| --- | ---: |
| [.github](../.github) | 31 |
| [assets](../assets) | 103 |
| [assets/achievement-museum](../assets/achievement-museum) | 17 |
| [assets/developer-odyssey](../assets/developer-odyssey) | 5 |
| [assets/developer-playground](../assets/developer-playground) | 9 |
| [assets/developer-world](../assets/developer-world) | 4 |
| [assets/engineering-journal](../assets/engineering-journal) | 1 |
| [assets/github-insights](../assets/github-insights) | 1 |
| [assets/hackathon-hall-of-fame](../assets/hackathon-hall-of-fame) | 1 |
| [assets/profile-views](../assets/profile-views) | 5 |
| [assets/publication-library](../assets/publication-library) | 7 |
| [assets/research-observatory](../assets/research-observatory) | 5 |
| [assets/technical-expertise](../assets/technical-expertise) | 10 |
| [docs](../docs) | 114 |
| [docs/assets](../docs/assets) | 12 |
| [docs/data](../docs/data) | 24 |
| [docs/profile](../docs/profile) | 32 |
| [docs/visualizations](../docs/visualizations) | 29 |
| [profile-system](../profile-system) | 558 |
| [profile-system/config](../profile-system/config) | 32 |
| [profile-system/data](../profile-system/data) | 34 |
| [profile-system/documentation](../profile-system/documentation) | 80 |
| [profile-system/generated](../profile-system/generated) | 317 |
| [profile-system/generators](../profile-system/generators) | 59 |
| [profile-system/resources](../profile-system/resources) | 6 |
| [profile-system/scripts](../profile-system/scripts) | 1 |
| [profile-system/validation](../profile-system/validation) | 24 |
| [scripts](../scripts) | 3 |
| [scripts/developer-universe](../scripts/developer-universe) | 1 |
| [world](../world) | 126 |
| [world/project-case-studies](../world/project-case-studies) | 28 |
| [world/public](../world/public) | 1 |
| [world/site-information](../world/site-information) | 16 |
| [world/src](../world/src) | 73 |

## Ownership

Configuration is separate from data, generators and output. Independent generated assets have their own workflow paths; public data and original assets must not be duplicated for convenience. The website's dist is a build artifact, not a committed destination. See [architecture](architecture.md), [generator registry](../profile-system/documentation/architecture/component-registry.md), [data catalog](data/data-catalog.md), and [asset inventory](assets/asset-inventory.md). Counts are checkpoint observations, not invariant release sizes.
