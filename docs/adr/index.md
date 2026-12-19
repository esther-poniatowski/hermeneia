# Architecture Decisions

Accepted architecture decisions for hermeneia.

- [ADR 0001: Layered Boundaries (Domain / Application / Infrastructure / Adapters)](0001-layered-boundaries.md)
- [ADR 0002: Block/Inline IR with Derived Source Views](0002-document-ir-and-source-views.md)
- [ADR 0003: Strict Configuration Validation and Deterministic Merge Semantics](0003-strict-config-and-merge-semantics.md)
- [ADR 0004: Unified Rule Registration Protocol](0004-unified-rule-registration.md)
- [ADR 0005: English-First Language Pack Strategy](0005-english-first-language-pack.md)
- [ADR 0006: Oikos style as the reference style](0006-oikos-style-as-reference.md): settles which side changes when a hermeneia rule and an oikos rule disagree
- [ADR 0007: Rule specifications in YAML, held by hermeneia](0007-rule-specifications-in-yaml.md): fixes the single source of each prose rule and the scope of Python documentation
- [ADR 0008: Boundary between hermeneia and the geonexus checkers](0008-geonexus-boundary.md): assigns each check of a prose string to hermeneia or to the owner of its format
- [ADR 0009: Findings output for the gate Elenchos](0009-findings-output.md): fixes the identity under which the gate tolerates a finding of hermeneia
- [ADR template](adr-template.md)
