# ADR 0008: Boundary between hermeneia and the geonexus checkers

- Status: Accepted
- Date: 2026-10-23
- Amended: 2026-11-02 by the decision of `geonexus` on [designation and typography](https://github.com/esther-poniatowski/geonexus/blob/584a14f134e7b6231eeae31518622439acf10d00/docs/_decisions/designation-and-typography.md): Onomasia, the designation tool, owns the checks of the terms bound by a glossary and of the symbols bound by a notation; hermeneia owns the checks of the form of a gloss, reads the term table of Onomasia, takes its inline regions from Merismos, the span library, moves its rules on link forms to Anagraphe, and reads its prose profile from a binding key of its own.
- Amended: 2026-12-18 by the same decision: hermeneia reads neither a glossary nor a term table.
- Amended: 2026-12-19 by the [same decision](https://github.com/esther-poniatowski/geonexus/blob/main/docs/_decisions/designation-and-typography.md): the owner of each format states the form of its glosses, and hermeneia keeps a generic rule of prose. The sections below state the amended decision.

## Context

Three checkers test the form of a gloss: two geonexus checkers and the hermeneia rule `structure.field_form`. Similarly, the geonexus link checker and the hermeneia rule `reference.heading_link` both report links to heading slugs. Two checkers of one form can disagree, and a fix to one leaves the other unchanged.

A format fixes the form of its own strings. For example, the schema of a project specification of geonexus admits a question closing on a question mark among its glosses, whereas `structure.field_form` refuses it. Therefore, hermeneia cannot hold the form of every gloss without reading every format.

## Decision

hermeneia owns the norms of prose that hold for any text in a language. The owner of a format owns the form that the format fixes for its strings (their capitalization, final punctuation, number of sentences or opening), and states that form in its schema. Onomasia owns the glosses of the glossaries and of the notations, Ekthesis those of the audiences, and geonexus those of its own files.

The rule `structure.field_form` is generic: it reads the strings of any structured file, and a project declares the form of a key under the option `forms`. The rule replaces no check of a format, and no format relies on the rule.

The boundary holds for the present state of both projects. A later decision may revise this boundary.

## Alternatives considered

1. **hermeneia is the only check of the form of every prose string.** Accepted on 2026-10-23 and rejected on 2026-12-19: the rule misses forms that a schema states, such as the limit of one sentence, and no commit gate of geonexus runs hermeneia.
2. **hermeneia leaves structured fields to the checkers of each project.** Rejected: `structure.field_form` serves every project linted by hermeneia, whereas a geonexus checker serves one vault.

## Consequences

- No kind of finding moves from geonexus to hermeneia. The [report on the boundary](../_audits/geonexus-boundary.md) names the owner of each kind.
- A project that configures `structure.field_form` for a key whose format fixes a form declares a form compatible with it.
