# Prose Audit Protocol

This document defines how to audit technical prose quality with explicit evidence and deterministic reporting. It applies to technical, academic, mathematical, teaching, and pedagogical documents.

The checks already encoded as rules in hermeneia are not restated here. Instead, the automated findings are extended with review constraints that depend on judgment.

## Purpose

Use this protocol to evaluate prose quality with a consistent audit method and output contract.

Automated criteria are maintained in:
- [Rule Registry](rule-registry.md)
- hermeneia configuration and profile defaults

This protocol focuses on the audit criteria that cannot be fully reduced to rule matching. Use it after the operational workflow in [Usage](usage.md).

## Scope

By default, in scope:
- research papers and preprints
- lecture notes and pedagogical handouts
- technical reports and design notes
- mathematical exposition and proof-oriented prose
- repository documentation (README, guides, ADRs)

Out of scope:
- code comments
- docstrings
- fenced code blocks
- generated API reference content

## Non-Encodable Normative Policy

The following constraints are normative and require human audit judgment.

1. Pre-output audit gate: do not publish final prose before lint and audit checks complete.
2. Conflict precedence: when rewrites conflict, preserve this order:
   1. technical correctness
   2. hard-blocker compliance
   3. document structure and modularity
   4. pedagogical clarity
   5. local elegance
3. Dependency-order review: section and paragraph order should follow prerequisite-before-consequence flow.
4. Reader-first ordering: purpose should appear before procedures, and interpretation should appear before implementation detail when possible.
5. Cross-document consistency: when auditing a document set, parallel documents should keep aligned heading conventions, section sequencing, and voice.

## Audit Workflow

1. Run hermeneia with the profile matching the audience and the genre of the document.
2. Review findings with evidence/confidence/rationale fields.
3. Manually assess the non-encodable policies listed above.
4. Produce a bounded findings report (maximum 15 findings), prioritizing systemic defects first.
5. Classify the document verdict using the severity model below.

## Finding Record Contract

Each finding must include:
- exact location (file + line, page + line, or quoted sentence)
- violated criterion (rule id or policy clause)
- concise explanation of reader cost
- concrete rewrite or structural correction
- frequency label: `isolated`, `recurring`, or `systemic`

Invalid findings:
- generic style advice without evidence
- opinions not linked to a criterion
- remediations without explicit rewrite/structure target

## Severity Model

- `critical`: systemic defect with high reader cost and blocker impact
- `high`: blocker defect in high-visibility sections or repeated pattern
- `medium`: clear readability cost, limited frequency or local scope
- `low`: secondary issue with minor comprehension impact

## Verdict Model

Classify each audited document as exactly one:
- `compliant`
- `mostly compliant`
- `non-compliant`
- `severely non-compliant`

Each verdict must be justified by dominant patterns of evidence, not by isolated examples.

## Related References

- [Writing Quality Model](writing-quality-model.md): conceptual baseline
- [Metrics](metrics.md): supporting quantitative signals and interpretation limits
- [Sources and Further Reading](sources-and-further-reading.md): external sources that justify criteria
