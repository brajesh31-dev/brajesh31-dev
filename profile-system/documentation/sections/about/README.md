# About Me and developer identity

The E04 README range preserves the native About Me and Executive Summary headings and ends before the original table containing What I Work On. It displays four independent SVG graphics and four decorative animated separators. Native anchors around pictures provide the public destinations, while both themes use the same underlying data.

- [Developer Identity Studio](developer-identity.md)
- [Developer Passport](developer-passport.md)
- [Developer Mixtape](developer-mixtape.md)
- [Engineering Mindset](engineering-mindset.md)
- [Visual specification](../../design-system/enhancement-04/VISUAL_SPECIFICATION.md)

The existing profile-header workflow refreshes both sections. For deterministic generation from the cached inputs, run the commands below from the repository root.

```bash
python3 profile-system/generators/sections/header/generate.py
python3 profile-system/generators/sections/about/generate.py
python3 -m unittest discover -s profile-system/validation/tests/header -v
python3 -m unittest discover -s profile-system/validation/tests/about -v
```

For live data, use `--live` with the header command and `--refresh-avatar` with About generation. Live avatar decoding uses Pillow 13.0.0. GitHub's Actions token provides GraphQL when allowed. Offline preview and rendering can use the committed avatar cache without Pillow.
