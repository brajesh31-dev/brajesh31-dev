# Page 36 — Accessibility

## Canonical route and implementation

- [Open Accessibility](https://brajesh31-dev.github.io/brajesh31-dev/#accessibility)
- [Page source](../../../world/src/ElectricAccessibility.tsx); [numbered sitemap catalog](../../../world/site-information/sitemap.ts).
- React hash view within the shared App; sections registered in [navigation.ts](../../../world/src/navigation.ts).

## Purpose and evidence boundaries

Reading preferences, keyboard exercise, contrast calculator and accessibility statement; not an independent WCAG certification. The displayed information and local interactions do not establish independently verified live service behavior.

## Registered sections

| Anchor | Section |
| --- | --- |
| [ac-top](https://brajesh31-dev.github.io/brajesh31-dev/#ac-top) | Accessibility |
| [ac-principles](https://brajesh31-dev.github.io/brajesh31-dev/#ac-principles) | Inclusive design principles |
| [ac-preferences](https://brajesh31-dev.github.io/brajesh31-dev/#ac-preferences) | Reading preference laboratory |
| [ac-keyboard](https://brajesh31-dev.github.io/brajesh31-dev/#ac-keyboard) | Keyboard practice and shortcuts |
| [ac-contrast](https://brajesh31-dev.github.io/brajesh31-dev/#ac-contrast) | Contrast calculator |
| [ac-support](https://brajesh31-dev.github.io/brajesh31-dev/#ac-support) | Accessibility feature inventory |
| [ac-status](https://brajesh31-dev.github.io/brajesh31-dev/#ac-status) | Accessibility statement |
| [ac-feedback](https://brajesh31-dev.github.io/brajesh31-dev/#ac-feedback) | Report an accessibility barrier |

## Implementation and interaction contract

Observed local imports: `./electric.css`, `./electric-accessibility.css`. Literal markup IDs observed (not exhaustive): `ac-grid`, `ac-glow`, `ac-top`, `ac-principles`, `ac-preferences`, `ac-keyboard`, `ac-practice-input`, `ac-contrast`, `ac-support`, `ac-status`, `ac-feedback`. Use the actual implementation and registered control IDs when updating test selectors. Maintain primary navigation, contextual links, page footer and local asset references. Verify keyboard focus, accessible names, text alternatives, mobile layout, theme switching and reduced motion; preserve the existing distinction between documentation, historical evidence and live measurements.

## Acceptance and maintenance

Dedicated regression: high contrast sample, keyboard exercise focus, white/black contrast 21.00:1; check all four profiles. Run [all-page acceptance](../../../profile-system/validation/checks/verify_all_pages.mjs) and [route audit](../../../profile-system/validation/checks/verify_website_routes.mjs) against the built candidate. Keep exact revision and actual outcomes. A source review is not a browser test or release approval. Update navigation/search and sitemap together for route changes. See [website handbook](../README.md).
