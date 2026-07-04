# CLAUDE.md — Geri Build Handoff
### The estate's hunter — the first of Odin's two wolves

> `huginn new` scaffolded this repo (guardrails, ruleset, labels, the full docs suite, a signed
> genesis commit). This file is the build brief for the agent that builds Geri. Read it top to bottom
> first. **huginn is your reference implementation** — read `~/github-repos/huginn/huginn` and match it.

---

## The concept

Odin keeps two ravens *and* two wolves. The ravens already have code siblings:
[`huginn`](https://github.com/brett-buskirk/huginn) reports the estate's **present** state and
[`muninn`](https://github.com/brett-buskirk/muninn) remembers its **past** — both read-only. The wolves
are the pack with teeth: where the ravens *observe and remember*, the wolves *hunt and act*.

**Geri is the hunter.** It roams the whole `~/github-repos` estate and runs down what's dangerous or
stale — open security advisories, outdated dependencies, and supply-chain drift — **aggregated across
every repo in one sweep.** Dependabot works one repo at a time; huginn `doctor` checks
structure/conventions; Geri gives you the estate-wide **security & freshness** picture at a glance.

v0.1 Geri is a **read-only scout** — it hunts and reports; it doesn't fix (that's Dependabot's job, or
a later Geri phase). Its sibling **Freki** is the one that removes things.

## Scope — v0.1 (read-only, aggregated hunting)

Everything is derived live from the GitHub API via `gh` — no stored state, same "derive, don't store"
ethos as huginn/muninn. Commands:

### `geri alerts`
Open **Dependabot security alerts** across the estate, most-severe first, grouped by repo (or a flat
severity-sorted list). Source: `gh api repos/<owner>/<repo>/dependabot/alerts`. The headline view —
*"where am I exposed, everywhere, right now."*

### `geri deps`
**Outdated dependencies** across the estate — open Dependabot version-update PRs and/or manifest
staleness, per repo. *"What's behind, everywhere."*

### `geri actions`
GitHub Actions **pinned to a moving tag** (`@v4`) instead of a commit SHA, or on an outdated version —
the supply-chain-hygiene gap the conventions call for (repo-conventions §3: pin actions to a SHA). One
estate-wide list.

### `geri hunt`
A combined **"what needs running down"** summary across the above, with an estate headline
(`N alerts · M outdated · K unpinned actions`). Terminal by default; `--md` emits a Markdown briefing
(like `muninn digest --md`) you can act on or hand off.

## Tech & architecture — mirror huginn

**huginn is the reference implementation — read it and match it.** huginn, muninn, geri, and freki
should feel like one four-tool pack.

- **Single Bash script** named `geri`, `set -uo pipefail`. Deps: `bash`, `git`, `gh`, `jq` — nothing else.
- **Dispatcher + two-level help** (`geri help`, `geri <cmd> help`) — copy huginn's structure.
- **Config-driven**, same precedence (env → `~/.config/geri/config` → smart defaults): `GERI_ROOT`,
  `GERI_OWNER`. **Fall back to huginn's config** (`~/.config/huginn/config`'s `HUGINN_ROOT`/`HUGINN_OWNER`)
  when the `GERI_*` value is unset — a huginn user gets a working geri with zero setup (mirror muninn).
- **Reuse huginn's estate model AND its exemptions.** Estate = dirs under `$ROOT` containing `.git`.
  **A repo exempt from huginn is exempt from the wolves too** — read `repo-conventions/exemptions.json`
  (+ the `HUGINN_FAMILY` env var) exactly like huginn's `is_exempt`, and skip those repos. Never hunt
  the profile repo, personal/creative repos, or another agent's repos.
- **Network where it must be.** `alerts`/`deps`/`actions` all go through `gh` — mark them as network in
  help, the way huginn does for `doctor`. Respect `NO_COLOR` and non-TTY output.
- **Read-only in v0.1.** Geri never mutates — no `--apply`. (Teeth come later; see Deferred.)

## Working conventions (non-negotiable)

- **No direct commits to `main`.** Branch → PR (`gh pr create`) → green checks → **stop at the PR and
  let Brett merge** (don't self-merge unless told). Build as a stack of focused PRs, one per command.
- **Signed commits** (Verified); end messages with `Co-Authored-By: Claude Opus 4.8 <noreply@anthropic.com>`.
- **AgentGate runs on every PR** (already scaffolded). Keep `secrets`/`dangerous_patterns` clean.
- **`brett-buskirk` must be the active gh account** (`gh auth switch --user brett-buskirk` if a `/login` flips it).
- **Match huginn's voice** in help + docs — terse, lowercase, a little wry.

## Docs suite

`huginn new` already scaffolded README / LICENSE / CHANGELOG / ROADMAP / CONTRIBUTING. Flesh out the
**README** (lead with the ravens/wolves framing), keep the **CHANGELOG** current, and grow the
**ROADMAP** from the phased plan. Add a **`SECURITY.md`** — Geri reads vulnerability data, and it's
public-facing security tooling (see the recommended docs in repo-conventions).

## Phased plan (each phase → a version milestone; create them when you start)

- **v0.1.0 — Scaffold.** Dispatcher, config (with huginn-config fallback), estate model + `is_exempt`
  reuse, grouped help.
- **v0.2.0 — `alerts`.** The spine: Dependabot security alerts aggregated across the estate.
- **v0.3.0 — `deps`.** Outdated dependencies / open version updates.
- **v0.4.0 — `actions` + `hunt`.** Unpinned/outdated Actions; the combined summary + `--md` report.
- **v0.5.0 — CI & docs.** `shellcheck` gate; consolidated README; `SECURITY.md`.
- **v1.0.0 — Release.** Symlink install to `~/.local/bin/geri`, tagged `v1.0.0`, DoD met.

## Definition of Done

`geri alerts`, `deps`, `actions`, and `hunt` all work against the live estate, respecting exemptions;
`hunt --md` produces a shareable briefing; config-driven with two-level help; docs suite complete;
passes `huginn doctor geri` clean; shipped as **v0.1.0**. Feels unmistakably like huginn's packmate.

## Deferred — Roadmap (do NOT build in v0.1)

- **Teeth** — `geri deps --open-prs` (open update PRs / nudge Dependabot) and `geri actions --pin`
  (auto-pin actions to their current SHA via a PR). The hunter starts *bringing things down*, not just
  spotting them — the natural v0.2+ growth.
- **`--json`** output; **CodeQL** alert aggregation; **license / compliance** hunting.
- **Going public** — like huginn/muninn, flip visibility + enable secret scanning once it's solid.

## Reference repos

- **`~/github-repos/huginn`** — the reference implementation; match its structure, config, `is_exempt`,
  and voice. Inspect the live standard with `huginn conventions`.
- **`~/github-repos/muninn`** — the sibling with the huginn-config fallback and `--md` report patterns
  you'll reuse.
- **`~/github-repos/repo-conventions`** — the estate standard, including `exemptions.json`.
