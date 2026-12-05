← [Wiki home](../README.md)

# Configuration

Three layers govern behaviour, in ascending order of specificity: [`CLAUDE.md`](../../CLAUDE.md) (what to *do*), `settings.json` (what's *allowed*, and harness options) and skill/agent frontmatter (per-invocation overrides). Path-scoped [rules](rules.md) extend the first layer for particular files. This page covers `settings.json`; for `CLAUDE.md`'s role see [Architecture](../architecture.md).

## `settings.json` vs `settings.local.jsonc`

There are two permission files, deliberately:

- **`settings.json`**: the file Claude Code actually reads, described below. **Gitignored as of 15 August 2026** (`chore: untrack settings`), no longer committed. Edits to it require explicit approval (`permissions.ask` holds `Edit(~/.claude/settings.json)`) and every change is snapshotted to `~/.claude/backups/settings.json.backup.<epoch-ms>` by the `settings-backup.sh` hook, since there's no longer a git history to fall back on if it gets clobbered.
- **`settings.local.jsonc`**: a JSONC (JSON-with-comments) *source of truth* for `settings.local.json`, which Claude Code also reads but which isn't valid JSON if hand-annotated. The [`settings-sync.sh`](hooks.md) hook strips comments and trailing commas from the `.jsonc` and writes `.json` at every session start. **Edit the `.jsonc`, never the `.json` directly**: it gets overwritten.

## Model

```json
"model": "opus",
"advisorModel": "opus",
"effortLevel": "high"
```

The default session model is **Opus**. Skills and agents override this per-invocation via their own `model:` frontmatter field (see [Skills](skills.md#the-runic-glyph-convention)); the session default only applies to the main conversation loop. `advisorModel` picks the model that answers when Claude calls the advisor tool, and `effortLevel` is the default effort for any model with no saved level of its own.

## Permissions

```json
"permissions": { "allow": [...86 rules...], "deny": [], "ask": ["Edit(~/.claude/settings.json)"], "defaultMode": "auto" }
```

`defaultMode: auto` runs without routine permission prompts. Read-only actions and edits inside the working directory go ahead; everything else is reviewed by a background classifier before it runs, and the classifier blocks what it judges risky. The `autoMode` block tells that classifier which repositories, buckets and domains to trust.

The 86 `allow` rules pre-approve routine read operations (`cat`, `grep`, `find`, `git log/status/diff/show`, `gh pr/issue view`), common git write operations (`add`, `commit`, `push`, `fetch`), the Playwright browser tools and a handful of one-offs. The one `ask` rule forces a prompt on any edit to `settings.json` itself.

## Worktree

```json
"worktree": { "baseRef": "fresh" }
```

Controls what a new worktree branches from: `fresh` rather than the currently checked-out branch, so worktrees don't inadvertently carry uncommitted context from wherever the main tree happened to be. See [CLAUDE.md §8.7](../../CLAUDE.md) for worktree workflow rules.

## Status line

```json
"statusLine": { "type": "command", "command": "bunx -y ccstatusline@latest", "refreshInterval": 10, ... }
```

Delegates to the [ccstatusline](https://www.npmjs.com/package/ccstatusline) package, with `refreshInterval` set to 10.

## Enabled plugins

`enabledPlugins` lists installed marketplace plugins and whether each is active.

| Marketplace | On | Off |
|---|---|---|
| `claude-plugins-official` | `typescript-lsp`, `hookify`, `playwright`, `context7` | `frontend-design`, `feature-dev`, `plugin-dev`, `claude-md-management`, `claude-code-setup`, `skill-creator`, `playground`, `code-simplifier`, `pyright-lsp`, `discord` |
| `goblin-mode` (this repo's [`marketplace/`](../../marketplace/)) | `goblin-jester`, `goblin-seneschal`, `goblin-scout`, `goblin-warband` | |
| `foundry` | `vhs-recorder` | `copywriter` |
| `builtin` | `cc-plugin-you-should-know` | |
| `understand-anything` | | `understand-anything` |
| `synced` | | `design`, `roadmap` |

`extraKnownMarketplaces` registers three non-default marketplace sources: `foundry`, `understand-anything` and `visual-explainer-marketplace`. The last has no plugin installed from it.

## Skill overrides

```json
"skillOverrides": {
  "clod-role-data_ontologist": "off"
}
```

Each key is a skill's directory name. `off` hides the skill from Claude and from the `/` menu while its folder stays on disk, and a hidden skill refuses to load by name. The other values are `on`, `name-only` and `user-invocable-only`; plugin skills are not affected by this key.

One skill is off. The data ontologist's store-choice table moved into `clod-role-domain_modeller`, and its folder stays because that skill and `clod-stack-cypher` both point at its detail files. [`gen-skills-index.py`](skills.md#regenerating-the-index) reads this key and lists the skill under "Switched Off" in the skills index.

## Personality knobs

A few settings exist purely for tone, matching the [goblin-mode](../../README.md) identity:

- `outputStyle: british-dev-goblin`: selects the persona in [`output-styles/`](../../output-styles/british-dev-goblin.md).
- `spinnerVerbs`: replaces the default "thinking…" spinner text with a 20-item rotation (`sKiTtErInG`, `hOaRdInG`, `cAcKlInG`, …) in alternating-caps.
- `skillListingBudgetFraction: 0.03`: caps how much of the context window skill descriptions can occupy at session start (3%), keeping the [context-window discipline](../architecture.md#context-window-cost) actually enforced rather than aspirational.

## Everything else

`hooks` has [its own page](hooks.md). `syntaxHighlightingDisabled`, `alwaysThinkingEnabled`, `autoUpdatesChannel`, `tui`, `showThinkingSummaries`, `theme`, `verbose`, `preferredNotifChannel`, `autoCompactEnabled`, `autoDreamEnabled`, `inputNeededNotifEnabled`, `agentPushNotifEnabled`, `attribution`, `crossSessionInbound`, `dialogExpiry`, `respondToBashCommands`, `switchModelsOnFlag`, `todoFeatureEnabled`, `voice`, `voiceEnabled`, `env`, `pluginConfigs`, `feedbackDrafts`, `feedbackSurveyState` and the `skip*PermissionPrompt`/`skipWorkflowUsageWarning` flags are standard Claude Code harness options; see the [settings reference](https://code.claude.com/docs/en/settings-reference) for current semantics rather than trusting this page to stay in sync with them.

---
← [Wiki home](../README.md) · [Hooks](hooks.md) · [Skills](skills.md) · [Rules](rules.md) · [Architecture](../architecture.md)
