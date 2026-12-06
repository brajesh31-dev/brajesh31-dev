# Asset generation and maintenance

From the repository root, with Python 3.10 or later:

```bash
python3 profile-system/generators/sections/header/hero-banner/generate.py
python3 profile-system/validation/checks/validate_svg.py
python3 -m unittest discover -s profile-system/validation/tests/header -v
```

On Windows, use `py` in place of `python3` if the Python launcher is the available command. Generation uses the standard library. Edit the identity, theme, layout or animation JSON before regenerating. The deterministic generation test compares two fresh builds against the tracked outputs and detects stale or manually edited assets.

If a banner fails to display, verify that the manifest paths and README `srcset` match the generated files. If motion appears static, check the browser or operating-system reduced-motion preference and preview the SVG as an HTML image. The browser selects the palette through the README picture sources. Rendering as a standalone SVG exercises a different embedding path.

For the next asset, use a section-specific generator and a distinct generated directory, share components where there is a concrete second use or a well-defined rendering primitive, register each implemented variant, and document regeneration and validation. Keep reference downloads and comparison frames outside the repository. Place any future GitHub Actions YAML in `.github/workflows/` and retain supporting scripts and configuration under the relevant profile-system directories.
