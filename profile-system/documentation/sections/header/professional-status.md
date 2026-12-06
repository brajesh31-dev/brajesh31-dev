# Professional availability card

The card adds a professional contact invitation immediately after the animated hero. Both variants are repository-hosted SVGs. The README link opens the [portfolio contact form](https://brajesh31.com/#contact).

## Reference and design

The [dark](https://github.com/ANDROIDHASSAN/ANDROIDHASSAN/blob/main/assets/open-to-work-dark.svg) and [light](https://github.com/ANDROIDHASSAN/ANDROIDHASSAN/blob/main/assets/open-to-work-light.svg) ANDROIDHASSAN reference assets use an 840 × 150 canvas, rounded gradient perimeter, a left-aligned status and role, four tinted pills and a right-aligned equalizer above contact text. The implementation uses independently written SVG generation and matches that hierarchy and compact 5.6:1 format.

The card uses a 16 px corner radius, a 1.3 px green/cyan/blue/purple edge and a soft internal highlight. The 28 px role, 15 px status and 15 px chip labels use the shared Trebuchet MS, Segoe UI and Verdana font stack. Four 29 px capsules use green, blue, purple and amber tints. The same geometry is used for both themes.

| Token | Dark | Light |
| --- | --- | --- |
| Surface | `#0d141f` | `#f8faff` |
| Surface highlight | `#15263a` | `#e8f6f4` |
| Role text | `#f2f6fd` | `#17263c` |
| Secondary text | `#aebed1` | `#42546b` |
| Contact text | `#b9e3ff` | `#184e84` |

The status ripple loops every 2.4 s. The soft edge glow cycles every 4.2 s. Six bars vary between 38% and 100% of their configured heights over 1.85 s, with 0.23 s phase offsets. The bars are decorative. Reduced-motion mode hides the ripple and holds bars at 72% height. The SVG provides a title and description, while the README image alt text includes the title, specialties and contact destination.

## Availability and contact settings

`config/identity/availability.json` stores status, confirmation, workplace preferences, employment types, title override, specialization, chip labels and accent names, indicator accent, contact URL, display text and optional email. The renderer derives the role from the central developer designation and card specialization label when the override is empty. A boolean `true` is required to render the proposed employment details. The published status is **OPEN TO CONNECT** and the published secondary line is **Professional inquiries**.

The homepage URL already appears in the profile README. Fetching it returned HTTP 200 and the HTML identifies Brajesh Kumar and includes the `contact` section and form. The card links directly to that section. The form was inspected without submitting it. No email is configured. The SVG is self-contained, with the external contact URL on the surrounding README link.

## Regenerate and verify

```bash
python3 profile-system/generators/sections/header/professional-status/generate.py
python3 -m unittest discover -s profile-system/validation/tests/header -v
```

The outputs are `generated/header/professional-status/dark/status.svg` and `generated/header/professional-status/light/status.svg`. Edit configuration and regenerate rather than changing the SVG files directly. Update the README link and alt description when changing public contact details or copy. Review longer copy against chip widths and column boundaries.

All 10 header tests passed, including the existing hero suite. Chrome 158.0.8127.108 rendered both cards and both references at 840 px and 390 px. Browser checks confirmed chip text fit, label bounds, no text collisions, correct theme sources, contact link, pulse, glow, six animated bars and stable reduced-motion screenshots. At mobile widths the compact card scales as one image and the smallest text is correspondingly smaller. The README alt text carries the same information for assistive technology.
