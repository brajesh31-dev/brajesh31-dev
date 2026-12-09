# Installation and local preview

## 1. Choose the task

Viewing the checked-in profile requires Git or a browser and a Markdown/SVG viewer; no package installation is required. Running the Developer Universe application requires Node and npm. Reproducing the profile generators requires Python. Live collection may require provider credentials, but offline rendering and local website preview do not require them. The current documentation programme protects the root README: perform generation experiments only in a disposable checkout.

| Task | Environment |
| --- | --- |
| Browse profile and local artwork | Git, browser, Markdown and SVG support |
| Run website | Node 22 (current CI), npm, checked-in world lockfile |
| Generate cached profile | Python 3.10+ as documented by section guide |
| Avatar refresh / image operations | Pillow 13.0.0 in current audit setup |
| Browser verification | Playwright 1.65.2 and Chromium in current workflow |
| Live source collection | Optional configured provider tokens and network |

Versions above describe the inspected source configuration, not a guarantee of every platform or future dependency release.

## 2. Clone and inspect

```sh
git clone https://github.com/brajesh31-dev/brajesh31-dev.git
cd brajesh31-dev
git status --short
git rev-parse HEAD
```

Open README.md and representative original or generated images directly. Current generated images are under profile-system/generated/, not the retired output/ or profile-3d-contrib/ directories. A local Markdown renderer may differ from GitHub's HTML restrictions, theme selection and external image caching.

## 3. Website development

```sh
cd world
npm ci
npm run dev
# In a separate invocation, after stopping the dev server:
npm run build
npm run preview
```

Use the URL printed by Vite; the repository base is /brajesh31-dev/. Do not assume a fixed port. The build command performs TypeScript compilation followed by Vite build. Do not commit node_modules or temporary browser evidence. Inspect the deployed website through the actual Pages URL and distinguish it from the development preview.

## 4. Generator development in a disposable copy

From the repository root, inspect the owning generator before running it. For example, the header documentation defines a cached full generation and live mode:

```sh
python3 -B profile-system/generators/sections/header/generate.py
python3 -B -m unittest discover -s profile-system/validation/tests/header -v
```

These commands can write generated output, public data, documentation and managed README content. Do not run them in a protected working checkout during R03. Do not run publish-header.sh locally: it is intended for disposable CI and includes git reset and publication.

For repeat generation, use the exact isolated setup in the repository audit. The CI installs Pillow with a temporary target path and sets PYTHONPATH; it does not require committing a virtual environment. See [regeneration](../profile-system/documentation/maintenance/regeneration.md).

## 5. Browser tooling

The current audit installs Playwright into an isolated runner directory, then installs Chromium and its system dependencies. The browser scripts consume PROFILE_BROWSER_MODULES pointing at that node_modules directory. Reproduce the workflow setup rather than treating the website's npm scripts as the entire test suite. Some OS packages require administrator permission; use an approved environment.

## 6. Provider credentials

See [.env.example](../.env.example) and [security](../SECURITY.md). GitHub supplies GITHUB_TOKEN within Actions according to permissions. Optional source token names include PROFILE_GITHUB_READ_TOKEN, WAKATIME_API_KEY, GITHUB_TIME_API_TOKEN and METRICS_TOKEN for relevant workflows. No secret value is required to view this public repository. A public WakaTime profile URL is not an API token. Never pass private credentials to a browser environment variable.

## 7. Troubleshooting

If installation fails, record the exact revision, Node/Python version, lockfile state and redacted error. If a graphic is missing, check case-sensitive paths, manifest and ownership before regenerating. If a provider fails, retain the documented observation state rather than fabricating a value. For browser verification use actual local build output. See [development](development.md) and [support](../SUPPORT.md).
