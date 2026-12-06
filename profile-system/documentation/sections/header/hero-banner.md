# Animated hero banner

The reference was retrieved on 2026-12-06 as HTTP 200 with an SVG response. Its canvas and viewBox are 1200 × 400, a 3:1 aspect ratio. GitSkins permits personal or professional use of generated assets subject to its terms and third-party rights. The replacement uses independently written Python and SVG composition with the reference as a visual specification. [Reference image](https://www.gitskins.com/api/readme-reference/hero?username=brajesh31-dev&theme=github-dark&role=Software%20Engineer%20%7C%20AI%20%26%20Full-Stack%20Products&v=readme-reference-2) · [GitSkins Terms of Service, §§7–8](https://www.gitskins.com/terms)

## Geometry and styling

| Element | Reference and dark remake |
| --- | --- |
| Backdrop | Transparent outer corners, 30 px rounding, violet radial glow centered at 50% / 38%, radius 80% |
| Electric border | 26 px inset, 26 px radius, 2.4 px stroke, repeating blue and gray gradient, turbulence with 16-unit displacement |
| Decoration | 16 particles with 1–1.9 px radii, two 2 px lightning polylines, four 32 px green brackets with 2.4 px round-ended strokes |
| Glow | 5-unit blur merged twice for the frame and bolts, 6-unit blur merged once for the name |
| Handle | Center x=600, baseline y=150, 15 px font, 7 px tracking, green at 0.9 opacity |
| Name | Center x=600, baseline y=244, 96 px at weight 800, 6 px tracking, repeating blue/gray/green gradient |
| Underline | x=372–828, y=270, 2.2 px stroke, rounded ends, 14 px dash and 10 px gap |
| Role | Center x=600, baseline y=312, 18 px font and 5 px tracking, pale blue at 0.92 opacity |

The visible identity is “‹ BRAJESH31-DEV ›”, “Brajesh Kumar”, and “Software Engineer | AI & Full-Stack Products”. The accessible title follows the current role from the identity config. The light theme shares every position, proportion and animation with the dark theme and substitutes the [light design tokens](../../design-system/visual-foundation.md).

## Animation

| Element | Timing and behavior |
| --- | --- |
| Name gradient | 500-unit horizontal travel over 6 s, linear |
| Border and underline paint | 600-unit horizontal travel over 5 s, linear |
| Frame crackle | Turbulence frequency cycles over 9 s, seed switches discretely over 3 s |
| Particles | Ease-in-out twinkle from 0.12 to 1 opacity, staggered at 3 s / 0 s, 2.2 s / 0.6 s and 3.7 s / 1.1 s (period / delay) |
| Lightning | Stepped flicker at 2.6 s / 0 s and 3.4 s / 0.8 s (period / delay) |
| Brackets | 3.2 s ease-in-out pulse, 0.45 to 1 opacity |
| Text and underline group | 5 px rise and return over 7 s, ease-in-out |
| Underline dash | Advances 48 units over 1.6 s, linear |

All tracks loop independently. Text, particles, bracket opacity and dashes use CSS. Gradient travel and turbulence use SMIL. Reduced motion disables CSS animation and swaps the visible paint and electric filter for static definitions.

## Validation and limitations

Five Python tests passed and both SVG files passed the standalone XML, accessibility and resource-reference checks. The generated assets are 7,439 bytes each. Local Chrome 158.0.8127.108 rendered the original and dark remake in separate pages at 1,200 px and 390 px. The eight sampled frames at 0, 1.25, 3 and 5.5 s had identical RGB screenshot pixels in that setup. The sampled frames do not establish equivalence across fonts, platforms or the entire motion cycle.

Both palettes loaded at their intrinsic 1200 × 400 size in an HTML picture harness using the README markup. Screenshots taken 500 ms apart changed with motion enabled and remained stable with Chrome's forced reduced-motion browser flag. DevTools page-level preference emulation alone did not stop motion in the external image. The same preference was also tested in inline SVG mode, which selected the static paint and had no active CSS animations. The 3:1 layout scales as one image at narrow widths, so small text is also reduced. Hosted GitHub rendering was not checked.
