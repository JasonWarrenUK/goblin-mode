← [Wiki home](../README.md)

# Rules

Rules (`rules/*.md`) are instruction files Claude Code loads beside [`CLAUDE.md`](../../CLAUDE.md). Kept in `~/.claude/rules/`, they apply in every project. A rule with `paths` frontmatter loads only when Claude reads, writes or edits a file matching one of its globs; a rule with none loads at launch with the same priority as `CLAUDE.md`.

Every rule here is path-scoped, and each points Claude at a [role skill](skills.md#role-skill-families) that would otherwise wait on judgement.

## The three rules

| Rule | Fires on | Says |
|---|---|---|
| `api-design.md` | `**/+server.ts`, `**/+server.js`, `**/hooks.server.ts` | Load `clod-role-api_designer` before adding or changing an endpoint |
| `testing.md` | `**/*.test.ts`, `**/*.spec.ts`, `**/tests/fixtures/**` | The test file layout (naming, fixtures, import style), then load `clod-role-testing_obsessive` before writing or restructuring tests |
| `data-model.md` | `**/migrations/**`, `**/*.sql`, `**/*.cypher`, `**/db.ts`, `**/store/**` | Load `clod-role-domain_modeller` when a change adds or alters an entity, a relationship or the shape of stored data; `clod-stack-cypher` for Cypher |

A user-level pattern is matched against paths relative to the session's working directory, so `**/db.ts` finds `src/lib/server/db.ts` in any project.

## A rule or a `paths:` gate

A role skill can carry its own `paths:` frontmatter, as `clod-stack-svelte` and `clod-role-frontend_styler` do. That ties the skill to file identity, which suits Svelte: there is no Svelte work without a `.svelte` file.

API design, testing and domain modelling start earlier. The question "should this be tested?" comes up while writing source, and a schema is argued over before its migration exists; the API and testing skills say as much in a frontmatter comment. A rule gives the skill a file trigger and leaves it listed for the conversation that happens first. [`CLAUDE.md`](../../CLAUDE.md) covers the same two moments in words: §7.3 names the API skill and §10 the domain modeller.

## What a rule cannot see

A rule matches paths and nothing else. PostgreSQL has `.sql` and Neo4j has `.cypher`; MongoDB collections and JSON stores are defined in ordinary source files, so `data-model.md` finds them by conventional location (`db.ts`, a `store/` directory). A project that keeps its stored shapes somewhere else needs a rule of its own in `.claude/rules/`, with exact paths.

## Adding a rule

- One file per trigger in `rules/`, with `paths` as a YAML list of quoted globs. Quote every pattern: a leading `*` is YAML syntax.
- Keep the body to the trigger and the pointer. The skill holds the content; a rule that repeats it costs context twice.
- `[` opens a bracket expression, and a malformed pattern matches nothing.
- Run `python3 ~/.claude/library/scripts/gen-skills-index.py` afterwards: the root README's rule count is generated.

The format is Claude Code's own: see the rules section of its [memory page](https://code.claude.com/docs/en/memory).

---
← [Wiki home](../README.md) · [Skills](skills.md) · [Configuration](configuration.md) · [Architecture](../architecture.md)
