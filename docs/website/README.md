# Developer Universe website handbook

Maintainer: Brajesh Kumar · [Public website](https://brajesh31-dev.github.io/brajesh31-dev/) · [Canonical sitemap](https://brajesh31-dev.github.io/brajesh31-dev/sitemap/)

This is the complete numbered website reference for the actual source inventory: ten main pages, twelve supplementary pages, ten project case studies and eight information pages. It does not change the website or establish current uptime. Use the [architecture](architecture.md), [navigation and design contract](navigation-design.md), [data and assets](data-assets.md), [testing](testing.md) and [maintenance](maintenance.md) guides alongside the page references.

| Page | Documentation | Group |
| --- | --- | --- |
| 01 | [Homepage](pages/01-home.md) | Main |
| 02 | [Developer World](pages/02-world.md) | Main |
| 03 | [Developer Journey](pages/03-journey.md) | Main |
| 04 | [Flagship Projects](pages/04-projects.md) | Main |
| 05 | [Developer Intelligence](pages/05-analytics.md) | Main |
| 06 | [BrajeshOS Control Center](pages/06-control.md) | Main |
| 07 | [Developer RPG Zone](pages/07-rpg.md) | Main |
| 08 | [Achievement Museum](pages/08-museum.md) | Main |
| 09 | [Contribution Universe](pages/09-contributions.md) | Main |
| 10 | [Knowledge & Engineering Journal](pages/10-knowledge.md) | Main |
| 11 | [About Me](pages/11-about.md) | Supplementary |
| 12 | [Engineering in Practice](pages/12-engineering-practice.md) | Supplementary |
| 13 | [Technical Expertise](pages/13-expertise.md) | Supplementary |
| 14 | [Open-Source Ecosystem](pages/14-open-source.md) | Supplementary |
| 15 | [Repository Universe](pages/15-repository-universe.md) | Supplementary |
| 16 | [AI Research Observatory](pages/16-research-observatory.md) | Supplementary |
| 17 | [Research Publication Library](pages/17-publication-library.md) | Supplementary |
| 18 | [Hackathon Hall of Fame](pages/18-hackathon-hall-of-fame.md) | Supplementary |
| 19 | [Developer Arcade](pages/19-developer-arcade.md) | Supplementary |
| 20 | [Developer Lounge](pages/20-developer-lounge.md) | Supplementary |
| 21 | [Currently Exploring](pages/21-currently-exploring.md) | Supplementary |
| 22 | [Contact & Collaboration](pages/22-contact-collaboration.md) | Supplementary |
| 23 | [Bharat XR Platform](pages/23-bharat-xr-platform.md) | Flagship case study |
| 24 | [AgroTech AI](pages/24-agrotech-ai.md) | Flagship case study |
| 25 | [Glaucoma Detection using Deep Learning & NSGA-II](pages/25-glaucoma-detection.md) | Flagship case study |
| 26 | [Multi-Agent Observability with OpenTelemetry](pages/26-multi-agent-observability.md) | Flagship case study |
| 27 | [Influencer Sponsor Coordination Platform](pages/27-influencer-sponsor-platform.md) | Flagship case study |
| 28 | [Arexa Website](pages/28-arexa-website.md) | Flagship case study |
| 29 | [BharatXR Ambassador Portal](pages/29-bharatxr-ambassador-portal.md) | Flagship case study |
| 30 | [AR Core Studio](pages/30-ar-core-studio.md) | Flagship case study |
| 31 | [Self-Healing Intrusion Detection System](pages/31-self-healing-ids.md) | Flagship case study |
| 32 | [Speech Emotion Detection](pages/32-speech-emotion-detection.md) | Flagship case study |
| 33 | [Sitemap](pages/33-sitemap.md) | Website information |
| 34 | [Website Changelog](pages/34-website-changelog.md) | Website information |
| 35 | [Data & Transparency](pages/35-data-transparency.md) | Website information |
| 36 | [Accessibility](pages/36-accessibility.md) | Website information |
| 37 | [Privacy Policy](pages/37-privacy-policy.md) | Website information |
| 38 | [License & Attribution](pages/38-license-attribution.md) | Website information |
| 39 | [Website Status](pages/39-website-status.md) | Website information |
| 40 | [Custom 404](pages/40-404.md) | Website information |

## Scope and route rules

The number is defined by [sitemap.ts](../../world/site-information/sitemap.ts), not file order in src or the order of supplementaryPages. Main and supplemental routes use hashes; case studies and selected information pages are generated HTML documents. Changelog, accessibility and license remain React hash views. Page 40 is 404.html, with a separate React fallback for unknown hashes. The static flagship collection, project-universe archive, XML sitemap and JSON resources are additional resources, not numbered pages.

## Maintenance

Keep the numbered directory, section anchors, search and both header implementations consistent when changing routes. Do not count a route twice simply because it has a React view and a supporting archive. A source catalog is not a health check. See [release programme](../release-programme.md) for evidence gates and [deployment](../deployment.md) for publication.
