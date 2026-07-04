# Roadmap

_What's planned for geri — check items off as they ship. Mirrors the phased plan in [CLAUDE.md](CLAUDE.md)._

## v0.1.0 — Scaffold
- [x] Dispatcher (`geri <command>`, two-level help)
- [x] Config, env → file → smart default, falling back to huginn's config when unset
- [x] Estate model + `is_exempt` reuse (huginn's `exemptions.json` + `HUGINN_FAMILY`)
- [x] Grouped help (`geri help`, `geri <command> help`)

## v0.2.0 — `alerts`
- [x] Open Dependabot security alerts aggregated across the estate, most-severe first

## v0.3.0 — `deps`
- [x] Outdated dependencies / open Dependabot version-update PRs across the estate

## v0.4.0 — `actions` + `hunt`
- [x] GitHub Actions pinned to a moving tag or outdated, estate-wide
- [x] `hunt` — combined summary across alerts/deps/actions, with `--md` briefing

## v0.5.0 — CI & docs
- [x] `shellcheck` gate in CI
- [x] Consolidated README
- [x] `SECURITY.md`

## v1.0.0 — Release
- [ ] Symlink install to `~/.local/bin/geri`
- [ ] Tagged `v1.0.0`, Definition of Done met

## Deferred (not before v1.0)
- [ ] Teeth — `geri deps --open-prs`, `geri actions --pin`
- [ ] `--json` output
- [ ] CodeQL alert aggregation
- [ ] License / compliance hunting
- [ ] Going public (flip visibility + secret scanning)
