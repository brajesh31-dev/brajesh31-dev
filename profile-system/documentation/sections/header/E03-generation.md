# Generate the corrected professional header

Run from the repository root with Python 3.10 or later.

```bash
python3 profile-system/generators/sections/header/generate.py
python3 profile-system/generators/sections/header/generate.py --live
python3 profile-system/generators/sections/header/generate.py --only public
python3 -m unittest discover -s profile-system/validation/tests/header -v
```

The existing collector and cache feed a shared public representation. Full generation writes individual buttons, cards, complete dashboard SVGs, recent repository cards, the manifest, public JSON, public Markdown and the controlled README block. Use `--only statistics`, `--only dashboards` or `--only recent` for isolated development output. For publication, use a full generation so values, metadata and alt descriptions remain synchronized.
