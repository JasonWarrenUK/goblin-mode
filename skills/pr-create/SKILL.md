---
name: "PR: Create"
description: "Create a pull request to main, or a stacked PR onto a parent branch: wordy or shiny (with screenshots), ready-for-review or draft"
when_to_use: "When a branch is ready (or nearly ready) to open as a PR and needs a description written from its commits; reached via next-task-ship's Step 6, branch-qa_review's Ready verdict or an explicit ask. Never invoke just because a branch looks finished; its approval step gates the actual creation."
model: opus
effort: medium
metadata:
  glyph: ᛟ
  family: pr
  goblin-spinner: writing the pr|describing changes|opening the request
disable-model-invocation: false # invocable so next-task-ship (Step 6) and branch-qa_review's Ready offer can call it; its own approval step gates PR creation
allowed-tools: ["Bash(git:*)", "Bash(gh:*)", "Bash(~/.claude/library/scripts/slop-scan.py:*)", "Bash(~/.claude/library/scripts/md-lint.py:*)", "Bash(~/.claude/library/scripts/stack-status.py:*)", "Read", "Glob", "Grep"]
argument-hint: "[shiny|wordy] [draft] [base <branch>] [screenshot files or issue numbers...]"
---

# Open a PR to `main` (or, stacked, to a parent branch)

One skill, two axes.

