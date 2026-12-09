# Configuration file inventory

All 32 actual tracked files under config/ are listed below. Configuration defines identity, provider settings, theme, timing, section layouts and publishing ownership. File names alone do not establish schema; inspect the consuming code before changes. Do not put credentials in config or replace the protected main README.

| Configuration file | Group |
| --- | --- |
| [config/animations/header-dividers.json](../../config/animations/header-dividers.json) | animations |
| [config/animations/hero-banner.json](../../config/animations/hero-banner.json) | animations |
| [config/animations/professional-status.json](../../config/animations/professional-status.json) | animations |
| [config/animations/typing-animation.json](../../config/animations/typing-animation.json) | animations |
| [config/identity/availability.json](../../config/identity/availability.json) | identity |
| [config/identity/developer.json](../../config/identity/developer.json) | identity |
| [config/identity/professional-links.json](../../config/identity/professional-links.json) | identity |
| [config/integrations/component-links.json](../../config/integrations/component-links.json) | integrations |
| [config/integrations/github-time.json](../../config/integrations/github-time.json) | integrations |
| [config/integrations/github.json](../../config/integrations/github.json) | integrations |
| [config/integrations/npm.json](../../config/integrations/npm.json) | integrations |
| [config/integrations/profile-views.json](../../config/integrations/profile-views.json) | integrations |
| [config/integrations/wakatime.json](../../config/integrations/wakatime.json) | integrations |
| [config/layout/about/about-section.json](../../config/layout/about/about-section.json) | layout |
| [config/layout/coding-activity/observatory.json](../../config/layout/coding-activity/observatory.json) | layout |
| [config/layout/engineering/engineering-section.json](../../config/layout/engineering/engineering-section.json) | layout |
| [config/layout/engineering/original-content.json](../../config/layout/engineering/original-content.json) | layout |
| [config/layout/flagship-projects/projects.json](../../config/layout/flagship-projects/projects.json) | layout |
| [config/layout/header/dashboards.json](../../config/layout/header/dashboards.json) | layout |
| [config/layout/header/header.json](../../config/layout/header/header.json) | layout |
| [config/layout/header/hero-banner.json](../../config/layout/header/hero-banner.json) | layout |
| [config/layout/header/professional-buttons.json](../../config/layout/header/professional-buttons.json) | layout |
| [config/layout/header/professional-status.json](../../config/layout/header/professional-status.json) | layout |
| [config/layout/header/recent-activity.json](../../config/layout/header/recent-activity.json) | layout |
| [config/layout/header/statistics.json](../../config/layout/header/statistics.json) | layout |
| [config/layout/language-analytics/design.json](../../config/layout/language-analytics/design.json) | layout |
| [config/layout/project-universe/design.json](../../config/layout/project-universe/design.json) | layout |
| [config/layout/project-universe/limits.json](../../config/layout/project-universe/limits.json) | layout |
| [config/layout/project-universe/linguist-colors.json](../../config/layout/project-universe/linguist-colors.json) | layout |
| [config/output-ownership.json](../../config/output-ownership.json) | output-ownership.json |
| [config/themes/dark.json](../../config/themes/dark.json) | themes |
| [config/themes/light.json](../../config/themes/light.json) | themes |

## Observed operational constraints

GitHub periodDays 365 and includeForks false are defined by the integration file. Repository scene limits are constellation 4, launch 6, galaxy 10, moons 10, comets 3, metro 10 and map 10. The coding observatory sets Asia/Kolkata, 365 commit days, 8 chart weeks and 26 baseline weeks. Preserve exact data scope and distinguish configuration limits from measured counts.

Review identity, layout and animation inputs with corresponding theme variants and registered output. Run scoped tests in a disposable checkout before authorized publication. See [configuration guide](../../../docs/configuration.md) and [ownership](../../config/output-ownership.json).
