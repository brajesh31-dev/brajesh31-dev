# Hero banner generator

Run from the repository root.

```bash
python3 profile-system/generators/sections/header/hero-banner/generate.py
```

`generate.py` loads the central developer identity, both themes, hero layout and hero motion settings. `renderer.py` builds the SVG in paint order and uses the shared XML, typography, gradient, animation and glow helpers.

See the [hero specification](../../../../documentation/sections/header/hero-banner.md) and [maintenance commands](../../../../documentation/maintenance/asset-generation.md).
