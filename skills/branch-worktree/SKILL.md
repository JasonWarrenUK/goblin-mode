---
name: "Branch: Worktree"
description: "Move this session into a new worktree on a given branch (existing, or new from a base), move into a worktree that already exists, or list and prune worktrees and their leftovers"
when_to_use: "When the user wants this session working on a branch in its own worktree, wants to switch into a worktree that already exists, or wants stale worktrees cleared away. For a read-only map of what worktrees exist, use goblin-seneschal:inspect-chambers."
model: sonnet
effort: medium
metadata:
  glyph: ᛊ
  family: branch
  goblin-spinner: digging a worktree|moving house|checking out
disable-model-invocation: true
allowed-tools: ["Read", "Glob", "EnterWorktree", "ExitWorktree", "Bash(git:*)", "Bash(gh pr list:*)", "Bash(gh pr view:*)", "Bash(du:*)", "Bash(ls:*)", "Bash(~/.claude/library/scripts/checkout-occupied.sh:*)", "Bash(~/.claude/library/scripts/worktree-state.sh:*)", "Bash(~/.claude/library/scripts/worktree-bootstrap.sh:*)", "Bash(~/.claude/library/scripts/stack-status.py:*)"]
arguments: ["action", "branch", "name"]
argument-hint: "new <existing-branch>|<new-branch>:<base> [worktree name] | use [worktree name|branch|path] | prune"
---

# Branch: Worktree

Three jobs: put this session into a new worktree on the right branch, move it into a worktree that already exists, and clear away worktrees nobody needs. The map of what exists lives in goblin-seneschal's `inspect-chambers`; this skill is where the changes happen.

**The session moves with `EnterWorktree`, never `cd`.** A `cd` changes only the shell. The session's working directory, CLAUDE.md, memory and plan files stay pointed at the old checkout, so every later edit and commit silently targets the wrong tree. Every move into a worktree in this skill is an `EnterWorktree` call with `path`; every move out is `ExitWorktree`.

**Reachable worktrees.** What `EnterWorktree` accepts depends on where the session is. On first entry from the main checkout, any path in `git worktree list` works, sibling directories included. Once the session is in a worktree, only paths under `<main checkout>/.claude/worktrees/` work. "Reachable" below means this rule. Never move a worktree to make it reachable unless the user asks.

---

## Step 0: Parse the arguments

`$action` is required and is `new`, `use` or `prune`.

| Call | Meaning |
|---|---|
| `new <existing-branch>` | worktree on a branch that already exists |
| `new <existing-branch> <name>` | the same, with a chosen worktree name |
| `new <new-branch>:<base>` | create `<new-branch>` from `<base>` in a worktree |
| `new <new-branch>:<base> <name>` | the same, with a chosen worktree name |
| `use <target>` | move into a worktree that already exists; `<target>` is its name, its branch or its path (read from `$branch`) |
| `use` | the same, choosing from the existing worktrees |
| `prune` | list worktrees and offer to remove redundant ones |

A branch name never contains `:` (git forbids it in ref names), so one `:` splits the new branch from its base. `<name>` defaults to the part of the branch after its last `/` (`feat/search-bar` gives `search-bar`; a branch with no `/` is used whole). When no name is given, use that default without asking.

Hard stop on invalid input: print the one-line reason and the usage block, run nothing.

| Invalid call | Reason to print |
|---|---|
| `prune` followed by anything | `prune takes no arguments` |
| `use` followed by more than one argument | `use takes one target` |
| `use <target>` where nothing matches (see `use` step 2) | `no worktree matches <target>; to create one: /branch-worktree new <branch>` |
| `new` with no branch | `new needs a branch` |
| `new <branch>` where the branch exists nowhere (not local, not on origin) | `<branch> does not exist; to create it give a base: <branch>:<base>` |
| `new <branch>:<base>` where `<branch>` already exists | `<branch> already exists; drop the :<base> to use it` |
| `new <branch>:<base>` where `<base>` exists nowhere | `base <base> does not exist` |
| a `<name>` outside letters, digits, `.`, `_`, `-` or over 64 characters | `worktree names allow letters, digits, . _ - (max 64)` |

```text
Usage: /branch-worktree new <existing-branch>|<new-branch>:<base> [worktree name]
       /branch-worktree use [worktree name|branch|path]
       /branch-worktree prune
```

Existence checks for `new`, after `git fetch origin`: `git show-ref --verify --quiet refs/heads/<b>` (local) and `refs/remotes/origin/<b>` (remote).

