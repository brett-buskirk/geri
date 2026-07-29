# Changelog

All notable changes to geri are documented here. The format is based on
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to
[Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- **`CHEATSHEET.md`** — a one-page reference to every command, alias, option, and behavior, linked from
  the README.

### Fixed
- `alerts`/`hunt` — a `gh api .../dependabot/alerts` call that comes back completely empty (as opposed
  to a JSON error object, e.g. a total `gh` failure) is now counted as "unavailable" instead of being
  silently misread as zero alerts while spewing `integer expression expected` errors to stderr.
- `hunt` now warns on an unknown flag (`ignoring unknown option: …`) like every other command, instead
  of silently ignoring it.

## [1.0.0] - 2026-07-04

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
- `geri actions` — third-party GitHub Actions pinned to a moving tag instead of a commit SHA,
  or pinned to a tag behind the action's latest release; a ref that isn't version-shaped
  (`@main`, `@beta`) is flagged as tracking a branch/channel.
- `geri hunt` — the combined "what needs running down" summary across alerts/deps/actions,
  per repo, with an estate headline; `--md` emits a shareable Markdown briefing.
- `shellcheck` CI gate (`.github/workflows/ci.yml`), a `SECURITY.md`, and a consolidated README.

### Fixed
- Removed dead `SELF`/`HERE` and unused `M` (magenta) variables carried over from huginn's
  template; silenced the two expected `shellcheck` warnings (dynamic config sourcing, and the
  deliberate color-in-format-string style shared with huginn/muninn) with scoped directives.
