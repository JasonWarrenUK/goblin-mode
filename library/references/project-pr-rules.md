# Project PR rules

A project may set its own requirements for pull requests. Find them before writing or changing a PR, then meet them. Used by `pr-create` and `pr-update`.

## What counts

A requirement constrains this PR's title, description or labels and is mandatory: a check fails without it or a project rule says it must be there.

These are not requirements: optional labels that change what CI or a deploy does, branch filters on workflows, commit message rules, how branches are stacked or merged and what else the PR's diff must contain.

## Where to look

Read whichever of these exist, from the repository root:

- `CLAUDE.md`, `.claude/CLAUDE.md` and `.claude/rules/*`
- `.github/pull_request_template.md`, `.github/PULL_REQUEST_TEMPLATE/`, `pull_request_template.md`, `docs/pull_request_template.md`
- `CONTRIBUTING.md`, `.github/CONTRIBUTING.md`
- `.github/workflows/*`: a job triggered by `pull_request` that fails on the title, description or labels

## What to collect

Each requirement with its source file: required lines, required labels, title format. A workflow whose rule is not clear from the files here gets reported as unclear, never guessed.

## Meeting them

- A rule that needs a value nobody supplied (a reference, a choice between labels): use the lookup the project's own rules name, otherwise ask. Never invent one, and never copy one from an unrelated PR.
- Under `pr-create`'s `auto` token there is nobody to ask: stop before creating the PR and report which rule needs which value.
- The project's rules say where a required line goes. When they don't, put it at the end of the Overview, as plain text.
- A repository PR template is a source of requirements. The body structure stays the one in `pr-description.md`.
- No requirements found: change nothing and say nothing about it.
