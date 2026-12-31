<a id="rules-linkage"></a>

# Rules — linkage

Linkage-layer rules covering transitions, case scaffolding, stress position, and connectors.

<a id="module-hermeneia.rules.linkage.banned_transition"></a>

<a id="banned-transition"></a>

## Banned transition

Content-free transitional scaffolding.

<a id="hermeneia.rules.linkage.banned_transition.BannedTransitionRule"></a>

### *class* hermeneia.rules.linkage.banned_transition.BannedTransitionRule(settings)

Bases: [`SourcePatternRule`](rules-base.md#hermeneia.rules.base.SourcePatternRule)

Bannedtransitionrule.

<a id="hermeneia.rules.linkage.banned_transition.BannedTransitionRule.metadata"></a>

#### metadata *: ClassVar[[RuleMetadata](rules-base.md#hermeneia.rules.base.RuleMetadata)]* *= RuleMetadata(rule_id='linkage.banned_transition', label='Avoid content-free transition scaffolding', layer=<Layer.SURFACE_STYLE: 'surface_style'>, tractability=<Tractability.CLASS_A: 'class_a'>, kind=<RuleKind.HARD_CONSTRAINT: 'hard_constraint'>, default_severity=<Severity.ERROR: 'error'>, supported_languages=frozenset({'en'}), default_weight=1.0, default_options={}, profiles_active=frozenset(), abstain_when_flags=frozenset(), evidence_fields=('transition',), suggestion_mode=<SuggestionMode.TACTIC_ONLY: 'tactic_only'>, experimental=False)*

Configured value for `metadata`.

<a id="hermeneia.rules.linkage.banned_transition.BannedTransitionRule.check_source"></a>

#### check_source(lines, doc, ctx)

Check source.

* **Parameters:**
  * **lines** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Source lines involved in this computation.
  * **doc** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Document instance to inspect.
  * **ctx** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Rule evaluation context.
* **Returns:**
  Resulting value produced by this call.
* **Return type:**
  [object](https://docs.python.org/3/builtins/functions.html#object)

<a id="hermeneia.rules.linkage.banned_transition.register"></a>

### hermeneia.rules.linkage.banned_transition.register(registry)

Register.

* **Parameters:**
  **registry** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Rule registry used to resolve implementations.

<a id="module-hermeneia.rules.linkage.case_scaffolding"></a>

<a id="case-scaffolding"></a>

## Case scaffolding

Case-scaffolding noun-phrase checks.

<a id="hermeneia.rules.linkage.case_scaffolding.CaseScaffoldingRule"></a>

### *class* hermeneia.rules.linkage.case_scaffolding.CaseScaffoldingRule(settings)

Bases: [`SourcePatternRule`](rules-base.md#hermeneia.rules.base.SourcePatternRule)

Casescaffoldingrule.

<a id="hermeneia.rules.linkage.case_scaffolding.CaseScaffoldingRule.metadata"></a>

#### metadata *: ClassVar[[RuleMetadata](rules-base.md#hermeneia.rules.base.RuleMetadata)]* *= RuleMetadata(rule_id='linkage.case_scaffolding', label='Avoid noun-phrase case scaffolding', layer=<Layer.SURFACE_STYLE: 'surface_style'>, tractability=<Tractability.CLASS_A: 'class_a'>, kind=<RuleKind.HARD_CONSTRAINT: 'hard_constraint'>, default_severity=<Severity.ERROR: 'error'>, supported_languages=frozenset({'en'}), default_weight=1.0, default_options={}, profiles_active=frozenset(), abstain_when_flags=frozenset(), evidence_fields=('phrase',), suggestion_mode=<SuggestionMode.TACTIC_ONLY: 'tactic_only'>, experimental=False)*

Configured value for `metadata`.

<a id="hermeneia.rules.linkage.case_scaffolding.CaseScaffoldingRule.check_source"></a>

#### check_source(lines, doc, ctx)

Check source.

* **Parameters:**
  * **lines** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Source lines involved in this computation.
  * **doc** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Document instance to inspect.
  * **ctx** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Rule evaluation context.
* **Returns:**
  Resulting value produced by this call.
* **Return type:**
  [object](https://docs.python.org/3/builtins/functions.html#object)

<a id="hermeneia.rules.linkage.case_scaffolding.register"></a>

### hermeneia.rules.linkage.case_scaffolding.register(registry)

Register.

* **Parameters:**
  **registry** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Rule registry used to resolve implementations.

<a id="module-hermeneia.rules.linkage.numbered_case"></a>

<a id="numbered-case"></a>

## Numbered case

Numbered case-split checks.

<a id="hermeneia.rules.linkage.numbered_case.NumberedCaseRule"></a>

### *class* hermeneia.rules.linkage.numbered_case.NumberedCaseRule(settings)

Bases: [`SourcePatternRule`](rules-base.md#hermeneia.rules.base.SourcePatternRule)

Numberedcaserule.

<a id="hermeneia.rules.linkage.numbered_case.NumberedCaseRule.metadata"></a>

#### metadata *: ClassVar[[RuleMetadata](rules-base.md#hermeneia.rules.base.RuleMetadata)]* *= RuleMetadata(rule_id='linkage.numbered_case', label='Prefer named cases over anonymous numbered case splits', layer=<Layer.SURFACE_STYLE: 'surface_style'>, tractability=<Tractability.CLASS_A: 'class_a'>, kind=<RuleKind.SOFT_HEURISTIC: 'soft_heuristic'>, default_severity=<Severity.WARNING: 'warning'>, supported_languages=frozenset({'en'}), default_weight=1.0, default_options={}, profiles_active=frozenset(), abstain_when_flags=frozenset(), evidence_fields=('phrase',), suggestion_mode=<SuggestionMode.TACTIC_ONLY: 'tactic_only'>, experimental=False)*

Configured value for `metadata`.

<a id="hermeneia.rules.linkage.numbered_case.NumberedCaseRule.check_source"></a>

#### check_source(lines, doc, ctx)

Check source.

* **Parameters:**
  * **lines** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Source lines involved in this computation.
  * **doc** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Document instance to inspect.
  * **ctx** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Rule evaluation context.
* **Returns:**
  Resulting value produced by this call.
* **Return type:**
  [object](https://docs.python.org/3/builtins/functions.html#object)

<a id="hermeneia.rules.linkage.numbered_case.register"></a>

### hermeneia.rules.linkage.numbered_case.register(registry)

Register.

* **Parameters:**
  **registry** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Rule registry used to resolve implementations.

<a id="module-hermeneia.rules.linkage.semicolon_connector"></a>

<a id="semicolon-connector"></a>

## Semicolon connector

Semicolon connector articulation checks.

<a id="hermeneia.rules.linkage.semicolon_connector.SemicolonConnectorRule"></a>

### *class* hermeneia.rules.linkage.semicolon_connector.SemicolonConnectorRule(settings)

Bases: [`HeuristicSemanticRule`](rules-base.md#hermeneia.rules.base.HeuristicSemanticRule)

Semicolonconnectorrule.

<a id="hermeneia.rules.linkage.semicolon_connector.SemicolonConnectorRule.metadata"></a>

#### metadata *: ClassVar[[RuleMetadata](rules-base.md#hermeneia.rules.base.RuleMetadata)]* *= RuleMetadata(rule_id='linkage.semicolon_connector', label='Semicolon joins should include explicit connective framing', layer=<Layer.LOCAL_DISCOURSE: 'local_discourse'>, tractability=<Tractability.CLASS_H: 'class_h'>, kind=<RuleKind.RHETORICAL_EXPECTATION: 'rhetorical_expectation'>, default_severity=<Severity.INFO: 'info'>, supported_languages=frozenset({'en'}), default_weight=1.0, default_options={'apply_block_kinds': ('paragraph',)}, profiles_active=frozenset(), abstain_when_flags=frozenset(), evidence_fields=('issue', 'right_clause_preview'), suggestion_mode=<SuggestionMode.TACTIC_ONLY: 'tactic_only'>, experimental=False)*

Configured value for `metadata`.

<a id="hermeneia.rules.linkage.semicolon_connector.SemicolonConnectorRule.check"></a>

#### check(doc, ctx)

Check.

* **Parameters:**
  * **doc** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Document instance to inspect.
  * **ctx** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Rule evaluation context.
* **Returns:**
  Resulting value produced by this call.
* **Return type:**
  [object](https://docs.python.org/3/builtins/functions.html#object)

<a id="hermeneia.rules.linkage.semicolon_connector.register"></a>

### hermeneia.rules.linkage.semicolon_connector.register(registry)

Register.

* **Parameters:**
  **registry** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Rule registry used to resolve implementations.

<a id="module-hermeneia.rules.linkage.stress_position"></a>

<a id="stress-position"></a>

## Stress position

Sentence stress-position heuristics.

<a id="hermeneia.rules.linkage.stress_position.StressPositionRule"></a>

### *class* hermeneia.rules.linkage.stress_position.StressPositionRule(settings)

Bases: [`AnnotatedRule`](rules-base.md#hermeneia.rules.base.AnnotatedRule)

Stresspositionrule.

<a id="hermeneia.rules.linkage.stress_position.StressPositionRule.metadata"></a>

#### metadata *: ClassVar[[RuleMetadata](rules-base.md#hermeneia.rules.base.RuleMetadata)]* *= RuleMetadata(rule_id='linkage.stress_position', label='Sentence stress position appears weak', layer=<Layer.LOCAL_DISCOURSE: 'local_discourse'>, tractability=<Tractability.CLASS_B: 'class_b'>, kind=<RuleKind.SOFT_HEURISTIC: 'soft_heuristic'>, default_severity=<Severity.INFO: 'info'>, supported_languages=frozenset({'en'}), default_weight=1.0, default_options={}, profiles_active=frozenset(), abstain_when_flags=frozenset({'symbol_dense_sentence', 'heavy_math_masking'}), evidence_fields=('final_token',), suggestion_mode=<SuggestionMode.TACTIC_ONLY: 'tactic_only'>, experimental=False)*

Configured value for `metadata`.

<a id="hermeneia.rules.linkage.stress_position.StressPositionRule.check"></a>

#### check(doc, ctx)

Check.

* **Parameters:**
  * **doc** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Document instance to inspect.
  * **ctx** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Rule evaluation context.
* **Returns:**
  Resulting value produced by this call.
* **Return type:**
  [object](https://docs.python.org/3/builtins/functions.html#object)

<a id="hermeneia.rules.linkage.stress_position.register"></a>

### hermeneia.rules.linkage.stress_position.register(registry)

Register.

* **Parameters:**
  **registry** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Rule registry used to resolve implementations.

<a id="module-hermeneia.rules.linkage.transition_quality"></a>

<a id="transition-quality"></a>

## Transition quality

Discourse-transition articulation heuristics.

<a id="hermeneia.rules.linkage.transition_quality.TransitionQualityRule"></a>

### *class* hermeneia.rules.linkage.transition_quality.TransitionQualityRule(settings)

Bases: [`HeuristicSemanticRule`](rules-base.md#hermeneia.rules.base.HeuristicSemanticRule)

Transitionqualityrule.

<a id="hermeneia.rules.linkage.transition_quality.TransitionQualityRule.metadata"></a>

#### metadata *: ClassVar[[RuleMetadata](rules-base.md#hermeneia.rules.base.RuleMetadata)]* *= RuleMetadata(rule_id='linkage.transition_quality', label='Discourse transitions are weakly articulated', layer=<Layer.LOCAL_DISCOURSE: 'local_discourse'>, tractability=<Tractability.CLASS_H: 'class_h'>, kind=<RuleKind.DIAGNOSTIC_METRIC: 'diagnostic_metric'>, default_severity=<Severity.INFO: 'info'>, supported_languages=frozenset({'en'}), default_weight=1.0, default_options={'apply_block_kinds': ('paragraph',), 'min_overlap_without_connector': 0.18, 'max_shift_findings': 3, 'min_paragraph_sentences': 4, 'min_average_overlap_without_connectors': 0.35, 'detect_if_without_then': True, 'max_if_without_then_findings': 3, 'detect_implicit_contrast': True, 'max_implicit_contrast_findings': 3, 'min_overlap_for_implicit_contrast': 0.2}, profiles_active=frozenset(), abstain_when_flags=frozenset(), evidence_fields=('issue',), suggestion_mode=<SuggestionMode.TACTIC_ONLY: 'tactic_only'>, experimental=False)*

Configured value for `metadata`.

<a id="hermeneia.rules.linkage.transition_quality.TransitionQualityRule.check"></a>

#### check(doc, ctx)

Check.

* **Parameters:**
  * **doc** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Document instance to inspect.
  * **ctx** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Rule evaluation context.
* **Returns:**
  Resulting value produced by this call.
* **Return type:**
  [object](https://docs.python.org/3/builtins/functions.html#object)

<a id="hermeneia.rules.linkage.transition_quality.register"></a>

### hermeneia.rules.linkage.transition_quality.register(registry)

Register.

* **Parameters:**
  **registry** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Rule registry used to resolve implementations.

<a id="module-hermeneia.rules.linkage.adverbial_position"></a>

<a id="adverbial-position"></a>

## Adverbial position

Rule reporting a sentence adverbial placed inside its own clause.

<a id="hermeneia.rules.linkage.adverbial_position.SENTENCE_ADVERBIALS"></a>

### hermeneia.rules.linkage.adverbial_position.SENTENCE_ADVERBIALS *= frozenset({'consequently', 'hence', 'however', 'instead', 'moreover', 'then', 'therefore', 'thus'})*

Adverbials relating a sentence to the previous sentence, due at the front of the sentence.

<a id="hermeneia.rules.linkage.adverbial_position.THEN_COMPANIONS"></a>

### hermeneia.rules.linkage.adverbial_position.THEN_COMPANIONS *= frozenset({'and', 'but', 'by', 'even', 'from', 'just', 'only', 'or', 'since', 'until'})*

Words before “then” that make it a temporal adverb or the second half of a conditional.

<a id="hermeneia.rules.linkage.adverbial_position.CONDITIONALS"></a>

### hermeneia.rules.linkage.adverbial_position.CONDITIONALS *= frozenset({'if', 'once', 'when', 'whenever'})*

after one of them, “then” may introduce the consequence.

* **Type:**
  Words opening a conditional or temporal clause

<a id="hermeneia.rules.linkage.adverbial_position.CLAUSE_BREAKS"></a>

### hermeneia.rules.linkage.adverbial_position.CLAUSE_BREAKS *= frozenset({'(', ':', ';', '—'})*

Punctuation after which an adverbial opens a clause of its own.

<a id="hermeneia.rules.linkage.adverbial_position.AdverbialPositionRule"></a>

### *class* hermeneia.rules.linkage.adverbial_position.AdverbialPositionRule(settings)

Bases: [`AnnotatedRule`](rules-base.md#hermeneia.rules.base.AnnotatedRule)

Report a sentence adverbial reached in the middle of its sentence.

“A user writing a query therefore names …” relates two sentences, yet the relation arrives
after the reader has parsed the clause carrying it. The adverbial belongs at the boundary:
“Therefore, a user …”.

<a id="hermeneia.rules.linkage.adverbial_position.AdverbialPositionRule.metadata"></a>

#### metadata *: ClassVar[[RuleMetadata](rules-base.md#hermeneia.rules.base.RuleMetadata)]* *= RuleMetadata(rule_id='linkage.adverbial_position', label='Sentence adverbial belongs at the front of its sentence', layer=<Layer.LOCAL_DISCOURSE: 'local_discourse'>, tractability=<Tractability.CLASS_B: 'class_b'>, kind=<RuleKind.SOFT_HEURISTIC: 'soft_heuristic'>, default_severity=<Severity.WARNING: 'warning'>, supported_languages=frozenset({'en'}), default_weight=1.0, default_options={}, profiles_active=frozenset(), abstain_when_flags=frozenset(), evidence_fields=('check',), suggestion_mode=<SuggestionMode.TACTIC_ONLY: 'tactic_only'>, experimental=False)*

Configured value for `metadata`.

<a id="hermeneia.rules.linkage.adverbial_position.AdverbialPositionRule.check"></a>

#### check(doc, ctx)

Report each sentence adverbial preceded by a word of its own clause.

* **Parameters:**
  * **doc** ([*Document*](document.md#hermeneia.document.model.Document)) – Document instance to inspect.
  * **ctx** ([*RuleContext*](rules-base.md#hermeneia.rules.base.RuleContext)) – Rule evaluation context.
* **Returns:**
  One violation per adverbial placed inside its clause.
* **Return type:**
  [list](https://docs.python.org/3/builtins/stdtypes.html#list)[[Violation](rules-base.md#hermeneia.rules.base.Violation)]

<a id="hermeneia.rules.linkage.adverbial_position.register"></a>

### hermeneia.rules.linkage.adverbial_position.register(registry)

Register.

* **Parameters:**
  **registry** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Rule registry used to resolve implementations.

<a id="module-hermeneia.rules.linkage.indefinite_opening"></a>

<a id="indefinite-opening"></a>

## Indefinite opening

Rule asking whether a sentence opening on an indefinite article keeps the topic of its paragraph.

<a id="hermeneia.rules.linkage.indefinite_opening.IndefiniteOpeningRule"></a>

### *class* hermeneia.rules.linkage.indefinite_opening.IndefiniteOpeningRule(settings)

Bases: [`AnnotatedRule`](rules-base.md#hermeneia.rules.base.AnnotatedRule)

Report a sentence whose subject opens on “a” or “an”, after the first sentence of its block.

An indefinite subject presents an entity as new, so it is the usual surface form of a subject
that drifts from the topic left open by the previous sentence. A finding is a question: the
subject is correct wherever the paragraph genuinely introduces the entity there.

<a id="hermeneia.rules.linkage.indefinite_opening.IndefiniteOpeningRule.metadata"></a>

#### metadata *: ClassVar[[RuleMetadata](rules-base.md#hermeneia.rules.base.RuleMetadata)]* *= RuleMetadata(rule_id='linkage.indefinite_opening', label='Check that an indefinite subject keeps the topic', layer=<Layer.LOCAL_DISCOURSE: 'local_discourse'>, tractability=<Tractability.CLASS_B: 'class_b'>, kind=<RuleKind.SOFT_HEURISTIC: 'soft_heuristic'>, default_severity=<Severity.INFO: 'info'>, supported_languages=frozenset({'en'}), default_weight=1.0, default_options={}, profiles_active=frozenset(), abstain_when_flags=frozenset(), evidence_fields=('check',), suggestion_mode=<SuggestionMode.TACTIC_ONLY: 'tactic_only'>, experimental=False)*

Configured value for `metadata`.

<a id="hermeneia.rules.linkage.indefinite_opening.IndefiniteOpeningRule.check"></a>

#### check(doc, ctx)

Report each non-initial sentence of a block opening on an indefinite subject.

* **Parameters:**
  * **doc** ([*Document*](document.md#hermeneia.document.model.Document)) – Document instance to inspect.
  * **ctx** ([*RuleContext*](rules-base.md#hermeneia.rules.base.RuleContext)) – Rule evaluation context.
* **Returns:**
  One finding per indefinite opening.
* **Return type:**
  [list](https://docs.python.org/3/builtins/stdtypes.html#list)[[Violation](rules-base.md#hermeneia.rules.base.Violation)]

<a id="hermeneia.rules.linkage.indefinite_opening.register"></a>

### hermeneia.rules.linkage.indefinite_opening.register(registry)

Register.

* **Parameters:**
  **registry** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Rule registry used to resolve implementations.

<a id="module-hermeneia.rules.linkage.unstated_modality"></a>

<a id="unstated-modality"></a>

## Unstated modality

Rule asking whether a consequence states its modality.

<a id="hermeneia.rules.linkage.unstated_modality.CONSEQUENCE_MARKERS"></a>

### hermeneia.rules.linkage.unstated_modality.CONSEQUENCE_MARKERS *= frozenset({'consequently', 'hence', 'so', 'therefore', 'thus'})*

Adverbials announcing a consequence.

<a id="hermeneia.rules.linkage.unstated_modality.UnstatedModalityRule"></a>

### *class* hermeneia.rules.linkage.unstated_modality.UnstatedModalityRule(settings)

Bases: [`AnnotatedRule`](rules-base.md#hermeneia.rules.base.AnnotatedRule)

Report a consequence whose main verb carries no modal.

“Therefore, a user names only the declared fields” reads as a report of fact, although
the sentence may state an obligation or a possibility. A finding is a question: a fact or a
definition takes the indicative.

<a id="hermeneia.rules.linkage.unstated_modality.UnstatedModalityRule.metadata"></a>

#### metadata *: ClassVar[[RuleMetadata](rules-base.md#hermeneia.rules.base.RuleMetadata)]* *= RuleMetadata(rule_id='linkage.unstated_modality', label='Check that a consequence states its modality', layer=<Layer.LOCAL_DISCOURSE: 'local_discourse'>, tractability=<Tractability.CLASS_B: 'class_b'>, kind=<RuleKind.SOFT_HEURISTIC: 'soft_heuristic'>, default_severity=<Severity.INFO: 'info'>, supported_languages=frozenset({'en'}), default_weight=1.0, default_options={}, profiles_active=frozenset(), abstain_when_flags=frozenset(), evidence_fields=('check',), suggestion_mode=<SuggestionMode.TACTIC_ONLY: 'tactic_only'>, experimental=False)*

Configured value for `metadata`.

<a id="hermeneia.rules.linkage.unstated_modality.UnstatedModalityRule.check"></a>

#### check(doc, ctx)

Report each sentence opening on a consequence marker whose main verb has no modal.

* **Parameters:**
  * **doc** ([*Document*](document.md#hermeneia.document.model.Document)) – Document instance to inspect.
  * **ctx** ([*RuleContext*](rules-base.md#hermeneia.rules.base.RuleContext)) – Rule evaluation context.
* **Returns:**
  One finding per consequence in the indicative.
* **Return type:**
  [list](https://docs.python.org/3/builtins/stdtypes.html#list)[[Violation](rules-base.md#hermeneia.rules.base.Violation)]

<a id="hermeneia.rules.linkage.unstated_modality.register"></a>

### hermeneia.rules.linkage.unstated_modality.register(registry)

Register.

* **Parameters:**
  **registry** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Rule registry used to resolve implementations.

<a id="module-hermeneia.rules.linkage.clause_subject"></a>

<a id="clause-subject"></a>

## Clause subject

Rule asking whether the subject of a subordinate clause is known to the reader.

<a id="hermeneia.rules.linkage.clause_subject.STATEMENT_VERBS"></a>

### hermeneia.rules.linkage.clause_subject.STATEMENT_VERBS *= frozenset({'define', 'describe', 'detail', 'display', 'explain', 'give', 'illustrate', 'indicate', 'list', 'name', 'report', 'show', 'specify', 'state', 'summarize'})*

Verbs by which a content is displayed or stated in a text.

<a id="hermeneia.rules.linkage.clause_subject.ClauseSubjectRule"></a>

### *class* hermeneia.rules.linkage.clause_subject.ClauseSubjectRule(settings)

Bases: [`AnnotatedRule`](rules-base.md#hermeneia.rules.base.AnnotatedRule)

Report an adverbial, comparative or relative clause whose subject may be new to the reader.

The constructions reported are:

- an indefinite subject, as in “when a file loads the module”;
- a subject whose noun occurs nowhere earlier;
- a comparative clause stating its content through an agent, as in “as the following sections
  describe”;
- a “whose” clause whose noun is an object, as in “whose keys the file reads”;
- an object relative missed by the rule `syntax.object_relative` because its verb is read as a
  noun by the parser, as in “the keys that the report names”.

A finding is a question: an indefinite subject is correct wherever it names a known kind.

<a id="hermeneia.rules.linkage.clause_subject.ClauseSubjectRule.metadata"></a>

#### metadata *: ClassVar[[RuleMetadata](rules-base.md#hermeneia.rules.base.RuleMetadata)]* *= RuleMetadata(rule_id='linkage.clause_subject', label='Check that the subject of a subordinate clause is known', layer=<Layer.LOCAL_DISCOURSE: 'local_discourse'>, tractability=<Tractability.CLASS_B: 'class_b'>, kind=<RuleKind.SOFT_HEURISTIC: 'soft_heuristic'>, default_severity=<Severity.INFO: 'info'>, supported_languages=frozenset({'en'}), default_weight=1.0, default_options={}, profiles_active=frozenset(), abstain_when_flags=frozenset(), evidence_fields=('check',), suggestion_mode=<SuggestionMode.TACTIC_ONLY: 'tactic_only'>, experimental=False)*

Configured value for `metadata`.

<a id="hermeneia.rules.linkage.clause_subject.ClauseSubjectRule.check"></a>

#### check(doc, ctx)

Report each subordinate clause whose subject may be new to the reader.

* **Parameters:**
  * **doc** ([*Document*](document.md#hermeneia.document.model.Document)) – Document instance to inspect.
  * **ctx** ([*RuleContext*](rules-base.md#hermeneia.rules.base.RuleContext)) – Rule evaluation context.
* **Returns:**
  One finding per clause.
* **Return type:**
  [list](https://docs.python.org/3/builtins/stdtypes.html#list)[[Violation](rules-base.md#hermeneia.rules.base.Violation)]

<a id="hermeneia.rules.linkage.clause_subject.register"></a>

### hermeneia.rules.linkage.clause_subject.register(registry)

Register.

* **Parameters:**
  **registry** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Rule registry used to resolve implementations.

<a id="module-hermeneia.rules.linkage.displaced_topic"></a>

<a id="displaced-topic"></a>

## Displaced topic

Rule asking whether a known object was displaced behind a new subject.

<a id="hermeneia.rules.linkage.displaced_topic.VERB_OBJECTS"></a>

### hermeneia.rules.linkage.displaced_topic.VERB_OBJECTS *= frozenset({'dative', 'dobj', 'obj'})*

Dependency labels of the object of a verb.

<a id="hermeneia.rules.linkage.displaced_topic.DEFINITE"></a>

### hermeneia.rules.linkage.displaced_topic.DEFINITE *= frozenset({'that', 'the', 'these', 'this', 'those'})*

Determiners of a definite noun phrase, besides a possessive.

<a id="hermeneia.rules.linkage.displaced_topic.DisplacedTopicRule"></a>

### *class* hermeneia.rules.linkage.displaced_topic.DisplacedTopicRule(settings)

Bases: [`AnnotatedRule`](rules-base.md#hermeneia.rules.base.AnnotatedRule)

Report a definite noun phrase repeated as an object behind a new subject.

In “The archive holds the index. A script reads the index.”, the index is known, although it
returns as an object after a subject that enters there. A finding is a question: the subject is
correct wherever it is advanced by the paragraph.

<a id="hermeneia.rules.linkage.displaced_topic.DisplacedTopicRule.metadata"></a>

#### metadata *: ClassVar[[RuleMetadata](rules-base.md#hermeneia.rules.base.RuleMetadata)]* *= RuleMetadata(rule_id='linkage.displaced_topic', label='Check that the topic is not hidden as a repeated object', layer=<Layer.LOCAL_DISCOURSE: 'local_discourse'>, tractability=<Tractability.CLASS_B: 'class_b'>, kind=<RuleKind.SOFT_HEURISTIC: 'soft_heuristic'>, default_severity=<Severity.INFO: 'info'>, supported_languages=frozenset({'en'}), default_weight=1.0, default_options={}, profiles_active=frozenset(), abstain_when_flags=frozenset(), evidence_fields=('check',), suggestion_mode=<SuggestionMode.TACTIC_ONLY: 'tactic_only'>, experimental=False)*

Configured value for `metadata`.

<a id="hermeneia.rules.linkage.displaced_topic.DisplacedTopicRule.check"></a>

#### check(doc, ctx)

Report each object repeating a definite noun of the previous sentence.

* **Parameters:**
  * **doc** ([*Document*](document.md#hermeneia.document.model.Document)) – Document instance to inspect.
  * **ctx** ([*RuleContext*](rules-base.md#hermeneia.rules.base.RuleContext)) – Rule evaluation context.
* **Returns:**
  One finding per repeated object.
* **Return type:**
  [list](https://docs.python.org/3/builtins/stdtypes.html#list)[[Violation](rules-base.md#hermeneia.rules.base.Violation)]

<a id="hermeneia.rules.linkage.displaced_topic.register"></a>

### hermeneia.rules.linkage.displaced_topic.register(registry)

Register.

* **Parameters:**
  **registry** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Rule registry used to resolve implementations.

<a id="module-hermeneia.rules.linkage.row_subject"></a>

<a id="row-subject"></a>

## Row subject

Rule asking whether the subject of a clause in a table cell is known from its row.

<a id="hermeneia.rules.linkage.row_subject.RowSubjectRule"></a>

### *class* hermeneia.rules.linkage.row_subject.RowSubjectRule(settings)

Bases: [`AnnotatedRule`](rules-base.md#hermeneia.rules.base.AnnotatedRule)

Report a subject absent from the earlier cells of its row and from the text before the table.

Each row is read alone, so a known object cannot be supplied by another row. The subject of an
adverbial or a comparative clause is left to the rule `linkage.clause_subject`.

<a id="hermeneia.rules.linkage.row_subject.RowSubjectRule.metadata"></a>

#### metadata *: ClassVar[[RuleMetadata](rules-base.md#hermeneia.rules.base.RuleMetadata)]* *= RuleMetadata(rule_id='linkage.row_subject', label='Check that the subject of a table cell is known from its row', layer=<Layer.LOCAL_DISCOURSE: 'local_discourse'>, tractability=<Tractability.CLASS_B: 'class_b'>, kind=<RuleKind.SOFT_HEURISTIC: 'soft_heuristic'>, default_severity=<Severity.INFO: 'info'>, supported_languages=frozenset({'en'}), default_weight=1.0, default_options={}, profiles_active=frozenset(), abstain_when_flags=frozenset(), evidence_fields=('check',), suggestion_mode=<SuggestionMode.TACTIC_ONLY: 'tactic_only'>, experimental=False)*

Configured value for `metadata`.

<a id="hermeneia.rules.linkage.row_subject.RowSubjectRule.check"></a>

#### check(doc, ctx)

Report each subject of a table cell with no earlier mention.

* **Parameters:**
  * **doc** ([*Document*](document.md#hermeneia.document.model.Document)) – Document instance to inspect.
  * **ctx** ([*RuleContext*](rules-base.md#hermeneia.rules.base.RuleContext)) – Rule evaluation context.
* **Returns:**
  One finding per subject.
* **Return type:**
  [list](https://docs.python.org/3/builtins/stdtypes.html#list)[[Violation](rules-base.md#hermeneia.rules.base.Violation)]

<a id="hermeneia.rules.linkage.row_subject.register"></a>

### hermeneia.rules.linkage.row_subject.register(registry)

Register.

* **Parameters:**
  **registry** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Rule registry used to resolve implementations.

<a id="module-hermeneia.rules.linkage.component_subject"></a>

<a id="component-subject"></a>

## Component subject

Rule asking whether a component is named before the function sought by the reader.

<a id="hermeneia.rules.linkage.component_subject.DEFAULT_COMPONENTS"></a>

### hermeneia.rules.linkage.component_subject.DEFAULT_COMPONENTS *= ('adapter', 'builder', 'checker', 'class', 'command', 'comparator', 'component', 'engine', 'environment', 'file', 'function', 'hook', 'key', 'layer', 'library', 'linter', 'macro', 'method', 'module', 'option', 'package', 'parameter', 'parser', 'plugin', 'program', 'registry', 'script', 'setting', 'skin', 'template', 'theme', 'tool', 'workflow')*

Nouns naming a technical component; the list can be replaced with the option `components`.

<a id="hermeneia.rules.linkage.component_subject.VERB_OBJECTS"></a>

### hermeneia.rules.linkage.component_subject.VERB_OBJECTS *= frozenset({'dobj', 'obj'})*

Dependency labels of the object of a verb.

<a id="hermeneia.rules.linkage.component_subject.KIND_TAGS"></a>

### hermeneia.rules.linkage.component_subject.KIND_TAGS *= frozenset({'ADJ', 'NOUN', 'PROPN'})*

Parts of speech given by the parser to the noun before a code span, as in “the key x”.

<a id="hermeneia.rules.linkage.component_subject.ComponentSubjectRule"></a>

### *class* hermeneia.rules.linkage.component_subject.ComponentSubjectRule(settings)

Bases: [`AnnotatedRule`](rules-base.md#hermeneia.rules.base.AnnotatedRule)

Report an active clause whose subject is a component and whose object is its function.

In “The script converts the records”, the script is met first by a reader who looks for the
conversion of the records. The function should then lead: “The records are converted by the
script”. A finding is a question. The component may stay the subject only in four cases:

- the clause announces the organization of a document;
- the clause defines the component or lists its parts, right after the component is introduced;
- the clause states a requirement on the component or a property of it, in a paragraph whose
  topic is that component;
- the inversion of the clause would hide the person who holds a duty, replace the imperative of
  a step, or delay the verb behind a long subject.

<a id="hermeneia.rules.linkage.component_subject.ComponentSubjectRule.metadata"></a>

#### metadata *: ClassVar[[RuleMetadata](rules-base.md#hermeneia.rules.base.RuleMetadata)]* *= RuleMetadata(rule_id='linkage.component_subject', label='Check that the function sought by the reader is not preceded by its component', layer=<Layer.LOCAL_DISCOURSE: 'local_discourse'>, tractability=<Tractability.CLASS_B: 'class_b'>, kind=<RuleKind.SOFT_HEURISTIC: 'soft_heuristic'>, default_severity=<Severity.INFO: 'info'>, supported_languages=frozenset({'en'}), default_weight=1.0, default_options={'components': ('adapter', 'builder', 'checker', 'class', 'command', 'comparator', 'component', 'engine', 'environment', 'file', 'function', 'hook', 'key', 'layer', 'library', 'linter', 'macro', 'method', 'module', 'option', 'package', 'parameter', 'parser', 'plugin', 'program', 'registry', 'script', 'setting', 'skin', 'template', 'theme', 'tool', 'workflow')}, profiles_active=frozenset(), abstain_when_flags=frozenset(), evidence_fields=('check',), suggestion_mode=<SuggestionMode.TACTIC_ONLY: 'tactic_only'>, experimental=False)*

Configured value for `metadata`.

<a id="hermeneia.rules.linkage.component_subject.ComponentSubjectRule.check"></a>

#### check(doc, ctx)

Report each component acting on an object in an active clause.

* **Parameters:**
  * **doc** ([*Document*](document.md#hermeneia.document.model.Document)) – Document instance to inspect.
  * **ctx** ([*RuleContext*](rules-base.md#hermeneia.rules.base.RuleContext)) – Rule evaluation context.
* **Returns:**
  One finding per subject.
* **Return type:**
  [list](https://docs.python.org/3/builtins/stdtypes.html#list)[[Violation](rules-base.md#hermeneia.rules.base.Violation)]

<a id="hermeneia.rules.linkage.component_subject.register"></a>

### hermeneia.rules.linkage.component_subject.register(registry)

Register.

* **Parameters:**
  **registry** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Rule registry used to resolve implementations.

<a id="module-hermeneia.rules.linkage.actor_indicative"></a>

<a id="actor-indicative"></a>

## Actor indicative

Rule asking whether a clause whose subject acts under the design of the text needs a modal.

<a id="hermeneia.rules.linkage.actor_indicative.DEFAULT_ACTORS"></a>

### hermeneia.rules.linkage.actor_indicative.DEFAULT_ACTORS *= ('author', 'consumer', 'contributor', 'developer', 'document', 'maintainer', 'preamble', 'project', 'reader', 'user', 'workspace', 'writer')*

Subjects acting under the design of a text; the list can be replaced with the option `actors`.

<a id="hermeneia.rules.linkage.actor_indicative.CONDITION_OPENERS"></a>

### hermeneia.rules.linkage.actor_indicative.CONDITION_OPENERS *= frozenset({'if', 'when'})*

Openers of a condition or a time, that is, of a clause without a claim of its own.

<a id="hermeneia.rules.linkage.actor_indicative.ActorIndicativeRule"></a>

### *class* hermeneia.rules.linkage.actor_indicative.ActorIndicativeRule(settings)

Bases: [`AnnotatedRule`](rules-base.md#hermeneia.rules.base.AnnotatedRule)

Report a clause in the present indicative whose subject acts under the design of the text.

“The user keeps one copy” reads as a report of fact, although an obligation, a
recommendation or a possibility may be intended. A clause opened by “if” or “when” is left out,
because it states a condition. A finding is a question: a fact or a definition takes the
indicative.

<a id="hermeneia.rules.linkage.actor_indicative.ActorIndicativeRule.metadata"></a>

#### metadata *: ClassVar[[RuleMetadata](rules-base.md#hermeneia.rules.base.RuleMetadata)]* *= RuleMetadata(rule_id='linkage.actor_indicative', label='Check that the modality is stated for the action of a reader, an author or a document', layer=<Layer.LOCAL_DISCOURSE: 'local_discourse'>, tractability=<Tractability.CLASS_B: 'class_b'>, kind=<RuleKind.SOFT_HEURISTIC: 'soft_heuristic'>, default_severity=<Severity.INFO: 'info'>, supported_languages=frozenset({'en'}), default_weight=1.0, default_options={'actors': ('author', 'consumer', 'contributor', 'developer', 'document', 'maintainer', 'preamble', 'project', 'reader', 'user', 'workspace', 'writer')}, profiles_active=frozenset(), abstain_when_flags=frozenset(), evidence_fields=('check',), suggestion_mode=<SuggestionMode.TACTIC_ONLY: 'tactic_only'>, experimental=False)*

Configured value for `metadata`.

<a id="hermeneia.rules.linkage.actor_indicative.ActorIndicativeRule.check"></a>

#### check(doc, ctx)

Report each action of an actor stated in the present indicative.

* **Parameters:**
  * **doc** ([*Document*](document.md#hermeneia.document.model.Document)) – Document instance to inspect.
  * **ctx** ([*RuleContext*](rules-base.md#hermeneia.rules.base.RuleContext)) – Rule evaluation context.
* **Returns:**
  One finding per clause.
* **Return type:**
  [list](https://docs.python.org/3/builtins/stdtypes.html#list)[[Violation](rules-base.md#hermeneia.rules.base.Violation)]

<a id="hermeneia.rules.linkage.actor_indicative.register"></a>

### hermeneia.rules.linkage.actor_indicative.register(registry)

Register.

* **Parameters:**
  **registry** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Rule registry used to resolve implementations.

<a id="module-hermeneia.rules.linkage.removed_modal"></a>

<a id="removed-modal"></a>

## Removed modal

Rule asking whether the claim of a clause is kept by an edit that removes its modal.

<a id="hermeneia.rules.linkage.removed_modal.MODAL_RE"></a>

### hermeneia.rules.linkage.removed_modal.MODAL_RE *= re.compile('\\\\b(cannot|can|could|may|might|must|shall|should|will|would)\\\\b', re.IGNORECASE)*

A modal, with “cannot” read as “can”.

<a id="hermeneia.rules.linkage.removed_modal.CODE_SPAN_RE"></a>

### hermeneia.rules.linkage.removed_modal.CODE_SPAN_RE *= re.compile('\`[^\`]\*\`')*

An inline code span, that is, quoted material without a claim.

<a id="hermeneia.rules.linkage.removed_modal.RemovedModalRule"></a>

### *class* hermeneia.rules.linkage.removed_modal.RemovedModalRule(settings)

Bases: [`AnnotatedRule`](rules-base.md#hermeneia.rules.base.AnnotatedRule)

Report a line that lost a modal since the base revision of the run.

A possibility is turned into a report of fact by the removal of “can” from “the module can be
loaded by its name”. The former text of each line comes from the field `Document.base_lines`,
filled under the option `--changed` only, so no line is reported in another run. A finding is
a question: the removal is correct when a fact or a definition is stated by the clause.

<a id="hermeneia.rules.linkage.removed_modal.RemovedModalRule.metadata"></a>

#### metadata *: ClassVar[[RuleMetadata](rules-base.md#hermeneia.rules.base.RuleMetadata)]* *= RuleMetadata(rule_id='linkage.removed_modal', label='Check that the modality of a clause is kept by an edit', layer=<Layer.LOCAL_DISCOURSE: 'local_discourse'>, tractability=<Tractability.CLASS_B: 'class_b'>, kind=<RuleKind.SOFT_HEURISTIC: 'soft_heuristic'>, default_severity=<Severity.INFO: 'info'>, supported_languages=frozenset({'en'}), default_weight=1.0, default_options={}, profiles_active=frozenset(), abstain_when_flags=frozenset(), evidence_fields=('check',), suggestion_mode=<SuggestionMode.TACTIC_ONLY: 'tactic_only'>, experimental=False)*

Configured value for `metadata`.

<a id="hermeneia.rules.linkage.removed_modal.RemovedModalRule.check"></a>

#### check(doc, ctx)

Report each changed line holding fewer occurrences of a modal than its former text.

* **Parameters:**
  * **doc** ([*Document*](document.md#hermeneia.document.model.Document)) – Document instance to inspect.
  * **ctx** ([*RuleContext*](rules-base.md#hermeneia.rules.base.RuleContext)) – Rule evaluation context.
* **Returns:**
  One finding per line.
* **Return type:**
  [list](https://docs.python.org/3/builtins/stdtypes.html#list)[[Violation](rules-base.md#hermeneia.rules.base.Violation)]

<a id="hermeneia.rules.linkage.removed_modal.register"></a>

### hermeneia.rules.linkage.removed_modal.register(registry)

Register.

* **Parameters:**
  **registry** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Rule registry used to resolve implementations.
