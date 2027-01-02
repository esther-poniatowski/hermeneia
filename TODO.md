# TODO

The open work on hermeneia is ordered by dependency. The evidence behind each action is recorded in the [development state of hermeneia](docs/_audits/state-assessment.md). A step may be taken before its phase when it does not depend on the output of an earlier phase.

## Constraints

- The [reference style](docs/adr/0006-oikos-style-as-reference.md) is the oikos prose style.
- The [specification of each prose rule](docs/adr/0007-rule-specifications-in-yaml.md) is one YAML file in hermeneia, and the Python code documents only the implementation.
- The [norms of prose that hold for any text](docs/adr/0008-geonexus-boundary.md) belong to hermeneia, and the form that a format fixes for its strings belongs to the owner of that format.

## Open questions

- **Scope of the migration.** The decision on specifications covers the five prose modules of oikos, `mathematical-exposition` and the rule sets received in prose. Two other rule sets await a decision on whether they migrate too (`markdown-syntax` and the linter rules of `audit-protocol`).
- **Unit of a specification.** A specification may be keyed by norm or by detector, since one norm can be detected by several hermeneia rules and one hermeneia rule can detect several norms.
- **Verdicts on the conflicts.** Each [conflict with the oikos style](docs/_audits/oikos-style-conflicts.md) awaits a verdict, and so do the two decisions required at the end of the conflict report.

## Hygiene

- [ ] List `compact` in the help of `--format`, and keep the numpydoc sections out of the help of the CLI.
- [ ] Replace the placeholder docstrings of the rule modules with docstrings that document the implementation.
- [ ] Add the Rule Registry to the table of guides of the README, and correct "loose" into "lose".
- [ ] Fill or delete the template header of `pyproject.toml`.
- [ ] Refuse an unknown value of `--format`. The command `hermeneia lint --format bogus` prints the text report and exits with the status 0.
- [ ] Align the exceptions of `linkage.component_subject` with its source rule: the docstring of [the rule](src/hermeneia/rules/linkage/component_subject.py) and its message list four cases, whereas the rule `relevant-object-first` of Oikos has six exceptions.
- [ ] Decide whether the readability metrics of the [metrics guide](docs/guide/metrics.md) must be computed by the code, or marked as not implemented.

## Measurement

- [ ] Build the calibration corpus in `tests/fixtures/calibration/`, with conforming prose and planted violations.
- [ ] Report the false positives of each rule per 1,000 words of conforming prose, and freeze the counts as a baseline.
- [ ] Make the CI fail on any count above the baseline.

## Rule specifications

