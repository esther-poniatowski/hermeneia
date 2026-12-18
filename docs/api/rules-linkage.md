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

#### metadata *: ClassVar[[RuleMetadata](rules-base.md#hermeneia.rules.base.RuleMetadata)]* *= RuleMetadata(rule_id='linkage.stress_position', label='Sentence stress position appears weak', layer=<Layer.LOCAL_DISCOURSE: 'local_discourse'>, tractability=<Tractability.CLASS_B: 'class_b'>, kind=<RuleKind.SOFT_HEURISTIC: 'soft_heuristic'>, default_severity=<Severity.INFO: 'info'>, supported_languages=frozenset({'en'}), default_weight=1.0, default_options={}, profiles_active=frozenset(), abstain_when_flags=frozenset({'heavy_math_masking', 'symbol_dense_sentence'}), evidence_fields=('final_token',), suggestion_mode=<SuggestionMode.TACTIC_ONLY: 'tactic_only'>, experimental=False)*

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
