# Profile system architecture

The root profile README consumes checked-in graphics under `generated/`. A section entry point loads UTF-8 JSON from `config/`, passes plain values into a renderer, then writes serialized SVG output. The hero uses one renderer for both themes. Generation runs offline with Python 3.10 or later.

Enhancement 03 adds a public, versioned source snapshot under `data/analytics/status/`. Collectors feed a normalized public model shared by independently rendered cards, complete dashboards, alt text, SVG metadata, public JSON and Markdown. The README renderer replaces only the marked header block. The workflow validates the complete snapshot, SVGs and README scopes before publishing single-file commits together. See the [header implementation](documentation/sections/header/professional-header.md) and [source contracts](documentation/integrations/header-sources.md).

| Directory | Responsibility |
| --- | --- |
| `generated/` | Versioned assets consumed by the profile README |
| `generators/core/` | Low-level document construction, serialization and file I/O |
| `generators/components/` | Reusable typography, paint, motion and effect primitives |
| `generators/sections/` | Section-owned composition and entry points |
| `config/` | Static identity, themes, animation timing and layout |
| `data/` | Curated inputs, observations and normalized public data; independently changing inputs that can change independently of design configuration |
| `resources/` | Source and cached artwork, icons and templates with provenance |
| `validation/` | Tests and checks for configuration, output and integration |
| `documentation/` | Section specifications, design foundations and maintenance |

The XML builder constructs elements and escapes identity text using ElementTree. Standard elements and definitions can express paths, symbols, masks and clip paths when a section needs them. Effects, gradients, typography and animation helpers handle the reusable behavior exercised by the hero. File replacement is atomic per SVG. The entry point renders both variants before writing either file.

Register each internally generated asset in [the manifest](ASSET_MANIFEST.json); independently published outputs are listed in [output ownership](config/output-ownership.json). Paths are relative to this directory. Each record identifies a section, subsection, asset name and theme, plus its generator, configuration inputs, format, canvas dimensions, animation and accessibility features, runtime dependencies and status. Each variant has its own stable identifier.

Use lowercase kebab case for section and visual directories. Store theme variants under separate theme directories with the same filename. Keep each section in its registered directory; inspect actual ownership and consumers before moving files. See the [complete blueprint](documentation/architecture/folder-structure.md).

Enhancement 04 shares the E03 REST and GraphQL snapshots. The About generator adds a validated current-avatar cache, starter and carousel animations, native picture anchors, and public Markdown and JSON equivalents. The same refresh workflow publishes both guarded README ranges. See the [About Me architecture and commands](documentation/sections/about/README.md).

Enhancement 05 reads the shared repository snapshot. Its independent public-evidence adapter checks GitHub releases and completed workflow results. The Engineering generator verifies the byte-identical original HTML and asset hashes before rendering its guarded block, themed SVGs, and public equivalents. The existing refresh publishes all three guarded sections. [Engineering profile](documentation/engineering/README.md)

E06 uses curated records, independent SVGs, a guarded README range, link verification, public Markdown and JSON. The existing profile refresh republishes the showcase, and Developer Universe builds searchable project routes from the shared data.

## Current full-system references

E07–E12 extend the shared inventory, activity, language, insight, contribution and achievement generators. The root README has 21 observed managed regions and later static original exhibits; the companion website consumes canonical data and artwork. See [whole repository architecture](../docs/architecture.md), [generation pipeline](documentation/architecture/generation-pipeline.md), [component registry](documentation/architecture/component-registry.md), [configuration inventory](documentation/architecture/configuration-reference.md), [data catalog](../docs/data/data-catalog.md) and [asset inventory](../docs/assets/asset-inventory.md). The root README remains protected during the documentation programme.
