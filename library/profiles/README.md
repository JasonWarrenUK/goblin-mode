# Profiles

Two stores of the same kind of thing: a profile of a reader. Split by what is
safe to track, sharing one frontmatter schema so neither is a second-class
citizen of the other.

```
library/profiles/
├── dossier/    ← gitignored except this README's sibling; real colleagues
└── personas/   ← tracked; invented or persona-derived adversarial readers
```

## Why one parent, two directories

[dossier/](dossier/) holds real facts about real people Jason works with:
role, expertise, preferences, how they review. It stays off git entirely
because a real colleague's working notes are not something to publish.

[personas/](personas/) holds nine-field models of how a specific reader
attacks a target (a document or a branch), used by the `red-doc`/`red-branch`
skills. It is tracked, because the reports it produces are meant to be read
and iterated on, sometimes by other people.

A persona can be derived from a real dossier entry, as Cedric is from a colleague.
That link is written on both sides via `linkedProfileIds`, which references
each side's stable `id` rather than a name or slug, and it is safe on two
layers: the persona carries an **invented name**, never the real one, and the
link itself points at an opaque id, not a name. Nobody reading the tracked
files can identify the colleague from Cedric's file, even by following the
link. That only holds while no tracked file, this one included, names the
person a persona came from. See
[personas/README.md](personas/README.md)'s privacy section for the full discipline, and [dossier/README.md](dossier/README.md) for the
dossier side of the same link.

## Shared schema

Both file types use the same frontmatter fields. What differs is which ones
are populated and how specific `linkedProfileIds` is allowed to be:

| Field | Dossier | Personas |
|---|---|---|
| `id` | `DOS001`, `DOS002`… assigned once, never renumbered | `PER001`, `PER002`… same scheme, own prefix |
| `slug` | The person's name | Always invented — a name, never a number |
| `description` | One line | One line |
| `quickFacts` | Role, relationship | Reader stance in short form |
| `isRealPerson` | `true` | `false` |
| `updated` | `YYYY-MM-DD-hhmm` | `YYYY-MM-DD-hhmm` |
| `pronouns` | `unstated` until Jason says otherwise | The persona's own, as written |
| `linkedProfileIds` | May be specific — this directory never leaves the machine | Generalised only — see personas/README.md |
| `scope`, nine stance fields | `null` — a real person is not a reader model | Populated — this is what a persona is |

`id` is assigned by `library/scripts/assign_profile_ids.py`, run once per new
profile file (idempotent — re-running never renumbers an existing file).

## Who reads what

- `dossier-record` writes and updates dossier entries.
- `red-doc` and `red-branch` read persona files via
  `library/scripts/red-personas.py`, and derive new personas from dossier
  entries when asked, per `library/references/red/methodology.md` Step 1c.
- goblin-seneschal's `consult-dossiers` reads both, read-only, for a human to browse.
