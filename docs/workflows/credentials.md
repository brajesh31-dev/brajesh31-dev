# Credentials, permissions and execution boundaries

Use the [environment example](../../.env.example), [environment reference](../environment-variables.md) and actual YAML. Never store real values in a committed environment file, public JSON, SVG, browser bundle, issue, screenshot or build artifact. The website itself uses checked-in public data and does not require provider secrets.

| Name | Consumer and purpose | Setup boundary |
| --- | --- | --- |
| GITHUB_TOKEN / github.token | Checkout/push, GitHub data, artifact visibility | Supplied by Actions; permission declarations govern access |
| PROFILE_GITHUB_READ_TOKEN | Header GraphQL and 3D contribution read preference | Optional custom read credential; built-in fallback |
| WAKATIME_API_KEY | Header WakaTime identity and all-time query | Required for that provider to collect current data |
| GITHUB_TIME_API_TOKEN | Configured aggregate endpoint | Token alone insufficient: endpoint and trackingStart must exist |
| METRICS_TOKEN | GitHub Achievements | Required by its explicit missing-token failure guard |

Use repository Settings → Secrets and variables → Actions for custom values. Presence and real scope are not observable from YAML alone. Verify with the minimum permissions needed for the particular query, and review Projects V2 access for Metrics. Do not add retired SUMMARY_GITHUB_TOKEN solely because an old guide mentions it. Pages uses OIDC and built-in credentials.

## Permissions

The audit is contents: read with checkout credentials disabled. Pages build declares contents read and disables checkout credentials; the dependent deploy job alone has contents/actions read and pages/id-token write. Header declares contents write and actions read. Other publishers declare contents write. Separate upstream checkouts for Metrics and City explicitly disable persisted credentials. Direct action pins, Docker digest and upstream source pins identify code versions but do not guarantee transitive safety.

## Handling incidents

Do not print secret values while diagnosing configuration. Revoke/rotate exposed credentials, inspect workflow access and logs, review affected outputs, and report privately per [security policy](../../SECURITY.md). Review public snapshot field scope before sharing; never treat successful authentication as permission to publish private activity.
