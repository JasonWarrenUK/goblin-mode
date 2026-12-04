# Artefact Design Conventions

Shared reference for every artefact Claude creates for Jason: a claude.ai/Cowork
Artifact, a Claude Code project artefact (`docs/artefacts/*.html`) or the
styling pass inside `import-scaffold_artefact`. Distilled in interview from
ten artefacts Jason holds up as exemplary (spanning claude.ai Artifacts,
Claude Code project docs and RPG-kit one-offs), then generalised with him
past those specific examples so the rules would still make sense on an
artefact that looks nothing like any of the ten.

**This document encodes values and structural patterns, not a fixed skin.**
Hues, exact fonts and voice vary artefact to artefact on purpose. Nothing
below should make two artefacts about different things look like the same
template with new words in it. The rules that *are* fixed are marked as such;
everything else is a structural default with room to vary.

The `artefact-conventions` skill is what actually walks these rules at
write-time (location, existing-project-aesthetic check, interview when
there's no established convention yet). This document is what it applies.

---

## Location (fixed)

Every artefact (from a named skill or created ad hoc mid-conversation)
lives under `<project-root>/docs/artefacts/`. This is what lets the "check
for an existing artefact first" rule in the `artefact-conventions` skill
work at all.

- **Default**: `docs/artefacts/{slug}.html`.
- **Any depth of nesting beneath `docs/artefacts/` is valid.** A set of
  related artefacts may live in a collection directory, at whatever depth
  the set justifies:
  `docs/artefacts/skill-explainers/{index,red-doc,dossier-record}.html`.
  A collection directory gets an `index.html` hub linking its members; a
  member with no hub is just a nested file with nothing pointing at it.
- **`<project-root>/site/` is also valid, and only when the user asks for
  it explicitly.** Never infer it from the content, and never move an
  artefact there unprompted; that path means the artefact is part of a
  published site rather than project documentation.

Because nesting is allowed, the "what's already there" check must be
recursive, and it must cover **both** locations. A flat
`ls docs/artefacts/*.html` misses every collection, and a check that skips
`site/` will read an empty `docs/artefacts/` as "this project has no
artefact aesthetic yet" when in fact the aesthetic is published and live.

A `site/` that holds artefacts should carry a `site/CLAUDE.md` recording
what may and may not be written there. Read it before adding a page.

## Masthead

Nearly every example opens with the same four-part structure, regardless of
mood: an **eyebrow/kicker** (small, uppercase, letter-spaced, tinted with the
accent colour: project name, date or "before the deltas" framing), the
**h1**, a **standfirst/lede** (one or two sentences, wider measure, muted
tone, states what the reader is about to get) and a **meta-strip** (small
mono row of key facts: model used, dataset size, compiled date, runtime;
`font-variant-numeric: tabular-nums` where it's numeric). Use it as the
default opening; a short narrative piece can compress or drop the meta-strip
if there's nothing worth putting in it.

## Palette (theme file as source, bespoke mapping)

**The project's `html` theme is always the token source** (see
`theme-conventions.md`: `.claude/themes/<family>-html.json`, falling back to
the global `clod` family). The theme carries its own verified contrast table,
which is where the accessibility guarantee now lives. What *is* bespoke per
artefact is the mood: a blueprint-teal instrument palette for pipeline docs,
parchment/oxblood for an RPG kit, violet for a linguistics piece. When an
artefact wants a mood the project's theme doesn't have, that is a second
family (`/theme-factory "html" new`), not an inline palette.

**Semantic CSS custom properties only.** Markup and components never
reference a raw hex; always a semantic alias (`--ink`, `--surface`,
`--accent`, `--verd`, whatever names fit this artefact's own vocabulary).
The theme's emitted `:root` block provides the base twelve; an artefact may
alias them further. Document *why* each alias maps to which theme token, the
way `site/assets/site.css` does:

```css
/*
  Mapping notes: --terra (accent, links) is the theme accent; --verd
  (structural boxes, callouts) is accent-2; --bronze (kickers, headings) is
  warn. Contrast per the theme's own table (ember-html.json).
*/
:root {
  --terra:  var(--accent);
  --verd:   var(--accent-2);
  --bronze: var(--warn);
}
```

That comment block is the point: a future read of this file should be able
to reconstruct the palette decision without re-deriving it.

**Exception: a page that proposes the product's own interface.** A wireframe
or mock drawn to be approved as a build spec (`web-design`, principle 6 of
the web design principles) uses the product's own tokens, copied from its CSS
and cited in the mapping-notes comment, because the picture must look like
the product it proposes. The theme is for internal docs and shareables, not
for pictures of the product. Masthead, honesty rule and technical hygiene
still apply; the annotations (callout badges, the explain list) take a mono
face so they never read as part of the mock. A product that ships one colour
scheme is drawn in that one, and the page says so instead of inventing a
second.

### One hue per skill family (for artefacts about skills)

When an artefact documents a specific skill, its palette is keyed to that
skill's `metadata.family`, not chosen fresh. Pages in the same collection
share their layout and differ in hue, so the colour tells a reader which
family they are in before the title does.

- A family's hues are decided once, when its first artefact is written, and
  documented as mapping notes in that artefact's stylesheet. Every later
  artefact for the same family reads those notes and reuses them.
- Two families never share a primary hue. Check the existing pages in the
  collection before picking.
- A surface that belongs to no family (a collection index, a cross-family
  overview) takes no hue of its own. Grey ground, with colour appearing
  only where it belongs to a family: a card, a chip, a link out.
- Established mappings: `red` → red/teal/cinnamon, `dossier` →
  indigo/violet/grey, `clod-config` → amber/emerald.

## Theming (fixed contract)

Three states (light, dark and "follow system") every time, matching the
`Artifact` tool's own documented contract:

```css
:root {
  /* light tokens, unguarded — this is the default */
  --ink: #171c21;
  --paper: #fbfaf7;
}

@media (prefers-color-scheme: dark) {
  /* wins when the OS is dark AND no explicit light choice is set */
  :root:not([data-theme="light"]) {
    --ink: #e8e9e6;
    --paper: #12161a;
  }
}

/* wins in both directions when a toggle sets data-theme explicitly */
:root[data-theme="dark"] {
  --ink: #e8e9e6;
  --paper: #12161a;
}
```

Give `body` an explicit background from a token: a transparent body borrows
whatever ground the viewer is painting behind it. Single-look-only (no dark
block) is allowed when the mood itself calls for commitment (a parchment RPG
kit, a forced-dark terminal aesthetic), but the artefact must say so plainly
in its own text, not merely omit the dark block and leave a reader guessing.
A single-look artefact ships no toggle: there is nothing to switch between.

Token emission for this contract is increasingly handled by `/theme-factory`
(`library/scripts/theme/emit.ts`, `html` target) rather than hand-written per
artefact; see `theme-conventions.md`. That changes *where the tokens come
from*, never this contract's shape; `emit.ts` cites this section as its own
source. What it cannot supply is the control below, since it emits CSS, not
markup.

### Both themes are required; the control is not universal

Both token states (light and dark, reachable via the contract above) are
required on every artefact except a stated single-look. Whether the artefact
also ships an **in-page toggle control** depends on the pathway:

| Pathway | Both token states | In-page control |
|---|---|---|
| Standalone `docs/artefacts/*.html`, a `site/` page, the goblin-scout chart template | required | **required** |
| claude.ai / Cowork `Artifact` publish | required | **omitted**: the host provides one |

The `Artifact` tool's own contract stamps `data-theme="dark"` /
`data-theme="light"` on the root element from the viewer's own setting. An
in-page control fighting that would write the same attribute the host writes,
with no route back to "system" the host would respect. This row exists
*because* the host owns theme selection there; if a future `Artifact`
runtime stops providing a host control, this row is what to revisit, not an
oversight to "fix" by adding a redundant one.

**Joining a collection whose toggle predates this rule** (`site/` today): the
"match the collection's aesthetic" rule in `artefact-conventions` Step 2 and
this rule can conflict for a single new page. Resolve it one of two ways,
recorded rather than left implicit: upgrade the whole collection in one pass
(shared stylesheet plus every member), or have the new page follow the
collection's existing control and record the collection as knowingly out of
step. A single new page must never be the only member with a different
control from its siblings.

### State semantics (fixed, so five implementations don't diverge)

- **"System" is the absence of `data-theme`**, never `data-theme="system"`.
  Omitting the attribute happens to work against the CSS above, which is
  exactly why an unpinned rule produces both forms in the wild.
- **Persist the choice to `localStorage`**, reads and writes both wrapped in
  `try/catch`. The accessor throws outright in some contexts (a private
  window, blocked site data, thumbnail/preview capture) and an unguarded
  throw in an early script kills everything after it on the page.
- **An absent or unreadable stored value renders as "system"**, not as an
  error and not as a silent fallback to light.

### The control (verbatim, standalone pathway)

```html
<div class="theme-toggle" role="group" aria-label="Colour theme">
  <button type="button" data-set-theme="light"  aria-pressed="false">☀</button>
  <button type="button" data-set-theme="system" aria-pressed="true">◐</button>
  <button type="button" data-set-theme="dark"   aria-pressed="false">☾</button>
</div>
<script>
(function () {
  var KEY = 'theme';
  var root = document.documentElement;

  function read() {
    try { return localStorage.getItem(KEY) || 'system'; }
    catch (e) { return 'system'; }
  }
  function write(mode) {
    try { localStorage.setItem(KEY, mode); }
    catch (e) { /* private window, blocked storage, preview capture: ignore */ }
  }
  function apply(mode) {
    if (mode === 'system') root.removeAttribute('data-theme');
    else root.setAttribute('data-theme', mode);
    document.querySelectorAll('[data-set-theme]').forEach(function (b) {
      b.setAttribute('aria-pressed', String(b.dataset.setTheme === mode));
    });
  }

  // Runs immediately, before the button markup below has parsed, so the
  // theme is set before first paint (no flash of the wrong theme). It must
  // not depend on `buttons` existing yet.
  apply(read());

  // The buttons themselves are further down the page (see Placement below),
  // so binding their clicks has to wait until the DOM has them. Re-applying
  // here is what syncs aria-pressed: the call above ran before the buttons
  // existed, so its querySelectorAll matched nothing and every button kept
  // whatever aria-pressed the markup shipped with.
  document.addEventListener('DOMContentLoaded', function () {
    apply(read());
    document.querySelectorAll('[data-set-theme]').forEach(function (b) {
      b.addEventListener('click', function () {
        var mode = b.dataset.setTheme;
        write(mode);
        apply(mode);
      });
    });
  });
})();
</script>
```

Place this script as the **first element in `<body>`**, not in `<head>`: an
`Artifact` publish supplies its own `<head>` and wraps the file's content as
body, so a `<head>` script is unavailable there even on the standalone
pathway where the control itself still ships. Running first minimises the
flash of the wrong theme before the script executes.

**Placement**: anchored in the masthead eyebrow/kicker row, right-aligned via
`margin-left: auto` inside that row's flex layout, not `position: fixed`.
Wrap below the eyebrow text rather than overlap it once the viewport narrows
past the same breakpoint the masthead itself uses for its own collapse.
Hide it under `@media print`, as the rest of the masthead chrome already does.

**Colour**: the control's CSS uses existing semantic aliases only
(`--surface-raised` or `--line` for chrome, `--ink-muted` for inactive,
`--accent` for the pressed state) and introduces no alias of its own. A
missing alias is a `/theme-factory` change to make, per §7.5 of
`CLAUDE.md`, never an inline hex value on the button.

### Diagrams under a runtime toggle

A diagram rendered once at load (Mermaid, a canvas, hand-drawn inline SVG)
does not follow a later attribute flip, and lands as dark strokes on a dark
ground or the reverse: the bug class fixed in commit `d483b94`. Two answers,
and which is available depends on pathway:

- **Drive diagram colours from the same CSS custom properties as everything
  else.** Works everywhere, and is the *only* option inside an `Artifact`
  publish: artifacts render Mermaid natively from fenced `mermaid` code
  blocks and `<pre class="mermaid">`, so page JS has no handle to
  re-initialise it.
  Prior art already in this repo: `roadbook.py graph --palette vars` emits a
  CSS-variable-driven Mermaid palette; reuse that approach rather than
  inventing a new one.
- **Re-render on change.** Standalone pathway only. The watcher must cover
  *both* signals: `matchMedia` fires only for the OS preference, never for
  an explicit `data-theme` write:

  ```js
  matchMedia("(prefers-color-scheme: dark)").addEventListener("change", renderGraph);
  new MutationObserver(renderGraph).observe(document.documentElement,
  	{ attributes: true, attributeFilter: ["data-theme"] });
  ```

  This is the pattern already in `marketplace/goblin-scout/templates/chart.html`
  (around the graph's render call); treat it as the reference
  implementation rather than re-deriving it per artefact.

## Typography (structural rule, free choice)

Pair one distinctive display/body voice with one monospace workhorse for
labels, data, eyebrows and mono detail. The pairing structure is fixed; the
actual face is not. Pick deliberately per artefact tone; don't reach for
Inter/Roboto reflexively. Google Fonts is fine as the one external
dependency.

**Jason's shortlist, offered first:** Texturina, Fraunces (`SOFT` 100,
`WONK` 1, `opsz` 144), Grenze, Eczar, Young Serif. Chosen from a fourteen-way
bakeoff in August 2026; the full table with axis values and the rejected
faces lives in the `artefact-conventions` skill, Step 2b. Where a face
carries variable axes, **the axis values are part of the choice** and belong
in the mapping-notes comment next to the palette: Fraunces without `WONK 1`
was rated a different typeface from Fraunces with it.

**An optical-size axis does not make a display face readable at body size.**
Texturina was set as both on the goblin-mode site with `opsz` 72 for `h1` and
18 for body, and the body text was rejected on sight: the texture that earns
the face its place at 30px is noise across three thousand words. `opsz`
adjusts contrast and spacing; it does not remove the character you chose the
face for.

So the pairing is **three voices, not two**, whenever the display face has
real character:

- `--display` for titles only: `h1`, section titles, card titles.
- `--serif` (or a plain book face) for everything actually read: body,
  ledes, lists, tables, callouts.
- `--mono` for labels, data, eyebrows and chips.

Reach for one family covering display and body only when the face is a
workhorse to begin with. Judge it at body size and body length before
committing, never at display size alone.

## Structure: collapsibility (default past a threshold)

Once an artefact exceeds roughly **4 distinct sections**, or reads as
something a reader will scan rather than read start to end, default to
collapsible sections:

```html
<details class="section">
  <summary>Section title <span class="hint">one-line gloss</span></summary>
  <div class="section-body">…</div>
</details>
```

Custom rotating chevron via `summary::before`, never the native
`::-webkit-details-marker`. Closed by default: the reader chooses what to
expand, not the page. Short or narrative pieces (a few sections, meant to be
read straight through) stay linear; don't collapse for the sake of it.

**Parallel blocks collapse whatever their length.** Where a section holds
several blocks of the same kind (three bug lists, four role cards each
with the same subgroups, a run of detail items), every one of them starts
closed. This applies below the section level too, and it applies however
short each block is. Jason collapsed a set of these by hand on 2026-12-04
and asked for it throughout: a reader facing parallel blocks is choosing
between them, and an open one has chosen for them.

**The summary carries the title, a tagline and the counts.** A reader
decides whether to open a block from its summary alone, so the summary
holds three things on three lines: the title, one sentence saying what is
inside, and a small muted line of counts split the way the contents are
marked ("All 37 · High 4 · Medium 16 · Low 17"). The tagline is the
block's Section Intro moved into the summary; it is not repeated inside.
Counts are computed from the rows, never typed.

Diagnostic: two or more sibling blocks with the same internal shape, any
of them open on load, is a failure. So is a summary showing only a title.

## Structure: table of contents (default past the same threshold)

Once content is dense enough to justify one, add a table of contents. Default
to linking only `h2`s; add `h3`s under their parent `h2` when a section's
subsections are themselves substantial enough to jump to directly; don't
link every heading level reflexively.

The TOC must always satisfy **one** of these two containment rules:

- a `<details>` element, **closed by default**, styled distinctly from the
  artefact's other `<details>` sections (a reader must never mistake the TOC
  chevron for a content section's), or
- a **sticky sidebar** with its own independent scroll state, so scrolling
  the TOC never scrolls the page and vice versa.

A bare inline list of links with no container is never sufficient once the
threshold is met: it competes with the masthead for attention and gives the
reader nothing to collapse away.

## Statlines (fixed)

The meta-strip carries **only metrics that inform a reader who is not the
author**. A count that describes Jason's own private usage of a thing (how
many entries his directory currently holds, how many times he has run it)
tells a reader nothing and takes the slot a real metric wanted. Measure the
*subject*: its steps, its fields, its passes, its moving parts.

**Tallies of the page's own contents are small print.** How many findings,
rows or ideas the page holds goes in the meta-strip as one muted inline
line, items separated by a middle dot. It never gets tiles, cards or
display-size numerals. Jason replaced a row of six stat tiles with that
line on 2026-12-04: a big number says "this figure is the point", and a
count of rows is bookkeeping.

Diagnostic: any numeral set larger than body text must measure the subject.
If it counts things on the page, shrink it into the strip.

## No Audience Names (fixed)

An artefact made to be shared never names the person it is being shared
with: no "for {name}" in the eyebrow, title, lede, body, footer or the
publish description. Jason asked for this on 2026-11-14 after it had
happened more than once. An artefact is calibrated for its reader and
addressed to nobody; the same page gets forwarded to the next person
unchanged.

Diagnostic: search the finished file and the publish call for the first
name of whoever the request said it was for. Any hit is a failure.

Naming someone as a *subject* is a different act, governed by Named People
below. This rule is about the addressee.

## Third Person (fixed)

A shareable artefact is written for a reader who was never in the
conversation that produced it. It has no "you" or "your" and no "I", "my"
or "we" standing for the author. Jason set this on 2026-12-04 after a
report addressed him throughout ("your Discord posts", "what I would do",
"the route you chose") and would have read as someone else's post to
anyone it was forwarded to.

- A recommendation is headed **Recommendation**, never "What I would do".
- Something the requester chose is stated as the page's position ("a
  dedicated plugin is the chosen route"), never as their choice.
- A disclosure meant for the requester alone (a bias, a disagreement, an
  admission of error) goes in the chat reply. It does not get reworded
  for strangers and left on the page.
- **Origin chips name the source.** "From Discord", "From the issue
  tracker". Never whose it was ("Your post") and never the fact of a
  choice ("You picked this"). An item with no external source gets no
  origin chip.

Exempt: quoted interface text and product names ("My Tasks", an error
message that says "you're not signed in"), and second person inside a
quoted source.

Diagnostic: search the rendered text for `you`, `your`, `I`, `my`, `we`
and `our` as whole words. Every hit is a quotation or a product name, or
it is a failure.

## No Handling Instructions (fixed)

The page never says who may see it, how far to pass it on or what to be
careful with. Jason deleted a line of this kind on 2026-12-04 ("think
before sharing it beyond..."). That advice is about the act of sharing,
so it belongs in the message that shares the page, where it can be right
for that recipient. On the page it is wrong for every reader after the
first.

When a page holds something sensitive, such as an unpatched security
finding, say so in the chat reply every time the page is republished.

Diagnostic: any sentence about sharing, forwarding, confidentiality or
who the page is for is a failure.

## Named People (fixed)

A shareable artefact may name a real person only where the sentence rests
on one of two things. The first is **proof** that would survive that person
reading it: a commit, a document or a signed review. The second is
**something Jason has said outright**, in this session or an earlier one. Jason set this on
2026-12-04.

Everything else is written about the role. "A PM is the one inviting and
withdrawing" is a claim about a role. "The runbook is in his head" is an
inferred claim about a man who will read it.

- A name may label a role Jason assigned ("Project manager: {name}"). The
  bullets beneath are then about the role, with no "he", "she" or "their
  desk".
- A handle is not proof of identity. A review by a GitHub login or a
  credit to a chat handle is reported without the name ("approved in
  review") unless Jason has said whose handle it is.
- Proof is re-checked against the current source. A fact read in a
  document that has since been rewritten is no longer proven.
- Guesses about how someone works, what they know or which tools they use
  are never attached to a name, however likely.

Diagnostic: list every sentence containing a person's name. For each,
point to the file and line, or to Jason's own words. A sentence with
neither loses the name or goes.

## No Reading Instructions (fixed)

An artefact never explains how to read itself. No paragraph says what the
sections contain, how they are laid out or what opening one reveals. Jason
removed one on 2026-11-15 ("Open a mod for a summary and its scenes, each
played twice...") a few turns after removing a lede that did the same job.

The paragraph was written to patch a layout change: collapsing every mod
hid the scenes, so prose was added to say they were there. That is the
pattern to catch. When a structure seems to need explaining, the structure
is what gets fixed (a clearer summary line, a count, a better label), and
if it reads fine without the explanation then the explanation was never
needed.

Diagnostic: any sentence whose subject is the page, its sections or the
reader's next click ("open", "expand", "below", "each section", "this
page") is a failure. Two things are exempt because other rules require
them: the chip legend and the collapsed sources list.

## No Making-Of (fixed)

An artefact never tells the story of its own production. Not who or what
gathered the material, not what was checked twice, not what changed while
it was being written, not what an earlier draft said. Jason cut a lede of
this kind on 2026-12-04 ("Nine explorers read the three repositories; the
findings that matter most were then re-checked...").

This is the same fault as a reading instruction: prose about the page
where prose about the subject should be. The reader wants the finding and
how far to trust it. The confidence chip carries the second, and the
making-of adds nothing the chip has not said.

- A correction replaces the old claim. The page states the current
  position and carries no trace of the superseded one ("previously
  thought", "this replaces the earlier sketch", "new in this revision").
- Time is given as a date, never relative to the writing ("merged on 4
  December", never "landed since the first read").
- What could not be tested is content and stays, stated as fact about the
  work ("the database tests were not run"), under the honesty rule.

Exempt: a method section whose whole subject is how the confidence marks
were earned, and the collapsed sources list. Third Person still applies
inside both.

Diagnostic: any sentence whose subject is the author, the drafting or an
earlier version of the page is a failure outside the method section.

## Section Intros (fixed)

The line under a heading is **one terse sentence saying what the section
is**. This holds at every level, sub-sections included. Jason replaced a
three-sentence intro with one on 2026-12-04.

An intro is not the place for an inventory of the section ("three pull
requests and five merges"), a list of what is absent ("there are no open
issues"), a caveat, or a finding. A finding that matters becomes a row
where it can carry a chip. An absence that matters becomes a marked
value, as the honesty rule already requires.

Diagnostic: an intro with a second sentence, a semicolon joining two
claims, or a number that counts the section's own rows is a failure.

## Headings (fixed)

**Title Case, every heading, every level.** Sentence case is a drift, not a
style choice.

"Heading" covers everything that labels a block: `h1` to `h6`, the
contents links that mirror them, table column headers and the title in a
collapsible summary. Jason had to ask for this again on 2026-12-04 on a
page where the headings had drifted and those other three had never been
cased at all. A finding's own title is a sentence and stays in sentence
case.

Diagnostic: list the text of every heading, contents link, `th` and
summary title. Any that reads as a sentence is a failure.

## Plain Words (fixed)

A heading or label uses words a reader already has. No coined shorthand
for an idea the page invented: Jason could not follow "The Checks lens,
walked for each kind of person" or "What the role view changes about the
order" on 2026-12-04, and both were built from terms that existed only in
the drafting ("lens", "role view", "walked").

- Name a thing by what it does or shows. "What a 'Mine' Filter on the
  Checks Page Would Show", "What to Do Sooner Because of This".
- A term the page needs and the reader lacks gets one plain sentence
  where it first appears. It never arrives first in a heading.
- When a passage is called unclear, rewrite what it says. Cut the rows
  and columns that carried the shorthand. Swapping the heading for a
  synonym leaves the muddle in place.

Diagnostic: read each heading with the rest of the page covered. If it
does not say what sits beneath it, or leans on a word defined elsewhere
on the page, it is a failure.

## Open Items Only (fixed)

A findings page holds what is still open. It carries no account of what
has already happened. Jason removed a "Recently Merged" section and a
section on a neighbouring project's housekeeping on 2026-12-04, then
ruled on the rows.

- A finding that has been wholly fixed leaves the page. No greyed row, no
  "Fixed by" chip.
- A finding that is partly fixed stays, marked as such ("Mostly fixed by
  #130"), with the text cut down to what remains.
- No changelog, "recently merged" or "since last time" section.
- Work in flight that settles an open finding belongs on the page, tied
  to that finding. Work in flight on something the page does not cover
  does not.

Diagnostic: every row and section answers "what should someone do now?".
One that only reports something done is a failure.

## Collapsed sections: subgrouping and granularity (fixed)

Any page carrying **more than five collapsed `h2` sections must subgroup
them** and give the groups visible contrast: a banner with a roman numeral
and a group title, a per-group accent on the section borders or both. A
flat run of ten identical collapsed rows is a wall, and the reader cannot
tell where one theme ends.

**Granularity is a layout property, not a length one.** Derived by comparing
pages Jason rated good against pages he rated bad; the two groups separated
cleanly on this and on nothing else, including word count:

- **Six or more collapsed sections, across two or more strands.**
- **Roughly 200 to 400 words per section.**

The bad example was *longer* than two of the good ones (2,175 words) and
failed anyway, because it held those words in three sections at 725 words
each. Under six sections the sidebar rail runs out of entries and the
two-column shell is chrome with an empty left half. Over ~400 words a
section stops being a unit the reader can decide to skip. A page too thin
for six sections should gain substance or lose the rail, never keep the
frame and leave it empty.

## Table of contents (fixed, expanded)

The containment rule above still holds: a closed `<details>` or a sticky
sidebar with independent scroll. Two further rules:

- **A TOC must earn its space.** If the bottom of an inline TOC can sit on
  the same screen as the last heading it links to, the TOC is redundant
  scenery. Delete it.
- **Sticky sidebar is the default.** Prefer inline only when the sidebar is
  needed for something else.

## Slugs (fixed)

Never repeat the collection in the leaf. `families/dossier/record.html`,
never `families/dossier/dossier-record.html`. The path already said it.

## Epistemic honesty (required, structural, never hedging prose)

Every artefact must be honest about what it actually knows, and that honesty
belongs in the **structure**, not in the prose. Prose states things directly;
uncertainty gets a visual home instead of a verbal hedge. "Might possibly
potentially" in running text is not this rule being followed; it's the rule
being dodged.

- **Sourced footer, always.** What files/queries/commits/dates the artefact
  was built from. A reader should be able to tell where every claim on the
  page came from without asking.
- **Status/confidence marking, for reference-genre content.** A chip, a
  coloured dot, a legend: vocabulary is contextual per artefact domain, pick
  what fits: `built / partial / absent` for build status, `firm / provisional
  / open` for measurement confidence, `verified / corrected / unaudited /
  known-defect / unusable` for an audit trail. Show a legend and
  hold one consistent colour-role mapping *within* a single artefact; don't
  invent a fourth vocabulary just for variety.
- **The legend is the chips themselves.** A row of the actual chips in
  use, rendered exactly as they appear on the rows, placed where the
  marked content begins and built from the data so it lists only the
  marks present. Never a sentence describing them, and never a Section
  Intro spent defining them: Jason cut an intro of that kind on
  2026-12-04 ("each marked with how it was established: checked at
  source, run, read or plausible"). Fuller definitions, where a mark
  needs one, go in the method section.
- **An absent or unmeasured value is always marked, never left blank.** A
  blank cell reads as zero or "nothing to report"; say `not measured` and why.
- **Narrative pieces get an honesty footnote instead of chips**: what's
  real versus composed/estimated/a period pastiche, stated plainly at the
  point a reader would otherwise assume more rigor than exists.
- **The sources list is collapsed by default.** It is provenance, not
  reading matter.
- **Provenance lives only in that footer.** Commit hashes, package
  versions and the date the sources were read never appear in the
  masthead, lede or meta-strip. Jason removed a masthead line of hashes
  on 2026-12-04 and had them moved to a collapsed footer. Row-level
  `file:line` citations stay with their rows; the footer says which
  commit they refer to.
- **Disclaimer prose in footers is banned**, and may not be relocated into
  the body to survive. "This has not been tested end to end", "sections
  marked X describe untested behaviour", "every count came from the tool":
  all of it restates what the chips already say, and hedging that says
  nothing new reads as insincere. Prefer no footer prose to bad footer
  prose. The honest content survives as a **specific, committed statement of
  fact** in the body ("four of the five files predate the skill file by four
  minutes"), never as an apology for the page.

## Technical hygiene

- Self-contained: inline CSS, vanilla JS, Google Fonts as the only external
  dependency. No frameworks for a static HTML artefact.
- `overflow-x: auto` wrapper around every wide table, diagram or inline SVG:
  the page body itself never scrolls horizontally.
- `font-variant-numeric: tabular-nums` on any element carrying numeric data.
- British spelling, no em dashes, no contrastive "not X but Y" couplets:
  standing rules, restated because artefact prose is still prose.

## Relationship to the `Artifact` tool's own skills

For a claude.ai/Cowork `Artifact` publish specifically, this document adds a
layer on top of (never replaces) Anthropic's built-in `artifact-design` /
`artifact-diagramming` / `artifact-capabilities` skills. Favicon, CSP
self-containment and runtime capabilities stay owned by those. This
document is the *only* gate for the Claude Code `docs/artefacts/*.html`
pathway, which has no automatic equivalent today.
