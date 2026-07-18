# geri

The hunter of your GitHub estate — outdated deps, security advisories, and drift, run down in one sweep.

<p align="center">
  <img src="docs/geri-hunt.png" alt="geri hunt — a combined security &amp; freshness sweep across the estate" width="700">
</p>

In Norse myth Odin keeps two ravens, [`huginn`](https://github.com/brett-buskirk/huginn) (thought)
and [`muninn`](https://github.com/brett-buskirk/muninn) (memory) — both read-only, reporting the
estate's present and past. He also keeps two wolves, and the wolves have teeth. **Geri is the
hunter.** It roams the whole estate and runs down what's dangerous or stale — open security
advisories, outdated dependencies, supply-chain drift — aggregated across every repo in one sweep.
Dependabot works one repo at a time; geri gives you the estate-wide picture at a glance. Geri's
sibling **freki** is the one that removes things.

> **v0.1 is a read-only scout** — it hunts and reports; it doesn't fix. All four hunting
> commands (`alerts`/`deps`/`actions`/`hunt`) are built; see the [Roadmap](ROADMAP.md) for
> what's left before v1.0.

## Install

Requirements: `bash`, `git`, [`gh`](https://cli.github.com) (authenticated), `jq`.

```bash
git clone git@github.com:brett-buskirk/geri.git ~/github-repos/geri
ln -s ~/github-repos/geri/geri ~/.local/bin/geri   # ~/.local/bin must be on your PATH
geri init                                          # write a config with detected defaults
```

`geri` hunts the repos in **`$GERI_ROOT`** (default `~/github-repos`).

> Already run `huginn init`? Geri falls back to `~/.config/huginn/config`'s `HUGINN_ROOT` /
> `HUGINN_OWNER` / `HUGINN_FAMILY` when its own `GERI_*` config is unset — a huginn user gets a
> working geri with zero setup.

## Commands

```
hunt
  alerts [repo] [--flat]  open Dependabot security alerts, estate-wide
  deps [repo]            outdated dependencies across the estate
  actions [repo]         GitHub Actions pinned to a moving tag / outdated
  hunt [--md]            combined summary — alerts · deps · actions
configure
  init [--force]         write a geri config with detected defaults
  help                   this menu
```

Run **`geri <command> help`** for details and options on any command. For a one-page reference to
every command, option, and behavior, see the [**cheat sheet**](CHEATSHEET.md).

## How it works

- **Derive, don't store** — every command is computed fresh from the GitHub API via `gh` (plus a
  bounded local scan for `deps`/`actions`). No database, no cache — the same ethos as huginn/muninn.
- **Reuses huginn's estate model and exemptions** — the estate is every directory under
  `$GERI_ROOT` containing a `.git`; a repo exempt from huginn (`exemptions.json` +
  `HUGINN_FAMILY`) is exempt from the hunt too.
- **Aggregates Dependabot, doesn't reimplement it** — `alerts`/`deps` surface what Dependabot has
  (or hasn't) already found across every repo; geri doesn't recompute per-package version
  staleness itself.
- **Most-severe/most-behind first** — `alerts` sorts by severity, `deps` update PRs by age, and
  `actions` by how many major versions behind (or flags an unversioned branch/channel ref as the
  riskiest case).
- **Respects `NO_COLOR`** and non-TTY output.

## Configuration

Settings resolve **environment variable → config file → smart default**. Run `geri init` to write a
config with detected defaults, then edit it. Config file:
`${XDG_CONFIG_HOME:-~/.config}/geri/config` (override with `GERI_CONFIG`).

| Key / env var | Default | Purpose |
|---|---|---|
| `GERI_OWNER` | your `gh` login (or huginn's) | GitHub owner of the estate repos |
| `GERI_ROOT` | `~/github-repos` (or huginn's) | directory of repos to hunt |
| `GERI_FAMILY` | _(none, or huginn's)_ | space-separated repos to exclude, merged with `exemptions.json` |
| `GERI_CONVENTIONS` | `repo-conventions` (or huginn's) | dir under `GERI_ROOT` with `exemptions.json` |

If `~/.config/huginn/config` exists and the matching `GERI_*` value is unset, geri falls back to
huginn's `HUGINN_ROOT`/`HUGINN_OWNER`/`HUGINN_FAMILY`/`HUGINN_CONVENTIONS`.

## Security

geri is read-only and stores nothing beyond its own config file. See [SECURITY.md](SECURITY.md)
for scope and how to report a vulnerability.

## License

[MIT](LICENSE) © 2026 Brett Buskirk
