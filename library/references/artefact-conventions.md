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

## Intent

Before anything else, decide what the reader will do with the page. The
answer picks one of six intents, and the intent decides which structural
rules below apply. Every other section of this document is written for the
first row, **reference**, which is the default whenever nothing says
otherwise.

**Intent governs structure only.** Palette, typeface, hue and theming come
from the project's aesthetic (the skill's Step 2) whichever intent is
chosen. Two decision pages about different subjects should look no more
alike than two reference pages do. An intent that starts dictating colours
or a layout skeleton has hardened into a template, which is the failure this
section is most likely to cause. The single row that touches the look is the
proposal mock, and only because the look under review there belongs to the
product.

| Intent | The reader | Keeps | Bends | Switches off |
|---|---|---|---|---|
| **Reference** (default) | Scans, comes back, jumps to one section | Every rule as written | Nothing | Nothing |
| **Decision** | Reads once, then chooses | Masthead, status chips on each claim the choice rests on, sourced footer | The lede states the recommendation outright; the options sit side by side in one comparison table | Collapse, the rail, granularity: a trade-off hidden behind a closed row is not on the table |
| **Teaching** (and narrative) | Reads start to finish, in order | Masthead, sourced footer | Honesty moves from chips to a footnote at the point of overclaim; the meta-strip drops when nothing belongs in it; a rail is allowed at six or more sections as navigation only | Collapse and granularity, since order matters and nothing should hide |
| **Tool** | Uses it: sets controls, reads the output, copies it out | Palette, theming contract and toggle, technical hygiene | Masthead compresses to eyebrow, `h1` and toggle; controls and values take the mono voice | Meta-strip, collapse, TOC, granularity, status chips; the sourced footer too, unless the tool loads data |
| **Proposal mock** | Approves or rejects a picture of the product | Masthead, honesty rule, technical hygiene | Palette swaps to the product's own tokens (Palette, below); annotations take the mono voice; a single-scheme product stays single-look | Collapse, TOC, granularity; the toggle when the product ships one scheme |
| **Live dashboard** | Glances, often, to see what changed | Status chips, sourced footer, marked absences | The meta-strip becomes a freshness line (as-of time and data source), required on every render | Collapse, TOC, granularity: a dashboard hides nothing |

