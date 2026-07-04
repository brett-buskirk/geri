# Security Policy

## Supported Versions

| Version | Supported |
|---------|-----------|
| 0.x     | Yes       |

## Reporting a Vulnerability

Please do **not** file a public GitHub issue for security vulnerabilities.

Report them privately via [GitHub's private vulnerability reporting](https://github.com/brett-buskirk/geri/security/advisories/new).

Include:
- A description of the vulnerability
- Steps to reproduce
- Potential impact

You'll receive a response within 48 hours. Valid reports will be credited in the release notes unless you prefer anonymity.

## Scope

geri is a **read-only** CLI — v0.1 hunts and reports; it never mutates a repo or its settings. Key considerations:

- **No secrets stored** — geri reads your existing `gh` CLI authentication and uses it only for the API calls each command describes (`gh auth status` shows what's active). It writes nothing but its own config file (`~/.config/geri/config`, written by `geri init`) and never touches repo content, settings, or GitHub Actions secrets.
- **Local file reads only within your estate** — `deps`/`actions` scan local files (`.github/dependabot.yml`, dependency manifests, `.github/workflows/*.yml`) under `$GERI_ROOT`, bounded to a shallow depth; no execution of anything found in those files.
- **No write scopes required** — every `gh api`/`gh search` call geri makes is a read (`GET`) request. If your `gh` token has write scopes for other tools, geri never exercises them.