```xml
<pull-request-create>
    <arguments>
        <axis name="style">First token of $ARGUMENTS if it is `shiny` or `wordy`. Default: `wordy`. Shiny adds a Screenshots section.</axis>
        <axis name="mode">If the token `draft` appears anywhere in $ARGUMENTS, create the PR as a draft. Default: ready for review.</axis>
        <axis name="auto">If the token `auto` appears anywhere in $ARGUMENTS (passed only by an orchestrating skill whose own gate already ran, e.g. next-task-ship), skip step 5's pause and create immediately. Step 4's scan still runs.</axis>
        <axis name="base">The token pair `base &lt;branch&gt;` anywhere in $ARGUMENTS sets the PR's base branch. Default: `main`. A non-main base makes this a **stacked PR** layered on the parent branch's open PR; see ~/.claude/library/references/stacked-prs.md.</axis>
        <axis name="extras">Remaining tokens: screenshot file paths (shiny), issue numbers to close (wordy) or any value the project's PR rules (step 1b) ask for. Empty means no screenshots section content / no issue-closing line; never invent either.</axis>
    </arguments>
    <steps>
        <step num="1">Look at the commits on this branch (`git log` against `origin/&lt;base&gt;`, default `origin/main`); for a stacked PR this scopes the log to this layer only, which is the point</step>
        <step num="1b">Project PR rules: read ~/.claude/library/references/project-pr-rules.md and follow it. A project that sets no rules changes nothing in the steps below</step>
        <step num="2">Analyse the overall effect of these changes if merged into the base branch</step>
        <step num="3">Fill the template at `~/.claude/library/templates/pr-description.md` exactly; each {{ slot }} describes its content. For wordy style, omit the Screenshots block entirely (and its trailing `---`); the same goes for the WARNING alert when nothing breaks and the Verification block when nothing was run. Keep every blank line the template has. For shiny style, one collapsible `&lt;details&gt;` per named screenshot. Leave the watermark line out here; step 6 stamps it after the push, so it names the sha that actually went up.</step>
        <step num="4">Scan the draft (title and body) before showing it: `~/.claude/library/scripts/slop-scan.py --strict - &lt;&lt;'SLOP_EOF'` … `SLOP_EOF`. Non-zero exit: rewrite to clear every `L&lt;n&gt; &lt;rule&gt;: &lt;excerpt&gt;` line and rescan, at most twice. Then lint the typography the same way: `~/.claude/library/scripts/md-lint.py - &lt;&lt;'MD_EOF'` … `MD_EOF`, and fix every hit (almost always a missing blank line, or backticks inside `&lt;summary&gt;`) before showing the draft; a PreToolUse hook blocks `gh pr create` on the same rules, so a hit left here only fails later. If slop-scan hits remain, carry them to step 5 listed under the draft so the reviewer decides; under `auto`, list them in the run's report instead.</step>
        <step num="5">Show the draft description, followed by each project PR rule from step 1b with its source and how the draft meets it (nothing when there are none), and **stop for approval**; if changes are requested, incorporate them and repeat from step 3. Under the `auto` token, show the description but do not pause.</step>
        <step num="6">On approval, push first: `git push -u origin HEAD`. (`gh pr create` prompts for a push destination when the branch isn't on the remote, and a non-interactive run cannot answer that prompt.) Only now, with the push done, read `git rev-parse HEAD` and append `&lt;!-- pr-update-watermark: &lt;sha&gt; --&gt;` as the very last line of the approved body: pr-update scopes its next run to commits after that sha, so it has to be the tip that was pushed, and reading it earlier (step 3, before a step 5 revision loop) would stamp commits made in between as already described. The line is an HTML comment and changes nothing the reviewer approved. Then create the PR with the body on stdin so quoting never mangles it: `gh pr create --base &lt;base&gt; --title "&lt;title&gt;" --body-file - &lt;&lt;'PR_EOF'` … `PR_EOF`; add `--draft` when mode is draft and a `--label` for each label the project's rules call for. When the approved body already sits in a file, the file holds the body alone (no title line, no leading blank line; fix it with the Edit tool, never a filter) and the same command reads `{ cat "&lt;file&gt;"; printf '\n&lt;!-- pr-update-watermark: %s --&gt;\n' "$(git rev-parse HEAD)"; } | gh pr create … --body-file -`. Before reporting the URL, confirm the body landed: `gh pr view &lt;n&gt; --json body -q .body | head -3` shows the Summary heading, not the watermark; if it shows the watermark alone, `gh pr edit &lt;n&gt; --body-file -` with the approved body at once. For a non-main base, then link it into the parent's stack with `gh stack link` yourself; `/branch-stack` is a command skill and cannot be invoked from here. By now the new PR is an open child of the parent, so the parent's verdict can only come back `linked` or `chained-unlinked`; read it with `~/.claude/library/scripts/stack-status.py --json &lt;base&gt;` and take the command from the row. `linked`: `gh stack link &lt;github_stack.number&gt; &lt;new-pr&gt;`, after checking the parent is the top layer (its position in `github_stack.entries` equals `github_stack.size`). `chained-unlinked` or `independent`: `gh stack link &lt;chain...&gt; &lt;new-pr&gt;`, where `chain` is the row's PR numbers bottom first and ends at the parent; with the parent alone that is `gh stack link &lt;parent-pr&gt; &lt;new-pr&gt;`. Link by PR number, never by branch: a branch argument makes `gh stack link` open a PR with an auto-generated title and none of this body. Stop and report instead of linking when the parent is `no-pr` or its `children` hold a PR besides the new one (a stack is one line, so a person picks the path). Under `auto` run the link immediately and report any failure with the exact command; never end with the layer unlinked and nothing said. Otherwise show the command and run it on a yes. Landing is never done from here: it belongs to `pr-land`, which always names the PR (`gh stack merge &lt;pr#&gt; --merge`). Report the PR URL.</step>
    </steps>
    <rules>
        <rule>The template is the single source of the body structure: do not restructure it.</rule>
        <rule>The project's PR rules (step 1b) win over this skill and the template on wording, required lines, labels and title format; they add to the template's structure and never replace it.</rule>
        <rule>The body reaches `gh` exactly as approved plus the watermark line. Never pipe it through `sed`, `awk`, `tail` or any other filter on the way: macOS ships BSD sed, which rejects GNU forms (`sed '1{/^$/d}'` fails with "extra characters at the end of d command"), and a failed filter writes an empty body, so the PR opens with the watermark alone. That happened twice under `auto` in November 2026 (CHIRPdb #228 and #233), each repaired with `gh pr edit` before anyone read it.</rule>
        <rule>When the base isn't main, the Overview opens by naming the parent: "Layer on #&lt;parent-pr&gt;; review that first." The rest of the description covers this layer only.</rule>
        <rule>Title: brief, descriptive, title case, understandable to non-devs.</rule>
        <rule>Summary: a non-technical, absurd metaphor.</rule>
        <rule>TL;DR: steps devs must take after pulling this down.</rule>
        <rule>Breaking change: when anything breaks (removed or renamed exports, changed signatures or output shapes, schema, config or env changes), say what breaks and what to do in the WARNING alert. Otherwise omit the alert.</rule>
        <rule>Overview: what and why for a non-dev, in 2-4 sentences, or a lead-in line plus at most 5 bullets when the PR holds several distinct units of work. No code identifiers, file paths, figures or test results; those belong in Changes and Verification. If the Overview runs longer than the Changes intros put together, it is carrying detail that belongs below.</rule>
        <rule>Changes: one collapsible block per file or category. Each opens with a 1-2 sentence intro to the area, then gives one bullet per change stating the change and the reason for it. Add before → after only where existing behaviour changed; a new file has no before. Close each block with a **Review:** line naming where to look first, the riskiest spot and how to check it. A bullet that only names a symbol ("`foo()` added") is unfinished.</rule>
        <rule>Verification: a numbered **Checked** list of what was run or tried and its result, then a **Not checked** list of what was left untested and why. Omit the block when nothing was run; never invent results.</rule>
        <rule>Typography: blank line before and after every `---` and `&lt;/details&gt;` line, before every `&lt;details&gt;` and after every `&lt;summary&gt;` line, with `&lt;summary&gt;` directly under its `&lt;details&gt;` as in the template; `&lt;code&gt;` inside `&lt;summary&gt;`, never backticks. md-lint enforces it.</rule>
    </rules>
</pull-request-create>
```