---

## Action: `new`

1. `git fetch origin`, then run the Step 0 existence checks.
2. **Where the branch already lives.** Read `git worktree list --porcelain`.
   - Checked out in a reachable linked worktree: skip creation and hand over to `use` with that path, saying `/branch-worktree use <name>` does this directly.
   - Checked out in the main checkout or an unreachable worktree: stop. Git allows one checkout per branch. Name the path, and offer to switch that checkout to another branch first or to start a new branch from this one.
   - **A layer of a stack lives in the stack's worktree.** For an existing branch, `~/.claude/library/scripts/stack-status.py <branch>`; when its verdict is `linked` and another layer of that stack (`github_stack.entries`) is checked out in a linked worktree, do not add a second one. When that worktree is unreachable, name the path and stop; otherwise hand over to `use` with it and say that `gh stack checkout <pr#>` then `gh stack up`/`down` reach the layer inside it (one worktree per stack: `~/.claude/library/references/stacked-prs.md`, "Worktrees"). When no layer has a worktree yet, carry on and name the new worktree for the stack (`stack-<number>`) rather than the layer, since every layer will share it.
3. **Choose the path.** `<main checkout>/.claude/worktrees/<name>`, where the main checkout is the parent of `git rev-parse --path-format=absolute --git-common-dir`, so the answer is the same from inside a worktree. If the directory exists already, stop: it either holds a different branch or is a leftover for `prune` to clear.
4. **Check the directory is ignored:** `git check-ignore -q .claude/worktrees/<name>`. When it is not, say so and offer to append `.claude/worktrees/` to `.gitignore` (shared) or `.git/info/exclude` (local only); never edit either without approval.
5. **Print the command, then run it.** Valid arguments are the approval; do not ask:
   - Existing local branch: `git worktree add <path> <branch>`
   - Existing only on origin: `git worktree add --track -b <branch> <path> origin/<branch>`
   - New branch: `git worktree add -b <branch> <path> origin/<base>` (the local `<base>` when it has no remote counterpart)
6. **Move the session:** call `EnterWorktree` with `path` set to the absolute worktree path. Then confirm both facts in one line: `pwd` and `git branch --show-current` match what was asked for. If either does not, say so plainly and stop; do not paper over it with a `cd`.
7. **Bootstrap, without asking:** run `~/.claude/library/scripts/worktree-bootstrap.sh <path>`. It symlinks the main checkout's git-ignored `.env*` files and installs dependencies for every tracked lockfile. Relay its lines. Exit 1 means a step failed: name it and carry on, do not retry. Generated files (codegen) are not covered; mention them only if the project's docs call for them.
8. **Close in one line:** the worktree is ready. Starting a trail on a roadbook waypoint, or a push, is not part of this skill; the goblin-scout hook's nudge keeps its own approval gate.

---

## Action: `use`

Moves the session into a worktree that already exists. Creates no worktree and no branch, and needs no `git fetch`.

1. Read `git worktree list --porcelain`. The main checkout is never a target.
2. **Resolve `<target>`** (no target given: skip to step 3), first hit wins: a path equal to a worktree path (absolute, or relative to the current directory); a worktree directory name (the last path segment); a branch name (with or without `refs/heads/`). Several hits at one level: list them and ask with AskUserQuestion. No hit: stop with the Step 0 reason.
3. **No target given:** AskUserQuestion over the reachable linked worktrees, each option showing name, branch and dirty or clean (`git -C <path> status --porcelain`). Leave out the worktree this session is standing in. None left: say so and point at `/branch-worktree new`.
4. **Stop and explain when:**
   - the target is the worktree this session is already in
   - the worktree is `prunable` (its directory is gone); point at `/branch-worktree prune`
   - the worktree is unreachable (outside `<main checkout>/.claude/worktrees/` while the session is already in a worktree); name the path and say a session started in the main checkout, or in that directory, can work there
5. **Another live session:** `~/.claude/library/scripts/checkout-occupied.sh <path>` exiting 1 means another session is working there. Say so and ask before entering.
6. **Move the session:** `EnterWorktree` with `path` set to the absolute worktree path, then confirm `pwd` and `git branch --show-current` exactly as `new` step 6 does.
7. **Bootstrap** as `new` step 7 does, only when `ls -a <path>` shows no `node_modules`, `.venv` or `venv`.

---

## Action: `prune`

