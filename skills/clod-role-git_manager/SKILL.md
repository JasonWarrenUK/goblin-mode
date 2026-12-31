---
name: "Role: Git Manager"
description: "Git workflow: branch management, commit conventions, PR patterns, conflict resolution."
when_to_use: "When a git operation needs judgement beyond a single command: resolving a conflict, deciding a branch/commit strategy or a workflow question not covered by the branch-* and commit-* command skills."
user-invocable: false
metadata:
  family: clod-role
  goblin-spinner: tending the branches|minding the history|resolving conflicts
allowed-tools:
  - Read
  - "Bash(git:*)"
---

# Git workflow

House conventions for branches and commits. Mechanical how-to is in the supporting files.

## Branch naming

CLAUDE.md 8.6 is authoritative: `feat/`, `fix/`, `enhance/`, `refactor/`, `types/`, `perf/`, `styles/`, `layout/`, `test/`, `docs/`, `config/`, `chore/`, `ci/`, `deps/`, `hotfix/`, `spike/`, `agents/`. All lowercase, hyphens between words, imperative mood.

- Describe the work: `feat/calculate-user-stats`, never `feat/stats` or `fix/bug`.
- Imperative mood: `add-dashboard`, never `adding-dashboard`.
- No ticket numbers.

### Choosing a prefix

Use the branch's primary purpose. A feature that needs some refactoring is still `feat/`; a fix that needs tests is still `fix/`.

| The branch | Prefix |
|---|---|
| Adds new functionality | `feat/` |
| Fixes something broken | `fix/`, or `hotfix/` if critical |
| Improves something that works | `enhance/` |
| Restructures code without changing behaviour | `refactor/` |
| Only changes type definitions | `types/` |
| Improves performance | `perf/` |
| Changes how it looks: colours, fonts, spacing, borders, shadows, theme variables | `styles/` |
| Changes structure on the page: grid, flexbox, breakpoints, positioning | `layout/` |
| Is documentation | `docs/` |
| Is tests | `test/` |
| Changes dependencies, config, build or agents | `deps/`, `config/`, `agents/` |
| Changes CI/CD | `ci/` |
| Is research or an experiment | `spike/` |
| Is maintenance or cleanup | `chore/` |

### Breaking changes

Start the description with `breaking-`: `feat/breaking-api-redesign`, `refactor/breaking-rename-core-types`. The type stays first and `git branch | grep breaking` finds them all.

See [breaking-changes.md](breaking-changes.md) for the full detection reference: what counts as breaking across APIs, types, schema, HTTP endpoints, config and component props.

## Commit messages

```text
<type>(<scope>): <subject>

<body>

<footer>
```

- **Type**: `feat`, `fix`, `docs`, `refactor`, `test`, `chore` (CLAUDE.md 8.1)
- **Scope**: component or module affected (optional)
- **Subject**: 50 characters at most, lowercase start, imperative mood, no full stop
- **Body**: what changed and why, wrapped at 72 characters (optional)
- **Footer**: `BREAKING CHANGE:` and issue references (optional)

**House rules**: British spelling, no em dashes, no Oxford commas. The global `commit-msg` git hook (`~/.claude/hooks/commit-msg`) rejects a message that breaks them and prints one `L<n> <rule>: <excerpt>` line per hit; the retry contract (rewrite once, then stop, never `--no-verify`) is in the `commit-one` skill.

**One logical change per commit, committed often.** An endpoint, its tests and its docs are three commits.

## Additional resources

- [lifecycle-and-review.md](lifecycle-and-review.md): branch creation/update/cleanup, PR checklist and description template, merge strategy trade-offs, conflict resolution
- [lazygit-and-advanced.md](lazygit-and-advanced.md): LazyGit key bindings and workflows, stash/cherry-pick/bisect/reflog
- [breaking-changes.md](breaking-changes.md): the full breaking-change detection reference (APIs, types, schema, HTTP endpoints, config, component props) backing CLAUDE.md §8.5