- [ ] Settle the scope of the migration and the unit of a specification.
- [ ] Write the JSON Schema of the specifications, with a norm part and a detection part, and with field names aligned with the Eutaxis vocabulary.
- [ ] Migrate each oikos prose rule into a specification, starting with the rules detected by hermeneia.
- [ ] Migrate the [decision rules](docs/rule-sources/decision-rules.md) rule by rule. Compare the full text of each rule with the oikos rules, merge each rule that restates an oikos norm into the specification of that norm, and write a specification for each rule without a counterpart. A comparison of labels suggests counterparts in `reasoning-and-exposition` and `mathematical-exposition` for non-redundancy, functional motivation, deductive continuity, proof strategies, premise legitimacy, intra-unit ordering, mathematical exposition and display, objective unity and local necessity. The same comparison finds no counterpart for scope admissibility.
- [ ] Delete the decision rules once migrated, and repoint the link of the [gnomon note on reasoning and argumentation principles](https://github.com/esther-poniatowski/gnomon/blob/main/docs/references/reasoning-argumentation-principles-cross-field.md) to the specifications that replace them. The link targets `docs/rule-sources/decision-rules.md`.
- [ ] Load the metadata of each hermeneia rule from the specifications, and remove the duplicate declarations (`clause_metadata`, the lists `active_rules` and the threshold overrides of the profiles).
- [ ] Remove from the Python code every restatement of a rule (labels, rationale strings, descriptions of the norm in docstrings), and keep the documentation of the implementation.
- [ ] Turn `tests/fixtures/rule_cases.yaml` into examples of the specifications, and write examples for the 81 rules without planted cases.
- [ ] Test every example against the detector of its rule.
- [ ] Generate the rule registry from the specifications, and test that the identifiers of the code and of the specifications coincide.

## Precision

These actions depend on the measurement phase.

- [ ] Apply the severity policy of the assessment.
- [ ] Extend the annotator to the four annotations dropped today (the fine tag, the morphology, the noun chunks and the entities), and parse in batches.
- [ ] Apply the verdicts on the noisy rules, starting with `vocabulary.nominalization` and `syntax.passive_voice`.
- [ ] Test each candidate of `vocabulary.nominalization` against the derivation links of WordNet. This test is the alternative to a lexicon of nouns that no verb forms. A candidate stays when WordNet derives one sense of the noun from a verb, and that sense names an act, an event or a process. The test needs `nltk` and the WordNet data as a new dependency, whose install waits on the researcher. Compare the test with the lexicon on the calibration corpus before choosing.
- [ ] Restrict the candidates of `vocabulary.nominalization` to nouns when the annotator supplies the part of speech. The rule tests the suffix on the lemma alone, so it reports each participle of the verb `mention`.
- [ ] Let `hermeneia info` print the term lists of the catalog with their words, so that a project reads the lists before it composes a word set. Document the key `term_lists` and the keys `lists`, `add` and `remove` in the [configuration guide](docs/guide/configuration.md) once the pending edits of that guide are committed.
- [ ] Let each profile preset compose the word sets of its genre, such as `software-artifacts` for the technical profile alone, once the pending edits of `src/hermeneia/config/defaults.py` are committed.
- [ ] Decide whether "distribution", in the sense of a package, joins `software-artifacts`. The noun also names a probability law, and a process in "the distribution of the load".
- [ ] Refuse an unknown option of a rule that declares no options model. The resolver passes such an option through, so it ignores a removed option without a message.
- [ ] Add `vocabulary.evaluative_adjective`, `vocabulary.vague_verb` and `vocabulary.anthropomorphic_verb` to the profile presets once the pending edits of `src/hermeneia/config/defaults.py` are committed. Register the three rules in the [rule registry](docs/guide/rule-registry.md), and state in the [configuration guide](docs/guide/configuration.md) that an override with `enabled: true` adds its rule to the active set.
- [ ] Calibrate the lexicons of the three rules of the familiar register on the calibration corpus. Record three limits of the parser in the documentation of the rules. The parser reads the present form "land" after a plural noun as a noun. The parser also reads a reduced relative such as "the styles tried" as an active clause. The annotator keeps no entity type, so the name of a person counts as an object until the annotator keeps the entities.
- [ ] Add the false positives reported from Metaplasmos (`docs/adr/0003-records-reader.md` at commit `7d08f4a`) to the calibration corpus as conforming prose, and test one correction per class:
  - `vocabulary.nominalization` reports object nouns, such as "specification", "mapping", "comment" and "the Jinja extension"; nouns that no verb forms, such as "ordinal" and "punctuation"; link text that names its target anchor, such as "migration"; and declared terms, such as the contract field "wording". The lexicon of nouns that no verb forms and the WordNet test above address the first two classes. For the last two, skip link text that matches its anchor, and a noun that the same file declares as a term. Bold type or a code span alone does not establish a declaration.
  - `reference.structural_metalanguage` reports "file" and "list" as names of domain objects ("a file of values", "returns a list of texts"). Report these nouns only with a determiner that points at the document, such as "this list" or "the table below".
  - `syntax.missing_relative_pronoun` reports the adverbial clauses of "The run stops when an ordinal is not an integer, when an attribute is missing, or when `minimum` is below 2." Skip a clause that a subordinator opens. An overt subject cannot serve as the test, since a relative clause without its pronoun has one too ("the form a format fixes").
  - `terminology.acronym_burden` reports "CA" inside the code span `fr-CA`, and "BCP 47 (Best Current Practice 47)". Skip code spans, and decide whether the full form may follow the acronym in parentheses.
  - The sentence and structure rules read the status line of a decision record ("**Status**: Accepted, 2026-12-29; amended 2026-12-30 (...)") as a sentence. Skip a paragraph that consists of a bold label, a colon and dated fields.
- [ ] Move `linkage.transition_quality`, `paragraph.topic_sentence` and `structure.opening_message_focus` to the experimental tier until the calibration corpus fixes their thresholds.

## Alignment with oikos

These actions depend on the specification phase. The actions owned by oikos are listed in its own task list.

- [ ] Record a verdict on each conflict, and carry each settled conflict into its specification.
- [ ] Provide the export from which oikos generates its prose modules and the table of linter rules of its audit protocol.
