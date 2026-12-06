# Professional header and activity dashboards

Enhancement 03 is the native Markdown and HTML block between the two E03 markers in the root README. The profile heading, four introduction lines, all metrics and panel descriptions, repository links and freshness details remain text. The independent picture assets provide nine dual-segment buttons, 13 metric icons, 12 individual charts, four animated dividers and one typing animation. Each has dark and light versions. The developer has one active GitHub identity, `brajesh31-dev`.

## Current graphical correction

The final E03 presentation uses complete independent SVG cards and dashboards with descriptive alt text and public structured equivalents. The native-table design documented below records the initial implementation. For current generation and layouts, see the [generator guide](E03-generation.md) and [visual specification](../../design-system/enhancement-03/VISUAL_SPECIFICATION.md).

## Initial design

Buttons use separate platform and identity surfaces, 40 px intrinsic height, an accent baseline and a native link for each button. Portfolio and AI Atlas use generic globe and compass symbols. The other platform marks are from the pinned Simple Icons distribution. The design uses GitHub's native table borders and palette for metric and dashboard surfaces. Native HTML sanitization limits custom card backgrounds, corner rounding and colored text. Color and motion are carried in the independent graphics, while tabular values remain selectable and accessible. The three dashboards have four native panels each.

Engineering Impact shows developer-supplied achievements and official package analytics. Impact in Production retains the chart layouts and neutral unavailable labels until measured evidence exists. Project Performance describes the proposed network-security project. Only the independently documented UNSW-NB15 dataset taxonomy is shown as a number, with a link and a scope label. The project-specific experimental accuracy, response timing and stage architecture need project evidence.

The dark palette uses `#0D1117`, `#161B22`, `#0F141B` and `#30363D`. The light palette uses neutral high-contrast surfaces. Accent mappings and layout tokens are under `config/themes` and `config/layout/header`. Spacing and typography are based on GitHub's native text and compact graphic dimensions. The four dividers are decorative and use empty README alt text. The typing graphic types at 52 ms per character, pauses for 1.8 seconds, deletes at 30 ms per character and repeats across all 20 statements. Reduced-motion mode uses a static sentence and caption.

## Generation

```bash
python3 profile-system/generators/sections/header/generate.py
python3 profile-system/generators/sections/header/generate.py --only buttons
python3 profile-system/generators/sections/header/generate.py --only statistics
python3 profile-system/generators/sections/header/generate.py --only dashboards
python3 profile-system/generators/sections/header/generate.py --only decorations
python3 profile-system/generators/sections/header/generate.py --only typing
python3 profile-system/generators/sections/header/generate.py --only readme
python3 profile-system/generators/sections/header/generate.py --live --only data
python3 profile-system/generators/sections/header/generate.py --live
python3 -m unittest discover -s profile-system/validation/tests/header -v
```

The data command refreshes GitHub, WakaTime, GitHub Time and npm independently and loads local records during render. Achievements, repository activity and freshness use the README renderer. Run the full generation after changing data or asset inventory. For synthetic fixtures pass `--fixture /path/to/fixture.json --output /path/to/preview`; fixture mode requires an external output directory and disables network collection.

## Maintenance

- Edit professional links in `config/identity/professional-links.json` and platform accents in the centralized themes. The header uses the public `/in/brajesh31/` LinkedIn identity, also present in the footer. The old header used `/in/brajesh-kumar-9b58651a8`; existing links outside the controlled block remain intact.
- Add an achievement to `data/achievements/hackathons.json`. Supply known dates and evidence, retain participation and award distinctions, and set the publication status deliberately. The totals and chart segments recalculate together.
- Add an npm package only after registry name, maintainer and repository provenance agree. Configure it in `data/packages/registry.json`. Scope and spelling are significant.
- Add project or production evidence to the corresponding `data/projects` JSON. Supply a value, measurement unit, description, sample series, provenance, period and evidence URL, and set verification only after reviewing the source. Record the experimental or operational scope explicitly. Keep pending entries null.
- After a failed refresh, inspect the source status and error category. Cached observations retain their original success timestamps. Re-run the workflow after correcting upstream authentication, rate limiting or configuration. To restore a snapshot use a known valid version of the JSON and regenerate the complete block before publishing.

## Verification

Local Chrome checked both themes at 840 px and 390 px with all 39 themed images loading per theme. All nine badge labels fit their SVG bounds. The native header had no page-width overflow in the local harness. The typing test scrubbed the reveal, pause and deletion for all 20 statements in each theme, verified wrap to the first and checked the static reduced-motion alternative. The local harness blocked live counter requests. GitHub may apply narrower native table padding and different system fonts.

See [data and credentials](../../integrations/header-sources.md) and [asset manifest](../../../ASSET_MANIFEST.json).