1. **Record the start directory first:** `pwd` and `git rev-parse --show-toplevel`, before any other command. That recorded value is the only fact about where this session is standing; a later `pwd` cannot be trusted, because a stray `cd` changes it.
2. **Build the map** exactly as goblin-seneschal's `inspect-chambers` does (its "Always start with the map" section): every worktree with path, branch, dirty or clean, ahead and behind (counted against the PR base for a stacked layer), and which one this session is standing in (from the recorded start directory). Add an **In use** column from `~/.claude/library/scripts/checkout-occupied.sh <path>`: exit 1 means another live Claude session is working there.
   - **Never `cd` while building the map.** Every check uses `git -C <path>` or an absolute path (`du -sh <path>/.venv`, `ls <path>/.env*`). A `cd` into a candidate makes the session look as if it were standing in it.
   - zsh does not word-split an unquoted variable, so `set -- $pair` leaves `$1` holding the whole string. Pass each worktree's path and branch as separate arguments to a function, or make one call per worktree.
3. **Find the candidates**, in two tiers. Removing a worktree never touches its branch, its commits or its PR, so a worktree can be idle while the branch is still live. Both tiers need a clean tree and no other live session in the worktree.
   - **Tier 1, finished:** the branch's PR has merged, or (never PR'd) the branch is merged into the default branch, and the branch is not the base of an open PR (`gh pr list --base <branch>`); a stack layer is never a tier 1 candidate while a child is open. Removal clears the worktree and offers to delete the branch.
   - **Tier 2, idle:** the branch is still live (an open PR or unmerged work) and fully pushed: it has an upstream and `git -C <path> rev-list --count @{upstream}..HEAD` is 0. Removal clears the worktree only and keeps the branch. A branch that is the base of an open PR can be tier 2, since its branch survives; only tier 1 refuses it.
   - Neither tier: a branch with unpushed commits, no upstream or a dirty tree. Say which condition failed.

   Also list, separately, anything that is not a worktree but looks like debris:
   - registered worktrees whose directory is gone (`prunable` in `git worktree list --porcelain`)
   - directories under `.claude/worktrees/` that git does not list
   - inside each candidate and each stray directory, the heavy leftovers by name and size (`.venv`, `venv`, `node_modules`, `dist`, `build`; `du -sh`)
4. **Show the table** with a Tier column and the debris marked. For every tier 2 row add what would be lost: `git -C <path> status --porcelain --ignored` lists ignored files (`.env`, `.venv`, `node_modules`, local databases), which `git worktree remove` deletes without a warning, and name the PR or branch that stays open. Then one AskUserQuestion (multi-select) over the candidates; offer tier 2 rows unselected, since a live branch should never be cleared by accident. A dirty worktree is never a silent candidate: if the user wants one cleared, show its uncommitted files first and ask again.
5. **Remove, one at a time, in this order:** `git worktree remove <path>`; for tier 1 then offer `git branch -d <branch>`, for tier 2 keep the branch and say `/branch-worktree new <branch>` recreates the worktree. After the last one, `git worktree prune`, then the fresh map. Stray directories are deleted only after approval, by name.
6. **If this session is standing in a target:** judge it from the start directory recorded in step 1, never from the current `pwd`.
   - It entered that worktree through `EnterWorktree` this session: call `ExitWorktree` with `action: "keep"` first and remove it afterwards. Never `cd` out of it.
   - `pwd` now differs from the recorded start directory and no `EnterWorktree` happened: a stray `cd` moved the shell. `cd` back to the recorded start directory, say you did, and keep the candidate. This is the one `cd` the skill permits, and it undoes your own.
   - The recorded start directory is itself the target and was not entered through `EnterWorktree`: leave it out of the list and say why.

---

## Red flags

**Never:** create a worktree or a branch from `use`; `cd` into a worktree to "move" the session; `cd` into a worktree to run checks while pruning; drop a candidate because a stray `cd` of your own put the shell there; use `git worktree remove --force` or `git branch -D` to get past a refusal (the refusal is information); remove a worktree you are standing in or one another session is using; offer a worktree whose branch is the base of an open PR as tier 1 (it can only be tier 2); delete the branch of a tier 2 worktree; offer a tier 2 row without listing its ignored files; create a second branch because the intended name was taken (use the existing one, or stop); edit `.gitignore` or `.git/info/exclude` without approval; delete anything under `.claude/worktrees/` that was not shown in the approved list.

<raw-arguments value="$ARGUMENTS" />
