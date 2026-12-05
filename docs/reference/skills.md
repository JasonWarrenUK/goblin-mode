← [Wiki home](../README.md)

# Skills

Skills are the largest single category in this repo: 56 of them, living at `skills/<name>/SKILL.md`. They split into two families with different triggers, different frontmatter shapes and different jobs.

For the full generated list with descriptions, see **[skills/README.md](../../skills/README.md)** (regenerated from frontmatter, see [below](#regenerating-the-index)); this page deliberately doesn't duplicate its rows.

## Command skills vs. role skills

| | Command skills (29) | Role skills (13, and 1 switched off) | Model-invocable command skills (13) |
|---|---|---|---|
| **Invoked by** | `/skill-name`: explicit, manual | Claude's judgement of `when_to_use`, a `paths:` gate, a [rule](rules.md) or a line in `CLAUDE.md` | Either: same shape as command skills but Claude can also self-invoke |
| **Frontmatter flag** | `disable-model-invocation: true` | `user-invocable: false` | `disable-model-invocation: false`, with a comment explaining why |
| **Naming** | `Group: Action` Title Case (`"PR: Create"`, `"Web: Design"`) | `Family: Name` Title Case (`"Stack: Cypher"`, `"Role: Domain Modeller"`) in a `clod-<family>-<name>` directory | Same as command skills |
| **Purpose** | Repeatable workflows you consciously reach for | Domain knowledge that should colour every relevant response, whether or not you thought to ask | A workflow another skill needs to call into, or a moment Claude sees first, behind the skill's own approval gate |
| **Model glyph** | `metadata.glyph`, mirroring `model:` (see below) | None: no `model:` field to signal | `metadata.glyph` |

A command skill Claude may invoke sets `disable-model-invocation: false` and most say why in a comment on that line (`pr-review`, for one, so `next-task-ship`'s self-review can call it). The automatic wrap-up after a unit of work lands is `goblin-seneschal:proclaim-changes`, a plugin skill, which takes the place of `help-whats_new`.

## The runic glyph convention

Every command skill names its model tier twice in frontmatter: the `model:` field and a rune in `metadata.glyph` that mirrors it.

| Glyph | Model | Best for |
|---|---|---|
| `ᚺ` | Haiku | Fast, mechanical: commit messages, status reports |
| `ᛊ` | Sonnet | Balanced: ADRs, doc updates, branch review |
| `ᛟ` | Opus | Thorough: architectural critique, roadmap creation, planning |
| `ᚠ` | Fable | Frontier |

`skill-lint.py` checks each glyph against its model and exits 1 on drift. Two retired conventions tagged the model inside `description`: Greek triples (`𝚫𝚫𝚫`/`ƔƔƔ`/`𝛀𝛀𝛀`) and, before those, runic pairs (`ᚻᛕ`/`ᛇᚤ`/`ᛜᚹ`/`ᚨᛔ`). The `clod-config-skill_conventions` skill keeps both for recognising older material.

## Role skill families

Eleven of the 13 active role skills sort into four directory-prefix families, each with a distinct kind of expertise; the other two are the `asset-conventions` and `web-conventions` skills [below](#command-skill-families-with-a-conventions-skill).

| Prefix | Families | Example |
|---|---|---|
| `clod-approach-*` | How to structure work | `clod-approach-stud`: walking-skeleton scaffolding before real logic; `clod-approach-writing_style` |
| `clod-role-*` | Deep domain knowledge | API design, domain modelling, frontend styling, git workflow, testing |
| `clod-stack-*` | Language/library-specific patterns | Cypher, gum, Svelte |
| `clod-lens-*` | A deliberate lens to apply | Scope discipline |

One more, `clod-role-data_ontologist`, is switched off in [`settings.json`](configuration.md#skill-overrides) and listed apart in the index.

Each of these has something fixed pointing at it, so it loads without waiting on judgement:

| Trigger | Skills |
|---|---|
| `paths:` gate in the skill's own frontmatter | `clod-stack-svelte`, `clod-role-frontend_styler` |
| Path-scoped [rule](rules.md) | `clod-role-api_designer`, `clod-role-testing_obsessive`, `clod-role-domain_modeller`, `clod-stack-cypher` |
| Named in [`CLAUDE.md`](../../CLAUDE.md) | `clod-approach-writing_style`, `clod-role-api_designer`, `clod-role-domain_modeller` |
| Preloaded into an agent (`skills:` in its frontmatter) | `clod-role-domain_modeller`, by `implementation-planner` |

The rest (`clod-approach-stud`, `clod-lens-scope`, `clod-role-git_manager`, `clod-stack-gum`) wait on Claude's judgement of `when_to_use`.

## Command skill families with a conventions skill

Three command families share one knowledge skill that every member loads first, so the shared ground is written once:

| Family | Conventions skill | Members |
|---|---|---|
| `asset-*` | `asset-conventions`: output layout, project type detection, theme resolution, the capture naming rule, the quality gate | `asset-shot`, `asset-demo`, `asset-still`, `asset-card`, `asset-pdf` |
| `artefact-*` | `artefact-conventions`: location, aesthetic reuse or interview, the shared design rules | `artefact-audit`, `artefact-intro`, `artefact-playground`, `artefact-research` |
| `web-*` | `web-conventions`: how every design task starts (collate, gaps, rounds), what it produces, the observation store contract, shelving; carries `principles.md` and the dev util artefact library as sidecars | `web-design` (scope, roadbook waypoint or interview into a wireframe), `web-review` (passes over a logger), `web-check` (the principles check, three modes), `web-walkthrough` (sign-off capture) |

## `when_to_use` vs `description`

Every skill's frontmatter carries both a `description` (what it does) and a `when_to_use` (the concrete trigger moment); the canonical shape is `library/configs/examples/skill-frontmatter.yaml`. Splitting the two serves both readers: `description` answers "what is this" for a human scanning the index; `when_to_use` gives the model (and a human deciding whether to invoke a command skill) a concrete trigger to pattern-match against, in the same spirit as the `argument-hint` field already used across command skills.

## Regenerating the index

`skills/README.md` is generated, not hand-written: its own header says so. Run this after adding, renaming or re-describing any skill:

```bash
python3 ~/.claude/library/scripts/gen-skills-index.py
```

Add `--check` to verify the index is current without writing (exits 1 if stale: useful in a local pre-commit hook). The result depends on the untracked `settings.json`, so it passes only where `skillOverrides` match those of the machine that last wrote the index; CI has no such file. It reads every `SKILL.md`'s frontmatter, classifies each into command / model-invocable / role by its invocation flags, and rebuilds all three tables, so descriptions, models and counts can't silently drift.

It also reads `skillOverrides` from `settings.json`. A skill set to `off` leaves the three tables and their counts and is listed under "Switched Off"; a clone with no `settings.json` lists every skill as active. The root README's counts table comes from the same run, with rows for switched-off skills and for [rules](rules.md) when there are any.

## Skills vs Agents

| | Command skills | Role skills | [Agents](agents.md) |
|---|---|---|---|
| **Triggered by** | Slash command (explicit) | Keywords / paths (automatic) | Claude's judgement (delegated) |
| **Complexity** | Structured steps | Static reference | Dynamic investigation |
| **Context cost** | Full file on invoke | Description at start; full file on trigger | Description only (runs as sub-process) |
| **User action** | You invoke it | None: loads silently | Claude delegates to it |
| **Memory** | None | None | Can persist across sessions |

Knowledge skill: create one when Claude's default advice is generically wrong for your stack (Svelte 5 runes vs. the Svelte 4 patterns Claude defaults to, say). Command skill: create one when you've given Claude the same multi-step instruction more than twice. Agent: create one when the workflow needs autonomous investigation, not just a fixed template.

---
← [Wiki home](../README.md) · [Agents](agents.md) · [Library](library.md) · [Glossary](../glossary.md)
