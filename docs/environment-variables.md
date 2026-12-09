# Environment and credential names

This reference records names and boundaries, not credential values or confirmation that a secret is configured. Consult the current workflow YAML before supplying any credential. The root [.env.example](../.env.example) is a names-only example, not an automatic dotenv loader.

| Name | Scope |
| --- | --- |
| GITHUB_TOKEN | GitHub-supplied Actions token; effective permissions depend on the job |
| PROFILE_GITHUB_READ_TOKEN | Optional configured GitHub source collection |
| WAKATIME_API_KEY | Optional authenticated aggregate coding-time collection |
| GITHUB_TIME_API_TOKEN | Optional GitHub Time integration |
| METRICS_TOKEN | Relevant achievement/metrics workflow |
| PROFILE_BROWSER_MODULES | Path to isolated Playwright node_modules for browser checks |
| PYTHONPATH | Temporary Python dependency target in the audit |
| RUNNER_TEMP | Runner scratch/evidence directory |
| GITHUB_SHA | CI revision metadata |

The publisher configures the authorized Git author and committer metadata internally. That identity is not a credential and does not grant write permission. Do not copy a publisher's environment into unrelated local scripts.

## Local setup and CI

Public local website preview and cached source rendering do not require live provider tokens. Use an isolated environment for live testing, with only the relevant permissions. GitHub Actions secrets are configured through repository settings; a missing secret can yield pending_setup or not_configured according to the collector. Never create an artificial observation to replace missing access.

## Disclosure boundary

No private token may be passed to Vite client variables, rendered into SVG, logged, attached to a release or committed in a .env file. Check public artifact contents and redact errors. If a secret is exposed, revoke it at its issuer and follow [security policy](../SECURITY.md). A public WakaTime URL or account identifier is not proof of authenticated data collection.

## Maintenance

When adding a variable, identify its consumer, optionality, permission, failure behavior, local use and release exclusion. Update the example and workflow documentation together. Full provider-specific configuration will be documented in R04.
