# ADR 0008: Boundary between hermeneia and the geonexus checkers

- Status: Accepted
- Date: 2026-10-23
- Amended: 2026-11-02 by the decision of `geonexus` on [designation and typography](https://github.com/esther-poniatowski/geonexus/blob/584a14f134e7b6231eeae31518622439acf10d00/docs/_decisions/designation-and-typography.md): Onomasia, the designation tool, owns the checks of the terms bound by a glossary and of the symbols bound by a notation; hermeneia owns the checks of the form of a gloss, reads the term table of Onomasia, takes its inline regions from Merismos, the span library, moves its rules on link forms to Anagraphe, and reads its prose profile from a binding key of its own.
- Amended: 2026-12-18 by the same decision: hermeneia reads neither a glossary nor a term table.
- Amended: 2026-12-19 by [Geonexus](https://github.com/esther-poniatowski/geonexus/blob/main/docs/_decisions/designation-and-typography.md): the format owner defines the form of each gloss. Hermeneia keeps a generic check.
- Amended: 2027-01-02 by Geonexus. Each format owner checks the form of its fields.

## Context

The rule `structure.field_form` and the Geonexus checkers both tested glosses. The checks could disagree on a valid value.

The [Geonexus schema](https://github.com/esther-poniatowski/geonexus/blob/main/specs/schemas/definitions.schema.yaml) accepts "inputs, outputs, etc." as a gloss. With `forms: {gloss: gloss}`, the former check rejected the final period.

## Decision

The format owner sets the form of each field. A validator checks the schema's constraints. A dedicated checker can test further constraints. Ekphrasis reports errors from the validator and findings from configured checkers. When an issue names a field, Ekphrasis displays the issue there.

Onomasia checks the form of glosses in glossaries and notations. Ekthesis checks the glosses of audiences. Geonexus checks the glosses of its own files. Hermeneia checks phrasing and style in prose, including YAML values.

## Alternatives considered

1. **hermeneia is the only check of the form of every prose string.** Accepted on 2026-10-23 and rejected on 2026-12-19: the rule misses forms that a schema states, such as the limit of one sentence, and no commit gate of geonexus runs hermeneia.
2. **Hermeneia checks field forms by key.** Accepted on 2026-12-19 and retired on 2027-01-02. The Geonexus project schema uses `statement` for questions and goals. Each question requires a final question mark. The former gloss check rejected the mark. The label check accepted a question missing the mark.

## Consequences

- The [2026 audit](../_audits/geonexus-boundary.md) identifies the owner of each check before the rule retired.
- Hermeneia retires the rule `structure.field_form` and keeps the key and source line of each YAML prose value.
