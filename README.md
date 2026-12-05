# ~~Claude Code~~ <sup><ins>`goblin mode`</ins></sup> <!-- rumdl-disable-line MD033 -->

![Goblin Mode](assets/goblin-mode.png)

> [!CAUTION]
> 50% useful tool/teaching resource for agentic coding, 50% externalised temper tantrum.

**Goblin Mode** is a permanently-in-flux configuration system (skills, agents, hooks) built by one developer to solve problems they actually had. Every skill traces back to a specific friction point; the hooks enforce habits that were being skipped.

> [!NOTE]
> This setup is specific to one developer's workflow (and brain). If you're building your own, the **process** transfers; the specifics should be yours. Start with [Building Your Own](docs/guides/building-your-own.md).

---

## What's In Here

<!-- gen-skills-index: counts start (do not hand-edit; run gen-skills-index.py) -->
| Component     | Count | What it does |
|----------------|-------|--------------|
| **Skills (command)** | 29 | Slash commands you invoke (e.g. `/commit-one`) |
| **Skills (role)**    | 13 | Ambient knowledge that loads automatically when relevant |
| **Skills (model-invocable command)** | 13 | Command skills the model can also self-invoke |
| **Skills (switched off)** | 1 | Still on disk, hidden by `skillOverrides` in `settings.json` |
| **Agents**     | 10 | Autonomous sub-processes for multi-step work |
| **Rules**      | 3 | Instructions scoped to file paths, loaded when a matching file is touched |
| **Hooks**      | 7 global + 0 project-level | Scripts triggered by git and session events |
<!-- gen-skills-index: counts end -->

These counts are written by `gen-skills-index.py`, not hand-maintained: the skill rows come straight from its own classification, so they cannot drift from [skills/README.md](skills/README.md) the way they used to. Agents, rules and hooks are counted the same way at generation time. See [Keeping this wiki honest](docs/README.md#keeping-this-wiki-honest).

---

## Quick Start

1. **Read [CLAUDE.md](CLAUDE.md)**, the behaviour file loaded every session: tone, code conventions, git workflow.
2. **Browse [docs/README.md](docs/README.md)**, the documentation wiki: architecture and a reference page per subsystem.
3. **Browse [skills/README.md](skills/README.md)**, the full generated index of every skill.

## Directory Guide

| Directory | What's there |
|---|---|
| [`CLAUDE.md`](CLAUDE.md) | The behaviour file: technical profile, communication rules, code conventions, git workflow, security defaults. Loaded every session. |
| [`skills/`](skills/) | Command skills (invoked with `/name`) and role skills (load automatically). See [Skills reference](docs/reference/skills.md). |
| [`agents/`](agents/) | Autonomous multi-step workflows Claude delegates to. See [Agents reference](docs/reference/agents.md). |
| [`rules/`](rules/) | Path-scoped instruction files: each loads when a matching file is touched and points Claude at a role skill. See [Rules reference](docs/reference/rules.md). |
| [`hooks/`](hooks/) | Scripts on git/session events. See [Hooks reference](docs/reference/hooks.md). |
| [`library/`](library/) | Shared references, templates, scripts and config examples used by skills. See [Library reference](docs/reference/library.md). |
| [`output-styles/`](output-styles/) | Persona layer; `british-dev-goblin.md` is set at user level in `settings.json` with `keep-coding-instructions: true`, so it sits on top of Claude Code's built-in engineering instructions rather than replacing them. Voice only: the rules live in `CLAUDE.md` §3. |
| [`docs/`](docs/) | This wiki: architecture, per-subsystem reference, guides and design history. |
| [`marketplace/`](marketplace/) | Plugins served from the repo's own marketplace: the goblin-scout plugin (skills, CLI and the `/scout-waypoints` pane; hand-maintained, the only copy of the roadbook system) and the mods, code that runs inside Claude Code and draws in the terminal. See [Mods reference](docs/reference/mods.md). |

For the full picture (how the layers fit together, what each costs to load and the deterministic-half pattern behind several skills) see **[Architecture](docs/architecture.md)**.

---

## Building Your Own

The full guide is at [docs/guides/building-your-own.md](docs/guides/building-your-own.md). The short version: respect the context window, start from friction rather than speculation, encode decisions rather than preferences and let it grow one problem at a time.

---

## Documentation Index

| Page | Description |
|---|---|
| [Documentation wiki](docs/README.md) | Full index; start here for anything beyond this README |
| [Architecture](docs/architecture.md) | How the layers fit, context-window cost, the deterministic-half pattern |
| [Skills](docs/reference/skills.md) · [Rules](docs/reference/rules.md) · [Agents](docs/reference/agents.md) · [Hooks](docs/reference/hooks.md) · [Library](docs/reference/library.md) · [Configuration](docs/reference/configuration.md) | Per-subsystem reference |
| [Building Your Own](docs/guides/building-your-own.md) | Transferable process for building your own setup |
| [Glossary](docs/glossary.md) | Vocabulary specific to this config |

---

## Licence

The plugins under `marketplace/` are zlib-licensed, each with its own `LICENSE`: use them, change them and redistribute them for anything; don't claim you wrote the originals, and mark altered versions as altered. Nothing else in this repo carries a licence.