Pick by what the reader does with the page. The same audit findings make a
reference page for whoever maintains the code and a decision page for
whoever decides whether to fund the fix. A page that seems to need two
intents usually wants to be two pages; failing that, it takes the intent its
first screen serves. Name the intent when announcing the artefact (the
skill's opening announcement), so a wrong guess costs one sentence to
correct.

Three switches sit outside the table because they cut across every intent:

- **Publish target** (standalone file or `Artifact` publish) decides whether
  the in-page toggle ships. See Theming.
- **Skill family** keys the hue of any artefact about a skill. See Palette.
- **Committed single look** is a look decision open to any intent. The
  page states it in its own text. See Theming.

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
default opening. The Intent table says where it compresses (a tool, a
teaching piece with nothing for the meta-strip) and where the meta-strip
changes job (a live dashboard's freshness line).

**Breakpoint: `max-width: 760px`.** Below it the eyebrow row wraps (the
theme toggle drops beneath the eyebrow text) and the meta-strip wraps onto
as many lines as it needs, never scrolling sideways. 760px is the width
every page under `site/` already collapses at. A project whose stylesheet
already names a breakpoint keeps its own, and the masthead and toggle share
whichever one is in force.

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

**Exception: a page that proposes the product's own interface** (the
proposal-mock intent). A wireframe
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
past the masthead breakpoint (760px unless the project names its own; see
Masthead).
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

## Sections and Navigation (fixed)

Written for the reference intent; the Intent table switches parts of it off
for the others. One threshold governs collapse, subgrouping and the rail:
**six `h2` sections**. It counts prose sections only. A container of cards
or rows (an audit's status buckets, a filtered list) is not a section in
this sense; the skill that defines it decides whether it collapses.

**Under six sections** the page stays linear: sections open, no collapse,
no sidebar rail. A TOC is optional, and when present it is an inline
`<details>`, closed by default, that passes the earn-its-space test below.

**Six or more sections**, all four of these:

- **Collapse each section, closed by default.** The reader chooses what to
  expand.

  ```html
  <details class="section">
    <summary>Section Title <span class="hint">one-line gloss</span></summary>
    <div class="section-body">…</div>
  </details>
  ```

  Custom rotating chevron via `summary::before`, never the native
  `::-webkit-details-marker`.
- **Subgroup by strand, with visible contrast between groups**: a banner
  with a roman numeral and a group title, a per-group accent on the section
  borders or both. A flat run of ten identical collapsed rows is a wall, and
  the reader cannot tell where one theme ends. The good pages all ran
  across two or more strands; six sections in a single strand are usually
  fewer, larger sections in disguise.
- **Hold each section to roughly 200 to 400 words.**
- **Sticky sidebar TOC**, with its own independent scroll state so
  scrolling the TOC never scrolls the page and vice versa. An inline TOC in
  a closed `<details>` replaces it only when the sidebar is needed for
  something else, and is then styled distinctly from the content sections
  (a reader must never mistake the TOC chevron for a section's).

The second and third rules above together are **granularity**: subgrouping
by strand and the 200 to 400 word range. An intent that switches
granularity off drops both and keeps whichever of collapse and the rail its
row does not also switch off.

**Why six.** Granularity is a layout property. It was derived by comparing
pages Jason rated good against pages he rated bad, and the two groups
separated cleanly on this and on nothing else, word count included. The
bad example was *longer* than two of the good ones (2,175 words) and failed
anyway, because it held those words in three sections at 725 words each. Under six sections the rail runs out of entries
and the two-column shell is chrome with an empty left half. Over ~400 words
a section stops being a unit the reader can decide to skip. A page too thin
for six sections should gain substance or lose the rail, never keep the
frame and leave it empty.

**What any TOC links.** `h2`s by default; `h3`s under their parent `h2` only
when a section's subsections are substantial enough to jump to directly.
Never every heading level reflexively.

**A TOC must earn its space.** If the bottom of an inline TOC can sit on the
same screen as the last heading it links to, the TOC is redundant scenery.
Delete it. A bare list of links with no container never qualifies: it
competes with the masthead for attention and gives the reader nothing to
collapse away.

## Statlines (fixed)

The meta-strip carries **only metrics that inform a reader who is not the
author**. A count that describes Jason's own private usage of a thing (how
many entries his directory currently holds, how many times he has run it)
tells a reader nothing and takes the slot a real metric wanted. Measure the
*subject*: its steps, its fields, its passes, its moving parts.

## No Audience Names (fixed)

An artefact made to be shared never names the person it is being shared
with: no "for {name}" in the eyebrow, title, lede, body, footer or the
publish description. Jason asked for this on 2026-11-14 after it had
happened more than once. An artefact is calibrated for its reader and
addressed to nobody; the same page gets forwarded to the next person
unchanged.

Diagnostic: search the finished file and the publish call for the first
name of whoever the request said it was for. Any hit is a failure.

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

## Headings (fixed)

**Title Case, every heading, every level.** Sentence case is a drift, not a
style choice.

## Slugs (fixed)

Never repeat the collection in the leaf. `families/dossier/record.html`,
never `families/dossier/dossier-record.html`. The path already said it.

## Epistemic honesty (required, structural, never hedging prose)

Every artefact must be honest about what it actually knows, and that honesty
belongs in the **structure**, not in the prose. Prose states things directly;
uncertainty gets a visual home instead of a verbal hedge. "Might possibly
potentially" in running text is not this rule being followed; it's the rule
being dodged.

- **Sourced footer** on every intent bar a tool that loads no data (see
  Intent). What files/queries/commits/dates the artefact
  was built from. A reader should be able to tell where every claim on the
  page came from without asking.
- **Status/confidence marking, for the reference, decision and live
  dashboard intents.** A chip, a
  coloured dot, a legend: vocabulary is contextual per artefact domain, pick
  what fits: `built / partial / absent` for build status, `firm / provisional
  / open` for measurement confidence, `verified / corrected / unaudited /
  known-defect / unusable` for an audit trail. Define an explicit legend and
  hold one consistent colour-role mapping *within* a single artefact; don't
  invent a fourth vocabulary just for variety.
- **An absent or unmeasured value is always marked, never left blank.** A
  blank cell reads as zero or "nothing to report"; say `not measured` and why.
- **Teaching and narrative pieces get an honesty footnote instead of
  chips**: what's
  real versus composed/estimated/a period pastiche, stated plainly at the
  point a reader would otherwise assume more rigor than exists.
- **The sources list is collapsed by default.** It is provenance, not
  reading matter.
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
