# Boundary with the geonexus checkers

The [boundary between hermeneia and geonexus](../adr/0008-geonexus-boundary.md) gives hermeneia the norms of prose that hold for any text, and gives the owner of a format the form of its strings. Each kind of finding reported by the geonexus checkers is assigned below to its owner. No kind moves to hermeneia. The assignment follows the amendments of the boundary decision up to 2026-12-19.

## Baseline and criterion

The checkers were read at geonexus commit `b32ed7d5`, in `utils/scripts/`. Each module lists its kinds of finding in its docstring.

Each kind is assigned by the criterion of the boundary decision. Under that criterion, a check belongs to hermeneia when its norm holds for any text. A check belongs to the owner of a format when the format fixes the form that it tests.

## Kinds fixed by a format

Each form belongs to the owner of the format, which decides the part of it that its schema states:

| Kind | Form tested | Owner |
| --- | --- | --- |
| `purpose-frame`, `contribution-frame`, and `invalid-cites` for a `for` value breaking its frame | one clause, lowercase opening, no final period, and no forbidden opening | geonexus, in its metadata schema |
| `gloss-form`, `gloss-opening`, and `schema-violation` when raised by the pattern `$defs.gloss` | one sentence on one line, lowercase opening, no final period | Onomasia for a glossary or a notation, Ekthesis for an audience, geonexus for its own files |

The rule `structure.field_form` reads the same strings as a generic rule of prose, and replaces none of these checks.

## Kinds owned by another tool

The [decision on designation and typography](https://github.com/esther-poniatowski/geonexus/blob/main/docs/_decisions/designation-and-typography.md) settled the owner of three groups of kinds, which depend on data that hermeneia does not read:

| Group | Kinds | Owner |
| --- | --- | --- |
| terms bound by a glossary | `forbidden-term`, `deprecated-term`, `candidate-term`, `frame-mismatch` | Onomasia |
| symbols bound by a notation file | `deprecated-symbol`, `candidate-symbol`, `conflicting-symbol`, and the report of a symbol missing from the notation file | Onomasia |
| fragments of a link | `heading-fragment` | Anagraphe |

## Kinds outside the concerns of hermeneia

Each remaining kind reads the structural data of the vault, so none of them concerns hermeneia:

| Checker | Kinds outside hermeneia |
| --- | --- |
| `check_frontmatter.py` | every kind, except `purpose-frame`, `contribution-frame` and the frame of a `for` value in `invalid-cites` |
| `check_links.py` | `broken`, `convention`, `broken-anchor` and `foreign-scheme` |
| `check_glossary.py` | every kind, except `gloss-form`, `gloss-opening`, the pattern `$defs.gloss`, and the kinds of terms and symbols |
| `check_structure.py`, `check_tasks.py`, `check_manifests.py`, `check_dependencies.py`, `check_palette.py`, `check_baseline.py` | every kind |

## Consequence for geonexus

The configuration of hermeneia in the vault lists nouns as project terms to silence `vocabulary.nominalization`. That list can be removed once the nominalization rule reports only an event reading, as proposed in the [resolution of the nominalization conflict](oikos-style-conflicts.md).
