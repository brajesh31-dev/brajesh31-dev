# Asset optimization and visual integrity

Optimization must preserve meaning and approved appearance. Do not remove meaningful SVG titles, descriptions, motion alternatives, theme variants or attribution to reduce file size. Review the source generator before altering output.

## Review method

Compare file size, canvas dimensions, external dependencies, embedded raster data and animation complexity. Remove duplicate definitions only when truly equivalent. Preserve logical IDs and references. For raster assets preserve required dimensions, readability and animation frames. Avoid lossy recompression of original artwork without approval.

Measure before and after using the same revision and rendering environment. The coding-activity configuration has an assetSizeLimit setting; this is not a universal bound. Smaller bytes do not prove faster perceived loading or lower browser CPU use.

## Acceptance

Validate structure and references; compare dark/light and reduced-motion output and actual browser rendering. Preserve source files and establish ownership for derivatives. No benchmark is claimed here. See [SVG standards](../visualizations/svg-standards.md), [formats](image-formats.md) and [manifest](asset-manifest.md).
