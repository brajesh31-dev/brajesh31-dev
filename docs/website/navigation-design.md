# Shared navigation, design and accessibility contract

## Routing and discovery

[Navigation source](../../world/src/navigation.ts) defines ten main navigation links, supplemental hash routes, static destinations and section resolution rules. [SiteHeader](../../world/src/SiteHeader.tsx) uses mainPages and indexes supplementary pages, sections, projects, technology and other source records for search. The static shell in [flagship-pages.ts](../../world/flagship-pages.ts) builds its primary navigation from mainPages and has a separate search index. When adding a destination, verify both indexes and the [numbered sitemap](../../world/site-information/sitemap.ts). Unknown hashes resolve to the React recovery view; unknown paths rely on static 404 handling. Preserve direct section hashes, browser history and repeated same-hash scrolling.

## Header, footer and design

Primary navigation must remain the same ten links, even on supplementary and case-study pages. Context-specific navigation belongs in section navigation, search, content links and footer links. React header uses [site-navigation.css](../../world/src/site-navigation.css); global styles enter through [styles.css](../../world/src/styles.css). Per-page styles are documented in the individual guides. Static case pages use [electric-case.css](../../world/project-case-studies/electric-case.css) and additional page styles where registered. Preserve original visuals and typography; do not apply a blanket redesign from this guide.

React starts in nebula/manual appearance; the user may choose aurora or system appearance, with system changes followed only while selected. Reduced-motion preference initializes paused state and later reduce events pause motion. Static pages initialize from system color scheme and reduced motion, and support manual toggles via [electric-case.js](../../world/project-case-studies/electric-case.js). These are different initial-state semantics, not a guarantee of identical theme persistence across document navigation.

## Interaction and accessibility

React search is a dialog; the static search dialog supports Ctrl/Cmd+K and returns focus to its opener on close. App supports H and Shift+? shortcuts outside text inputs, dialogs and modifier combinations. Preserve native link semantics, accessible button names, focus, aria-pressed for selected controls, headings and status announcements. Verify animated artwork can be paused; respect prefers-reduced-motion. Do not assume every upstream SVG obeys CSS motion settings. Check desktop and mobile layouts, zoom, overflow, contrast and keyboard navigation. Use [accessibility policy](../../ACCESSIBILITY.md) and [testing](testing.md); source presence does not establish WCAG conformance.
