# Changelog

All notable changes to geri are documented here. The format is based on
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to
[Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- Initial scaffold.
- `geri` dispatcher: config resolution (env → file → smart default, falling back to huginn's
  config), estate model + `is_exempt` reuse, `init`, and grouped two-level help.
- `geri alerts` — open Dependabot security alerts aggregated across the estate, most-severe
  first, grouped by repo (`--flat` for a single severity-sorted list); repos without Dependabot
  alerts enabled are counted, not treated as an error.
- `geri deps` — outdated dependencies across the estate: repos with a manifest but no
  `.github/dependabot.yml` watching it ("unmonitored"), plus Dependabot's own open
  version-update PRs, oldest first.
