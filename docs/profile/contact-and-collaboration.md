# Contact and collaboration

Part of the [profile documentation index](README.md). Maintainer: Brajesh Kumar. This is a reader-oriented reference for the actual approved GitHub profile, separate from the companion website.

## 1. Purpose and presentation

The native Let’s connect section appears after E18 and before E20. It uses original neon social-card assets, including a handle and professional/social destinations. The companion website has its separate nine-card contact inventory and collaboration topics. The two surfaces need not have identical card counts.

## 2. Scope and maintenance boundary

The native connection section is outside the PROFILE-SYSTEM managed markers. The [main README](../../README.md) remains protected from manual modification in the current programme. Existing authorized scheduled producers remain enabled; a documentation change does not authorize an unrelated content rewrite.

## 3. Implementation and data flow

Use the actual approved README links and the canonical professional link configuration when checking consistency. The companion contact-data.ts defines portfolio, GitHub, LinkedIn, YouTube, X, Medium, AI Atlas, Instagram and WakaTime destinations, with six collaboration topics. Its form prepares text locally rather than automatically submitting to a server. Do not copy unnecessary personal contact details into technical documentation.

| Source | Role |
| --- | --- |
| [`profile-system/config/identity/professional-links.json`](../../profile-system/config/identity/professional-links.json) | Configuration |
| [`profile-system/config/integrations/wakatime.json`](../../profile-system/config/integrations/wakatime.json) | Configuration |
| [`world/src/contact-data.ts`](../../world/src/contact-data.ts) | Source / integration |
| [`world/src/ElectricContact.tsx`](../../world/src/ElectricContact.tsx) | Companion page implementation |

## 4. Observed original local assets

- [`assets/neon-social-card-handle.svg`](../../assets/neon-social-card-handle.svg)
- [`assets/neon-social-card-github.svg`](../../assets/neon-social-card-github.svg)
- [`assets/neon-social-card-linkedin.svg`](../../assets/neon-social-card-linkedin.svg)
- [`assets/neon-social-card-instagram.svg`](../../assets/neon-social-card-instagram.svg)
- [`assets/neon-social-card-x.svg`](../../assets/neon-social-card-x.svg)
- [`assets/neon-social-card-youtube.svg`](../../assets/neon-social-card-youtube.svg)
- [`assets/neon-social-card-medium.svg`](../../assets/neon-social-card-medium.svg)
- [`assets/neon-social-card-portfolio.svg`](../../assets/neon-social-card-portfolio.svg)
- [`assets/neon-social-card-whatsapp.svg`](../../assets/neon-social-card-whatsapp.svg)

The paths are taken from the inspected README and checked against the repository tree. External graphics are separate dependencies; a local path is not proof of redistribution permission. See [asset manifest](../../profile-system/ASSET_MANIFEST.json), [output ownership](../../profile-system/config/output-ownership.json) and [NOTICE.md](../../NOTICE.md).

## 5. Review and acceptance

Verify actual link labels and destination accuracy without publishing additional contact data. Check the local message preparation and clipboard behavior on the site. Preserve the native README footer and original neon graphics.

When changing a source, review its canonical inputs and preserve all unrelated approved artwork. Verify actual path references and rendered behavior; test the companion website independently when it reuses the source. Use the relevant audit workflow and record the tested revision, exact check and outcome. Do not substitute a historic passing result for current evidence.

## 6. Limitations

The website form is not a backend contact service. No automatic messaging, response commitment or unverified personal data is added. Review [privacy](../../PRIVACY.md), [accessibility](../../ACCESSIBILITY.md) and [contribution requirements](../../CONTRIBUTING.md) before changing the presentation or provider behavior.

## 7. Further source references

- [`assets/`](../../assets/)
