<a id="rules-syntax"></a>

# Rules — syntax

Syntax-layer rules covering sentence length, embedding depth, and clause structure.

<a id="module-hermeneia.rules.syntax.embedding_depth"></a>

<a id="embedding-depth"></a>

## Embedding depth

Detect sentences with high syntactic embedding depth.

<a id="hermeneia.rules.syntax.embedding_depth.EmbeddingDepthRule"></a>

### *class* hermeneia.rules.syntax.embedding_depth.EmbeddingDepthRule(settings)

Bases: [`AnnotatedRule`](rules-base.md#hermeneia.rules.base.AnnotatedRule)

Embeddingdepthrule.

<a id="hermeneia.rules.syntax.embedding_depth.EmbeddingDepthRule.metadata"></a>

#### metadata *: ClassVar[[RuleMetadata](rules-base.md#hermeneia.rules.base.RuleMetadata)]* *= RuleMetadata(rule_id='syntax.embedding_depth', label='Sentence embedding depth is likely to require multiple reads', layer=<Layer.LOCAL_DISCOURSE: 'local_discourse'>, tractability=<Tractability.CLASS_B: 'class_b'>, kind=<RuleKind.SOFT_HEURISTIC: 'soft_heuristic'>, default_severity=<Severity.WARNING: 'warning'>, supported_languages=frozenset({'en'}), default_weight=1.0, default_options={'apply_block_kinds': ('paragraph',), 'max_dependency_depth': 5, 'max_embedding_markers': 4, 'min_sentence_words': 14}, profiles_active=frozenset(), abstain_when_flags=frozenset({'blockquote_context', 'table_cell_context', 'heavy_math_masking', 'symbol_dense_sentence', 'list_item_context', 'heading_context'}), evidence_fields=('signal_source', 'dependency_depth', 'embedding_markers'), suggestion_mode=<SuggestionMode.TACTIC_ONLY: 'tactic_only'>, experimental=False)*

Configured value for `metadata`.

<a id="hermeneia.rules.syntax.embedding_depth.EmbeddingDepthRule.check"></a>

#### check(doc, ctx)

Check.

* **Parameters:**
  * **doc** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Document instance to inspect.
  * **ctx** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Rule evaluation context.
* **Returns:**
  Resulting value produced by this call.
* **Return type:**
  [object](https://docs.python.org/3/builtins/functions.html#object)

<a id="hermeneia.rules.syntax.embedding_depth.register"></a>

### hermeneia.rules.syntax.embedding_depth.register(registry)

Register.

* **Parameters:**
  **registry** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Rule registry used to resolve implementations.

<a id="module-hermeneia.rules.syntax.long_inline_enumeration"></a>

<a id="long-inline-enumeration"></a>

## Long inline enumeration

Detect long inline enumerations that should be converted to lists.

<a id="hermeneia.rules.syntax.long_inline_enumeration.LongInlineEnumerationRule"></a>

### *class* hermeneia.rules.syntax.long_inline_enumeration.LongInlineEnumerationRule(settings)

Bases: [`AnnotatedRule`](rules-base.md#hermeneia.rules.base.AnnotatedRule)

Longinlineenumerationrule.

<a id="hermeneia.rules.syntax.long_inline_enumeration.LongInlineEnumerationRule.metadata"></a>

#### metadata *: ClassVar[[RuleMetadata](rules-base.md#hermeneia.rules.base.RuleMetadata)]* *= RuleMetadata(rule_id='syntax.long_inline_enumeration', label='Long inline enumerations should be split into list format', layer=<Layer.SURFACE_STYLE: 'surface_style'>, tractability=<Tractability.CLASS_A: 'class_a'>, kind=<RuleKind.HARD_CONSTRAINT: 'hard_constraint'>, default_severity=<Severity.WARNING: 'warning'>, supported_languages=frozenset({'en'}), default_weight=1.0, default_options={'max_items': 4}, profiles_active=frozenset(), abstain_when_flags=frozenset(), evidence_fields=('item_count', 'max_items'), suggestion_mode=<SuggestionMode.TACTIC_ONLY: 'tactic_only'>, experimental=False)*

Configured value for `metadata`.

<a id="hermeneia.rules.syntax.long_inline_enumeration.LongInlineEnumerationRule.check"></a>

#### check(doc, ctx)

Check.

* **Parameters:**
  * **doc** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Document instance to inspect.
  * **ctx** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Rule evaluation context.
* **Returns:**
  Resulting value produced by this call.
* **Return type:**
  [object](https://docs.python.org/3/builtins/functions.html#object)

<a id="hermeneia.rules.syntax.long_inline_enumeration.register"></a>

### hermeneia.rules.syntax.long_inline_enumeration.register(registry)

Register.

* **Parameters:**
  **registry** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Rule registry used to resolve implementations.

<a id="module-hermeneia.rules.syntax.multi_action_sentence"></a>

<a id="multi-action-sentence"></a>

## Multi-action sentence

Detect sentences that stack multiple load-bearing actions.

<a id="hermeneia.rules.syntax.multi_action_sentence.MultiActionSentenceRule"></a>

### *class* hermeneia.rules.syntax.multi_action_sentence.MultiActionSentenceRule(settings)

Bases: [`AnnotatedRule`](rules-base.md#hermeneia.rules.base.AnnotatedRule)

Multiactionsentencerule.

<a id="hermeneia.rules.syntax.multi_action_sentence.MultiActionSentenceRule.metadata"></a>

#### metadata *: ClassVar[[RuleMetadata](rules-base.md#hermeneia.rules.base.RuleMetadata)]* *= RuleMetadata(rule_id='syntax.multi_action_sentence', label='Keep one primary action per sentence', layer=<Layer.LOCAL_DISCOURSE: 'local_discourse'>, tractability=<Tractability.CLASS_B: 'class_b'>, kind=<RuleKind.SOFT_HEURISTIC: 'soft_heuristic'>, default_severity=<Severity.WARNING: 'warning'>, supported_languages=frozenset({'en'}), default_weight=1.0, default_options={'max_load_bearing_verbs': 1, 'require_coordination_marker': True, 'apply_block_kinds': ('paragraph',), 'coordination_markers': ('and', 'while', 'whereas', 'then', ';')}, profiles_active=frozenset(), abstain_when_flags=frozenset({'blockquote_context', 'list_item_context', 'table_cell_context', 'heavy_math_masking', 'symbol_dense_sentence', 'fragment_sentence', 'heading_context'}), evidence_fields=('action_count', 'verbs', 'coordination_signal'), suggestion_mode=<SuggestionMode.TACTIC_ONLY: 'tactic_only'>, experimental=False)*

Configured value for `metadata`.

<a id="hermeneia.rules.syntax.multi_action_sentence.MultiActionSentenceRule.check"></a>

#### check(doc, ctx)

Check.

<a id="hermeneia.rules.syntax.multi_action_sentence.register"></a>

### hermeneia.rules.syntax.multi_action_sentence.register(registry)

Register.

<a id="module-hermeneia.rules.syntax.passive_voice"></a>

<a id="passive-voice"></a>

## Passive voice

Passive-voice diagnostics for sentence openings.

<a id="hermeneia.rules.syntax.passive_voice.PassiveVoiceRule"></a>

### *class* hermeneia.rules.syntax.passive_voice.PassiveVoiceRule(settings)

Bases: [`AnnotatedRule`](rules-base.md#hermeneia.rules.base.AnnotatedRule)

Passivevoicerule.

<a id="hermeneia.rules.syntax.passive_voice.PassiveVoiceRule.metadata"></a>

#### metadata *: ClassVar[[RuleMetadata](rules-base.md#hermeneia.rules.base.RuleMetadata)]* *= RuleMetadata(rule_id='syntax.passive_voice', label='Prefer active voice in sentence openings', layer=<Layer.SURFACE_STYLE: 'surface_style'>, tractability=<Tractability.CLASS_B: 'class_b'>, kind=<RuleKind.SOFT_HEURISTIC: 'soft_heuristic'>, default_severity=<Severity.WARNING: 'warning'>, supported_languages=frozenset({'en'}), default_weight=1.0, default_options={'apply_block_kinds': ('paragraph',), 'allow_topic_preserving_passive': True, 'min_topic_overlap_for_passive_exemption': 0.22, 'topic_subject_determiners': ('this', 'that', 'these', 'those')}, profiles_active=frozenset(), abstain_when_flags=frozenset({'blockquote_context', 'table_cell_context', 'heavy_math_masking', 'symbol_dense_sentence', 'list_item_context', 'heading_context'}), evidence_fields=('auxiliary', 'participle', 'dependency_signal'), suggestion_mode=<SuggestionMode.TACTIC_ONLY: 'tactic_only'>, experimental=False)*

Configured value for `metadata`.

<a id="hermeneia.rules.syntax.passive_voice.PassiveVoiceRule.check"></a>

#### check(doc, ctx)

Check.

* **Parameters:**
  * **doc** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Document instance to inspect.
  * **ctx** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Rule evaluation context.
* **Returns:**
  Resulting value produced by this call.
* **Return type:**
  [object](https://docs.python.org/3/builtins/functions.html#object)

<a id="hermeneia.rules.syntax.passive_voice.register"></a>

### hermeneia.rules.syntax.passive_voice.register(registry)

Register.

* **Parameters:**
  **registry** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Rule registry used to resolve implementations.

<a id="module-hermeneia.rules.syntax.sentence_length"></a>

<a id="sentence-length"></a>

## Sentence length

Sentence-length diagnostics.

<a id="hermeneia.rules.syntax.sentence_length.SentenceLengthRule"></a>

### *class* hermeneia.rules.syntax.sentence_length.SentenceLengthRule(settings)

Bases: [`AnnotatedRule`](rules-base.md#hermeneia.rules.base.AnnotatedRule)

Sentencelengthrule.

<a id="hermeneia.rules.syntax.sentence_length.SentenceLengthRule.metadata"></a>

#### metadata *: ClassVar[[RuleMetadata](rules-base.md#hermeneia.rules.base.RuleMetadata)]* *= RuleMetadata(rule_id='syntax.sentence_length', label='Sentence exceeds the profile target length', layer=<Layer.SURFACE_STYLE: 'surface_style'>, tractability=<Tractability.CLASS_A: 'class_a'>, kind=<RuleKind.DIAGNOSTIC_METRIC: 'diagnostic_metric'>, default_severity=<Severity.WARNING: 'warning'>, supported_languages=frozenset({'en'}), default_weight=1.0, default_options={'max_words': 28}, profiles_active=frozenset(), abstain_when_flags=frozenset(), evidence_fields=('word_count',), suggestion_mode=<SuggestionMode.TACTIC_ONLY: 'tactic_only'>, experimental=False)*

Configured value for `metadata`.

<a id="hermeneia.rules.syntax.sentence_length.SentenceLengthRule.check"></a>

#### check(doc, ctx)

Check.

* **Parameters:**
  * **doc** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Document instance to inspect.
  * **ctx** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Rule evaluation context.
* **Returns:**
  Resulting value produced by this call.
* **Return type:**
  [object](https://docs.python.org/3/builtins/functions.html#object)

<a id="hermeneia.rules.syntax.sentence_length.register"></a>

### hermeneia.rules.syntax.sentence_length.register(registry)

Register.

* **Parameters:**
  **registry** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Rule registry used to resolve implementations.

<a id="module-hermeneia.rules.syntax.subject_verb_distance"></a>

<a id="subject-verb-distance"></a>

## Subject-verb distance

Subject-to-main-verb distance diagnostics.

<a id="hermeneia.rules.syntax.subject_verb_distance.SubjectVerbDistanceRule"></a>

### *class* hermeneia.rules.syntax.subject_verb_distance.SubjectVerbDistanceRule(settings)

Bases: [`AnnotatedRule`](rules-base.md#hermeneia.rules.base.AnnotatedRule)

Subjectverbdistancerule.

<a id="hermeneia.rules.syntax.subject_verb_distance.SubjectVerbDistanceRule.metadata"></a>

#### metadata *: ClassVar[[RuleMetadata](rules-base.md#hermeneia.rules.base.RuleMetadata)]* *= RuleMetadata(rule_id='syntax.subject_verb_distance', label='Subject and main verb are too far apart', layer=<Layer.LOCAL_DISCOURSE: 'local_discourse'>, tractability=<Tractability.CLASS_B: 'class_b'>, kind=<RuleKind.SOFT_HEURISTIC: 'soft_heuristic'>, default_severity=<Severity.WARNING: 'warning'>, supported_languages=frozenset({'en'}), default_weight=1.0, default_options={'max_distance': 8, 'apply_block_kinds': ('paragraph',)}, profiles_active=frozenset(), abstain_when_flags=frozenset({'blockquote_context', 'list_item_context', 'table_cell_context', 'heavy_math_masking', 'symbol_dense_sentence', 'fragment_sentence', 'heading_context'}), evidence_fields=('distance', 'subject_token', 'root_token'), suggestion_mode=<SuggestionMode.TACTIC_ONLY: 'tactic_only'>, experimental=False)*

Configured value for `metadata`.

<a id="hermeneia.rules.syntax.subject_verb_distance.SubjectVerbDistanceRule.check"></a>

#### check(doc, ctx)

Check.

* **Parameters:**
  * **doc** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Document instance to inspect.
  * **ctx** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Rule evaluation context.
* **Returns:**
  Resulting value produced by this call.
* **Return type:**
  [object](https://docs.python.org/3/builtins/functions.html#object)

<a id="hermeneia.rules.syntax.subject_verb_distance.register"></a>

### hermeneia.rules.syntax.subject_verb_distance.register(registry)

Register.

* **Parameters:**
  **registry** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Rule registry used to resolve implementations.

<a id="module-hermeneia.rules.syntax.subordinate_clause"></a>

<a id="subordinate-clause"></a>

## Subordinate clause

Subordinate-clause load diagnostics.

<a id="hermeneia.rules.syntax.subordinate_clause.SubordinateClauseRule"></a>

### *class* hermeneia.rules.syntax.subordinate_clause.SubordinateClauseRule(settings)

Bases: [`AnnotatedRule`](rules-base.md#hermeneia.rules.base.AnnotatedRule)

Subordinateclauserule.

<a id="hermeneia.rules.syntax.subordinate_clause.SubordinateClauseRule.metadata"></a>

#### metadata *: ClassVar[[RuleMetadata](rules-base.md#hermeneia.rules.base.RuleMetadata)]* *= RuleMetadata(rule_id='syntax.subordinate_clause', label='Sentence carries too many subordinate clauses', layer=<Layer.LOCAL_DISCOURSE: 'local_discourse'>, tractability=<Tractability.CLASS_B: 'class_b'>, kind=<RuleKind.SOFT_HEURISTIC: 'soft_heuristic'>, default_severity=<Severity.WARNING: 'warning'>, supported_languages=frozenset({'en'}), default_weight=1.0, default_options={'max_subordinate_clauses': 2, 'apply_block_kinds': ('paragraph',)}, profiles_active=frozenset(), abstain_when_flags=frozenset({'blockquote_context', 'table_cell_context', 'heavy_math_masking', 'symbol_dense_sentence', 'list_item_context', 'heading_context'}), evidence_fields=('subordinate_count', 'signal_source'), suggestion_mode=<SuggestionMode.TACTIC_ONLY: 'tactic_only'>, experimental=False)*

Configured value for `metadata`.

<a id="hermeneia.rules.syntax.subordinate_clause.SubordinateClauseRule.check"></a>

#### check(doc, ctx)

Check.

* **Parameters:**
  * **doc** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Document instance to inspect.
  * **ctx** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Rule evaluation context.
* **Returns:**
  Resulting value produced by this call.
* **Return type:**
  [object](https://docs.python.org/3/builtins/functions.html#object)

<a id="hermeneia.rules.syntax.subordinate_clause.register"></a>

### hermeneia.rules.syntax.subordinate_clause.register(registry)

Register.

* **Parameters:**
  **registry** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Rule registry used to resolve implementations.

<a id="module-hermeneia.rules.syntax.missing_relative_pronoun"></a>

<a id="missing-relative-pronoun"></a>

## Missing relative pronoun

Rule reporting a restrictive relative clause written without its relativizer.

<a id="hermeneia.rules.syntax.missing_relative_pronoun.MissingRelativePronounRule"></a>

### *class* hermeneia.rules.syntax.missing_relative_pronoun.MissingRelativePronounRule(settings)

Bases: [`AnnotatedRule`](rules-base.md#hermeneia.rules.base.AnnotatedRule)

Report a noun followed directly by the subject of its relative clause.

In “the checks a file must pass”, a reader first parses “a file” as a new constituent, and
backtracks when the relative verb arrives.

<a id="hermeneia.rules.syntax.missing_relative_pronoun.MissingRelativePronounRule.metadata"></a>

#### metadata *: ClassVar[[RuleMetadata](rules-base.md#hermeneia.rules.base.RuleMetadata)]* *= RuleMetadata(rule_id='syntax.missing_relative_pronoun', label='Restrictive relative clause needs its pronoun', layer=<Layer.SURFACE_STYLE: 'surface_style'>, tractability=<Tractability.CLASS_B: 'class_b'>, kind=<RuleKind.SOFT_HEURISTIC: 'soft_heuristic'>, default_severity=<Severity.WARNING: 'warning'>, supported_languages=frozenset({'en'}), default_weight=1.0, default_options={}, profiles_active=frozenset(), abstain_when_flags=frozenset(), evidence_fields=('check',), suggestion_mode=<SuggestionMode.TACTIC_ONLY: 'tactic_only'>, experimental=False)*

Configured value for `metadata`.

<a id="hermeneia.rules.syntax.missing_relative_pronoun.MissingRelativePronounRule.check"></a>

#### check(doc, ctx)

Report each relative clause with a subject and no relativizer.

* **Parameters:**
  * **doc** ([*Document*](document.md#hermeneia.document.model.Document)) – Document instance to inspect.
  * **ctx** ([*RuleContext*](rules-base.md#hermeneia.rules.base.RuleContext)) – Rule evaluation context.
* **Returns:**
  One violation per clause omitting its relativizer.
* **Return type:**
  [list](https://docs.python.org/3/builtins/stdtypes.html#list)[[Violation](rules-base.md#hermeneia.rules.base.Violation)]

<a id="hermeneia.rules.syntax.missing_relative_pronoun.register"></a>

### hermeneia.rules.syntax.missing_relative_pronoun.register(registry)

Register.

* **Parameters:**
  **registry** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Rule registry used to resolve implementations.

<a id="module-hermeneia.rules.syntax.object_relative"></a>

<a id="object-relative"></a>

## Object relative

Rule reporting a noun phrase that carries an object relative clause.

<a id="hermeneia.rules.syntax.object_relative.ObjectRelativeRule"></a>

### *class* hermeneia.rules.syntax.object_relative.ObjectRelativeRule(settings)

Bases: [`AnnotatedRule`](rules-base.md#hermeneia.rules.base.AnnotatedRule)

Report a relative clause whose head noun fills its object slot.

In “the specifications that each layer fixes”, a new subject intervenes, so the reader holds two
noun phrases and an unresolved dependency until the relative verb arrives. A clause omitting its
relativizer is reported by `syntax.missing_relative_pronoun` instead.

<a id="hermeneia.rules.syntax.object_relative.ObjectRelativeRule.metadata"></a>

#### metadata *: ClassVar[[RuleMetadata](rules-base.md#hermeneia.rules.base.RuleMetadata)]* *= RuleMetadata(rule_id='syntax.object_relative', label='Noun phrase carries an object relative clause', layer=<Layer.SURFACE_STYLE: 'surface_style'>, tractability=<Tractability.CLASS_B: 'class_b'>, kind=<RuleKind.SOFT_HEURISTIC: 'soft_heuristic'>, default_severity=<Severity.WARNING: 'warning'>, supported_languages=frozenset({'en'}), default_weight=1.0, default_options={}, profiles_active=frozenset(), abstain_when_flags=frozenset(), evidence_fields=('check',), suggestion_mode=<SuggestionMode.TACTIC_ONLY: 'tactic_only'>, experimental=False)*

Configured value for `metadata`.

<a id="hermeneia.rules.syntax.object_relative.ObjectRelativeRule.check"></a>

#### check(doc, ctx)

Report each relative clause holding a relativizer followed by a distinct subject.

* **Parameters:**
  * **doc** ([*Document*](document.md#hermeneia.document.model.Document)) – Document instance to inspect.
  * **ctx** ([*RuleContext*](rules-base.md#hermeneia.rules.base.RuleContext)) – Rule evaluation context.
* **Returns:**
  One violation per object relative.
* **Return type:**
  [list](https://docs.python.org/3/builtins/stdtypes.html#list)[[Violation](rules-base.md#hermeneia.rules.base.Violation)]

<a id="hermeneia.rules.syntax.object_relative.register"></a>

### hermeneia.rules.syntax.object_relative.register(registry)

Register.

* **Parameters:**
  **registry** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Rule registry used to resolve implementations.

<a id="module-hermeneia.rules.syntax.relative_tail_claim"></a>

<a id="relative-tail-claim"></a>

## Relative tail claim

Rule reporting a claim parked in a trailing “, which” clause.

<a id="hermeneia.rules.syntax.relative_tail_claim.TAIL_WHICH_RE"></a>

### hermeneia.rules.syntax.relative_tail_claim.TAIL_WHICH_RE *= re.compile(',\\\\s+which\\\\b', re.IGNORECASE)*

A non-restrictive relative clause, opened by a comma and “which”.

<a id="hermeneia.rules.syntax.relative_tail_claim.RelativeTailClaimRule"></a>

### *class* hermeneia.rules.syntax.relative_tail_claim.RelativeTailClaimRule(settings)

Bases: [`AnnotatedRule`](rules-base.md#hermeneia.rules.base.AnnotatedRule)

Report a non-restrictive “, which” clause.

A claim placed in such a clause arrives after the reader has settled the meaning of the main
clause, in the position reserved for incidental detail. A reader decides by deleting the clause:
when the sentence loses its point, the clause carried the claim.

<a id="hermeneia.rules.syntax.relative_tail_claim.RelativeTailClaimRule.metadata"></a>

#### metadata *: ClassVar[[RuleMetadata](rules-base.md#hermeneia.rules.base.RuleMetadata)]* *= RuleMetadata(rule_id='syntax.relative_tail_claim', label='Claim parked in a trailing relative clause', layer=<Layer.SURFACE_STYLE: 'surface_style'>, tractability=<Tractability.CLASS_B: 'class_b'>, kind=<RuleKind.SOFT_HEURISTIC: 'soft_heuristic'>, default_severity=<Severity.WARNING: 'warning'>, supported_languages=frozenset({'en'}), default_weight=1.0, default_options={}, profiles_active=frozenset(), abstain_when_flags=frozenset(), evidence_fields=('check',), suggestion_mode=<SuggestionMode.TACTIC_ONLY: 'tactic_only'>, experimental=False)*

Configured value for `metadata`.

<a id="hermeneia.rules.syntax.relative_tail_claim.RelativeTailClaimRule.check"></a>

#### check(doc, ctx)

Report each “, which” clause of a prose sentence.

* **Parameters:**
  * **doc** ([*Document*](document.md#hermeneia.document.model.Document)) – Document instance to inspect.
  * **ctx** ([*RuleContext*](rules-base.md#hermeneia.rules.base.RuleContext)) – Rule evaluation context.
* **Returns:**
  One violation per non-restrictive “which” clause.
* **Return type:**
  [list](https://docs.python.org/3/builtins/stdtypes.html#list)[[Violation](rules-base.md#hermeneia.rules.base.Violation)]

<a id="hermeneia.rules.syntax.relative_tail_claim.register"></a>

### hermeneia.rules.syntax.relative_tail_claim.register(registry)

Register.

* **Parameters:**
  **registry** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Rule registry used to resolve implementations.

<a id="module-hermeneia.rules.syntax.condition_in_subject"></a>

<a id="condition-in-subject"></a>

## Condition in subject

Rule reporting a condition packed into a restrictive relative clause inside the subject.

<a id="hermeneia.rules.syntax.condition_in_subject.INDEFINITE_DETERMINERS"></a>

### hermeneia.rules.syntax.condition_in_subject.INDEFINITE_DETERMINERS *= frozenset({'a', 'an', 'any', 'each', 'every', 'no'})*

Determiners presenting the head noun as a case that may or may not occur.

<a id="hermeneia.rules.syntax.condition_in_subject.ConditionInSubjectRule"></a>

### *class* hermeneia.rules.syntax.condition_in_subject.ConditionInSubjectRule(settings)

Bases: [`AnnotatedRule`](rules-base.md#hermeneia.rules.base.AnnotatedRule)

Report an indefinite subject restricted by a relative clause, before the main verb.

“A key that no file can hold is listed” describes a case rather than a referent, yet no word
of the sentence marks the subject as a case: the reader searches for an antecedent, finds none,
and rereads. The rewrite states the condition as a clause, “When no file can hold a key, …”.

<a id="hermeneia.rules.syntax.condition_in_subject.ConditionInSubjectRule.metadata"></a>

#### metadata *: ClassVar[[RuleMetadata](rules-base.md#hermeneia.rules.base.RuleMetadata)]* *= RuleMetadata(rule_id='syntax.condition_in_subject', label='Condition packed into a relative clause of the subject', layer=<Layer.SURFACE_STYLE: 'surface_style'>, tractability=<Tractability.CLASS_B: 'class_b'>, kind=<RuleKind.SOFT_HEURISTIC: 'soft_heuristic'>, default_severity=<Severity.WARNING: 'warning'>, supported_languages=frozenset({'en'}), default_weight=1.0, default_options={}, profiles_active=frozenset(), abstain_when_flags=frozenset(), evidence_fields=('check',), suggestion_mode=<SuggestionMode.TACTIC_ONLY: 'tactic_only'>, experimental=False)*

Configured value for `metadata`.

<a id="hermeneia.rules.syntax.condition_in_subject.ConditionInSubjectRule.check"></a>

#### check(doc, ctx)

Report each indefinite subject of a main verb when the subject carries a relative clause.

* **Parameters:**
  * **doc** ([*Document*](document.md#hermeneia.document.model.Document)) – Document instance to inspect.
  * **ctx** ([*RuleContext*](rules-base.md#hermeneia.rules.base.RuleContext)) – Rule evaluation context.
* **Returns:**
  One violation per conditional subject.
* **Return type:**
  [list](https://docs.python.org/3/builtins/stdtypes.html#list)[[Violation](rules-base.md#hermeneia.rules.base.Violation)]

<a id="hermeneia.rules.syntax.condition_in_subject.register"></a>

### hermeneia.rules.syntax.condition_in_subject.register(registry)

Register.

* **Parameters:**
  **registry** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Rule registry used to resolve implementations.

<a id="module-hermeneia.rules.syntax.counterfactual_detour"></a>

<a id="counterfactual-detour"></a>

## Counterfactual detour

Rule reporting a fact established through the behavior of an unrealized alternative.

<a id="hermeneia.rules.syntax.counterfactual_detour.COUNTERFACTUAL_RE"></a>

### hermeneia.rules.syntax.counterfactual_detour.COUNTERFACTUAL_RE *= re.compile('\\\\bwould\\\\s+(?:have|require)\\\\b|\\\\bhad\\\\s+(?:\\\\w+\\\\s+){1,3}been\\\\b', re.IGNORECASE)*

Stacked modals and conditionals describing an alternative that did not happen.

<a id="hermeneia.rules.syntax.counterfactual_detour.CounterfactualDetourRule"></a>

### *class* hermeneia.rules.syntax.counterfactual_detour.CounterfactualDetourRule(settings)

Bases: [`AnnotatedRule`](rules-base.md#hermeneia.rules.base.AnnotatedRule)

Report a counterfactual construction outside a question.

“A second index would have had to store its own keys” describes the behavior of an
unrealized alternative, and leaves the reader to recover the actual fact. When the
counterfactual is itself the content, as in a what-if analysis or a proof by contradiction, the
reader of the finding admits it.

<a id="hermeneia.rules.syntax.counterfactual_detour.CounterfactualDetourRule.metadata"></a>

#### metadata *: ClassVar[[RuleMetadata](rules-base.md#hermeneia.rules.base.RuleMetadata)]* *= RuleMetadata(rule_id='syntax.counterfactual_detour', label='State the fact, not an unrealized alternative', layer=<Layer.SURFACE_STYLE: 'surface_style'>, tractability=<Tractability.CLASS_B: 'class_b'>, kind=<RuleKind.SOFT_HEURISTIC: 'soft_heuristic'>, default_severity=<Severity.WARNING: 'warning'>, supported_languages=frozenset({'en'}), default_weight=1.0, default_options={}, profiles_active=frozenset(), abstain_when_flags=frozenset(), evidence_fields=('check',), suggestion_mode=<SuggestionMode.TACTIC_ONLY: 'tactic_only'>, experimental=False)*

Configured value for `metadata`.

<a id="hermeneia.rules.syntax.counterfactual_detour.CounterfactualDetourRule.check"></a>

#### check(doc, ctx)

Report each counterfactual construction of a declarative sentence.

* **Parameters:**
  * **doc** ([*Document*](document.md#hermeneia.document.model.Document)) – Document instance to inspect.
  * **ctx** ([*RuleContext*](rules-base.md#hermeneia.rules.base.RuleContext)) – Rule evaluation context.
* **Returns:**
  One violation per counterfactual construction.
* **Return type:**
  [list](https://docs.python.org/3/builtins/stdtypes.html#list)[[Violation](rules-base.md#hermeneia.rules.base.Violation)]

<a id="hermeneia.rules.syntax.counterfactual_detour.register"></a>

### hermeneia.rules.syntax.counterfactual_detour.register(registry)

Register.

* **Parameters:**
  **registry** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Rule registry used to resolve implementations.
