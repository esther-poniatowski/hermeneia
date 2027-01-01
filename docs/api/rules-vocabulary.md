<a id="rules-vocabulary"></a>

# Rules — vocabulary

Vocabulary-layer rules covering nominalization, vague phrasing, framing, and lexical economy.

<a id="module-hermeneia.rules.vocabulary.abstract_compound_modifier"></a>

<a id="abstract-compound-modifier"></a>

## Abstract compound modifier

Detect abstract compound modifiers that hide explicit relations.

<a id="hermeneia.rules.vocabulary.abstract_compound_modifier.AbstractCompoundModifierRule"></a>

### *class* hermeneia.rules.vocabulary.abstract_compound_modifier.AbstractCompoundModifierRule(settings)

Bases: [`SourcePatternRule`](rules-base.md#hermeneia.rules.base.SourcePatternRule)

Abstractcompoundmodifierrule.

<a id="hermeneia.rules.vocabulary.abstract_compound_modifier.AbstractCompoundModifierRule.metadata"></a>

#### metadata *: ClassVar[[RuleMetadata](rules-base.md#hermeneia.rules.base.RuleMetadata)]* *= RuleMetadata(rule_id='vocabulary.abstract_compound_modifier', label='Replace abstract compound modifiers with explicit relations', layer=<Layer.SURFACE_STYLE: 'surface_style'>, tractability=<Tractability.CLASS_A: 'class_a'>, kind=<RuleKind.HARD_CONSTRAINT: 'hard_constraint'>, default_severity=<Severity.ERROR: 'error'>, supported_languages=frozenset({'en'}), default_weight=1.0, default_options={'allow_lexicalized_exception': True, 'extra_lexicalized_adjectives': ()}, profiles_active=frozenset(), abstain_when_flags=frozenset(), evidence_fields=('compound', 'signal'), suggestion_mode=<SuggestionMode.TACTIC_ONLY: 'tactic_only'>, experimental=False)*

Configured value for `metadata`.

<a id="hermeneia.rules.vocabulary.abstract_compound_modifier.AbstractCompoundModifierRule.check_source"></a>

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

<a id="hermeneia.rules.vocabulary.abstract_compound_modifier.register"></a>

### hermeneia.rules.vocabulary.abstract_compound_modifier.register(registry)

Register.

* **Parameters:**
  **registry** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Rule registry used to resolve implementations.

<a id="module-hermeneia.rules.vocabulary.abstract_framing"></a>

<a id="abstract-framing"></a>

## Abstract framing

Abstract-framing checks for direct technical phrasing.

<a id="hermeneia.rules.vocabulary.abstract_framing.AbstractFramingRule"></a>

### *class* hermeneia.rules.vocabulary.abstract_framing.AbstractFramingRule(settings)

Bases: [`SourcePatternRule`](rules-base.md#hermeneia.rules.base.SourcePatternRule)

Abstractframingrule.

<a id="hermeneia.rules.vocabulary.abstract_framing.AbstractFramingRule.metadata"></a>

#### metadata *: ClassVar[[RuleMetadata](rules-base.md#hermeneia.rules.base.RuleMetadata)]* *= RuleMetadata(rule_id='vocabulary.abstract_framing', label='Avoid abstract framing before the operative statement', layer=<Layer.SURFACE_STYLE: 'surface_style'>, tractability=<Tractability.CLASS_A: 'class_a'>, kind=<RuleKind.HARD_CONSTRAINT: 'hard_constraint'>, default_severity=<Severity.ERROR: 'error'>, supported_languages=frozenset({'en'}), default_weight=1.0, default_options={}, profiles_active=frozenset(), abstain_when_flags=frozenset(), evidence_fields=('phrase',), suggestion_mode=<SuggestionMode.TACTIC_ONLY: 'tactic_only'>, experimental=False)*

Configured value for `metadata`.

<a id="hermeneia.rules.vocabulary.abstract_framing.AbstractFramingRule.check_source"></a>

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

<a id="hermeneia.rules.vocabulary.abstract_framing.register"></a>

### hermeneia.rules.vocabulary.abstract_framing.register(registry)

Register.

* **Parameters:**
  **registry** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Rule registry used to resolve implementations.

<a id="module-hermeneia.rules.vocabulary.assumption_hypothesis_framing"></a>

<a id="assumption-hypothesis-framing"></a>

## Assumption-hypothesis framing

Detect noun-before-assumption/hypothesis framing that obscures core claims.

<a id="hermeneia.rules.vocabulary.assumption_hypothesis_framing.AssumptionHypothesisFramingRule"></a>

### *class* hermeneia.rules.vocabulary.assumption_hypothesis_framing.AssumptionHypothesisFramingRule(settings)

Bases: [`SourcePatternRule`](rules-base.md#hermeneia.rules.base.SourcePatternRule)

Assumptionhypothesisframingrule.

<a id="hermeneia.rules.vocabulary.assumption_hypothesis_framing.AssumptionHypothesisFramingRule.metadata"></a>

#### metadata *: ClassVar[[RuleMetadata](rules-base.md#hermeneia.rules.base.RuleMetadata)]* *= RuleMetadata(rule_id='vocabulary.assumption_hypothesis_framing', label="Prefer 'assumption/hypothesis of ...' framing", layer=<Layer.SURFACE_STYLE: 'surface_style'>, tractability=<Tractability.CLASS_A: 'class_a'>, kind=<RuleKind.SOFT_HEURISTIC: 'soft_heuristic'>, default_severity=<Severity.INFO: 'info'>, supported_languages=frozenset({'en'}), default_weight=1.0, default_options={}, profiles_active=frozenset(), abstain_when_flags=frozenset(), evidence_fields=('modifier', 'target'), suggestion_mode=<SuggestionMode.TACTIC_ONLY: 'tactic_only'>, experimental=False)*

Configured value for `metadata`.

<a id="hermeneia.rules.vocabulary.assumption_hypothesis_framing.AssumptionHypothesisFramingRule.check_source"></a>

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

<a id="hermeneia.rules.vocabulary.assumption_hypothesis_framing.register"></a>

### hermeneia.rules.vocabulary.assumption_hypothesis_framing.register(registry)

Register.

* **Parameters:**
  **registry** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Rule registry used to resolve implementations.

<a id="module-hermeneia.rules.vocabulary.boilerplate_opener"></a>

<a id="boilerplate-opener"></a>

## Boilerplate opener

Detect boilerplate sentence openers that delay the key claim.

<a id="hermeneia.rules.vocabulary.boilerplate_opener.BoilerplateOpenerRule"></a>

### *class* hermeneia.rules.vocabulary.boilerplate_opener.BoilerplateOpenerRule(settings)

Bases: [`AnnotatedRule`](rules-base.md#hermeneia.rules.base.AnnotatedRule)

Boilerplateopenerrule.

<a id="hermeneia.rules.vocabulary.boilerplate_opener.BoilerplateOpenerRule.metadata"></a>

#### metadata *: ClassVar[[RuleMetadata](rules-base.md#hermeneia.rules.base.RuleMetadata)]* *= RuleMetadata(rule_id='vocabulary.boilerplate_opener', label='Avoid boilerplate openers in declarative prose', layer=<Layer.SURFACE_STYLE: 'surface_style'>, tractability=<Tractability.CLASS_A: 'class_a'>, kind=<RuleKind.SOFT_HEURISTIC: 'soft_heuristic'>, default_severity=<Severity.WARNING: 'warning'>, supported_languages=frozenset({'en'}), default_weight=1.0, default_options={}, profiles_active=frozenset(), abstain_when_flags=frozenset(), evidence_fields=('opener',), suggestion_mode=<SuggestionMode.TACTIC_ONLY: 'tactic_only'>, experimental=False)*

Configured value for `metadata`.

<a id="hermeneia.rules.vocabulary.boilerplate_opener.BoilerplateOpenerRule.check"></a>

#### check(doc, ctx)

Check.

* **Parameters:**
  * **doc** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Document instance to inspect.
  * **ctx** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Rule evaluation context.
* **Returns:**
  Resulting value produced by this call.
* **Return type:**
  [object](https://docs.python.org/3/builtins/functions.html#object)

<a id="hermeneia.rules.vocabulary.boilerplate_opener.register"></a>

### hermeneia.rules.vocabulary.boilerplate_opener.register(registry)

Register.

* **Parameters:**
  **registry** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Rule registry used to resolve implementations.

<a id="module-hermeneia.rules.vocabulary.cardinality_framing"></a>

<a id="cardinality-framing"></a>

## Cardinality framing

Detect taxonomy-style explicit cardinality framing.

<a id="hermeneia.rules.vocabulary.cardinality_framing.CardinalityFramingRule"></a>

### *class* hermeneia.rules.vocabulary.cardinality_framing.CardinalityFramingRule(settings)

Bases: [`SourcePatternRule`](rules-base.md#hermeneia.rules.base.SourcePatternRule)

Cardinalityframingrule.

<a id="hermeneia.rules.vocabulary.cardinality_framing.CardinalityFramingRule.options_model"></a>

#### options_model

alias of `_CardinalityFramingOptions`

<a id="hermeneia.rules.vocabulary.cardinality_framing.CardinalityFramingRule.metadata"></a>

#### metadata *: ClassVar[[RuleMetadata](rules-base.md#hermeneia.rules.base.RuleMetadata)]* *= RuleMetadata(rule_id='vocabulary.cardinality_framing', label='Avoid explicit cardinality labels in taxonomy framing', layer=<Layer.SURFACE_STYLE: 'surface_style'>, tractability=<Tractability.CLASS_A: 'class_a'>, kind=<RuleKind.SOFT_HEURISTIC: 'soft_heuristic'>, default_severity=<Severity.WARNING: 'warning'>, supported_languages=frozenset({'en'}), default_weight=1.0, default_options={}, profiles_active=frozenset(), abstain_when_flags=frozenset(), evidence_fields=('number', 'target'), suggestion_mode=<SuggestionMode.TACTIC_ONLY: 'tactic_only'>, experimental=False)*

Configured value for `metadata`.

<a id="hermeneia.rules.vocabulary.cardinality_framing.CardinalityFramingRule.check_source"></a>

#### check_source(lines, doc, ctx)

Check source.

<a id="hermeneia.rules.vocabulary.cardinality_framing.register"></a>

### hermeneia.rules.vocabulary.cardinality_framing.register(registry)

Register.

<a id="module-hermeneia.rules.vocabulary.concrete_subject"></a>

<a id="concrete-subject"></a>

## Concrete subject

Detect document/tool subjects used as the main actor.

<a id="hermeneia.rules.vocabulary.concrete_subject.ConcreteSubjectRule"></a>

### *class* hermeneia.rules.vocabulary.concrete_subject.ConcreteSubjectRule(settings)

Bases: [`SourcePatternRule`](rules-base.md#hermeneia.rules.base.SourcePatternRule)

Concretesubjectrule.

<a id="hermeneia.rules.vocabulary.concrete_subject.ConcreteSubjectRule.metadata"></a>

#### metadata *: ClassVar[[RuleMetadata](rules-base.md#hermeneia.rules.base.RuleMetadata)]* *= RuleMetadata(rule_id='vocabulary.concrete_subject', label='Use concrete technical subjects instead of document/tool subjects', layer=<Layer.SURFACE_STYLE: 'surface_style'>, tractability=<Tractability.CLASS_A: 'class_a'>, kind=<RuleKind.HARD_CONSTRAINT: 'hard_constraint'>, default_severity=<Severity.ERROR: 'error'>, supported_languages=frozenset({'en'}), default_weight=1.0, default_options={}, profiles_active=frozenset(), abstain_when_flags=frozenset(), evidence_fields=('subject', 'verb'), suggestion_mode=<SuggestionMode.TACTIC_ONLY: 'tactic_only'>, experimental=False)*

Configured value for `metadata`.

<a id="hermeneia.rules.vocabulary.concrete_subject.ConcreteSubjectRule.check_source"></a>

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

<a id="hermeneia.rules.vocabulary.concrete_subject.register"></a>

### hermeneia.rules.vocabulary.concrete_subject.register(registry)

Register.

* **Parameters:**
  **registry** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Rule registry used to resolve implementations.

<a id="module-hermeneia.rules.vocabulary.contraction"></a>

<a id="contraction"></a>

## Contraction

Contraction bans for formal technical prose.

<a id="hermeneia.rules.vocabulary.contraction.ContractionRule"></a>

### *class* hermeneia.rules.vocabulary.contraction.ContractionRule(settings)

Bases: [`SourcePatternRule`](rules-base.md#hermeneia.rules.base.SourcePatternRule)

Contractionrule.

<a id="hermeneia.rules.vocabulary.contraction.ContractionRule.metadata"></a>

#### metadata *: ClassVar[[RuleMetadata](rules-base.md#hermeneia.rules.base.RuleMetadata)]* *= RuleMetadata(rule_id='vocabulary.contraction', label='Avoid contractions in formal technical prose', layer=<Layer.SURFACE_STYLE: 'surface_style'>, tractability=<Tractability.CLASS_A: 'class_a'>, kind=<RuleKind.HARD_CONSTRAINT: 'hard_constraint'>, default_severity=<Severity.WARNING: 'warning'>, supported_languages=frozenset({'en'}), default_weight=1.0, default_options={}, profiles_active=frozenset(), abstain_when_flags=frozenset(), evidence_fields=('contraction',), suggestion_mode=<SuggestionMode.TACTIC_ONLY: 'tactic_only'>, experimental=False)*

Configured value for `metadata`.

<a id="hermeneia.rules.vocabulary.contraction.ContractionRule.check_source"></a>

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

<a id="hermeneia.rules.vocabulary.contraction.register"></a>

### hermeneia.rules.vocabulary.contraction.register(registry)

Register.

* **Parameters:**
  **registry** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Rule registry used to resolve implementations.

<a id="module-hermeneia.rules.vocabulary.double_negative"></a>

<a id="double-negative"></a>

## Double negative

Detect double-negative constructions in prose sentences.

<a id="hermeneia.rules.vocabulary.double_negative.DoubleNegativeRule"></a>

### *class* hermeneia.rules.vocabulary.double_negative.DoubleNegativeRule(settings)

Bases: [`SourcePatternRule`](rules-base.md#hermeneia.rules.base.SourcePatternRule)

Doublenegativerule.

<a id="hermeneia.rules.vocabulary.double_negative.DoubleNegativeRule.metadata"></a>

#### metadata *: ClassVar[[RuleMetadata](rules-base.md#hermeneia.rules.base.RuleMetadata)]* *= RuleMetadata(rule_id='vocabulary.double_negative', label='Avoid double-negative scaffolding', layer=<Layer.SURFACE_STYLE: 'surface_style'>, tractability=<Tractability.CLASS_A: 'class_a'>, kind=<RuleKind.SOFT_HEURISTIC: 'soft_heuristic'>, default_severity=<Severity.WARNING: 'warning'>, supported_languages=frozenset({'en'}), default_weight=1.0, default_options={'max_gap_tokens': 5}, profiles_active=frozenset(), abstain_when_flags=frozenset(), evidence_fields=('matched_text',), suggestion_mode=<SuggestionMode.TACTIC_ONLY: 'tactic_only'>, experimental=False)*

Configured value for `metadata`.

<a id="hermeneia.rules.vocabulary.double_negative.DoubleNegativeRule.check_source"></a>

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

<a id="hermeneia.rules.vocabulary.double_negative.register"></a>

### hermeneia.rules.vocabulary.double_negative.register(registry)

Register.

* **Parameters:**
  **registry** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Rule registry used to resolve implementations.

<a id="module-hermeneia.rules.vocabulary.filler_noun_scaffolding"></a>

<a id="filler-noun-scaffolding"></a>

## Filler-noun scaffolding

Detect filler nouns that weaken technical precision.

<a id="hermeneia.rules.vocabulary.filler_noun_scaffolding.FillerNounScaffoldingRule"></a>

### *class* hermeneia.rules.vocabulary.filler_noun_scaffolding.FillerNounScaffoldingRule(settings)

Bases: [`SourcePatternRule`](rules-base.md#hermeneia.rules.base.SourcePatternRule)

Fillernounscaffoldingrule.

<a id="hermeneia.rules.vocabulary.filler_noun_scaffolding.FillerNounScaffoldingRule.options_model"></a>

#### options_model

alias of `_FillerNounScaffoldingOptions`

<a id="hermeneia.rules.vocabulary.filler_noun_scaffolding.FillerNounScaffoldingRule.metadata"></a>

#### metadata *: ClassVar[[RuleMetadata](rules-base.md#hermeneia.rules.base.RuleMetadata)]* *= RuleMetadata(rule_id='vocabulary.filler_noun_scaffolding', label='Avoid filler nouns in technical claims', layer=<Layer.SURFACE_STYLE: 'surface_style'>, tractability=<Tractability.CLASS_A: 'class_a'>, kind=<RuleKind.HARD_CONSTRAINT: 'hard_constraint'>, default_severity=<Severity.ERROR: 'error'>, supported_languages=frozenset({'en'}), default_weight=1.0, default_options={}, profiles_active=frozenset(), abstain_when_flags=frozenset(), evidence_fields=('term',), suggestion_mode=<SuggestionMode.TACTIC_ONLY: 'tactic_only'>, experimental=False)*

Configured value for `metadata`.

<a id="hermeneia.rules.vocabulary.filler_noun_scaffolding.FillerNounScaffoldingRule.check_source"></a>

#### check_source(lines, doc, ctx)

Check source.

<a id="hermeneia.rules.vocabulary.filler_noun_scaffolding.register"></a>

### hermeneia.rules.vocabulary.filler_noun_scaffolding.register(registry)

Register.

<a id="module-hermeneia.rules.vocabulary.indefinite_reference"></a>

<a id="indefinite-reference"></a>

## Indefinite reference

Indefinite-pronoun/adverb checks.

<a id="hermeneia.rules.vocabulary.indefinite_reference.IndefiniteReferenceRule"></a>

### *class* hermeneia.rules.vocabulary.indefinite_reference.IndefiniteReferenceRule(settings)

Bases: [`SourcePatternRule`](rules-base.md#hermeneia.rules.base.SourcePatternRule)

Indefinitereferencerule.

<a id="hermeneia.rules.vocabulary.indefinite_reference.IndefiniteReferenceRule.metadata"></a>

#### metadata *: ClassVar[[RuleMetadata](rules-base.md#hermeneia.rules.base.RuleMetadata)]* *= RuleMetadata(rule_id='vocabulary.indefinite_reference', label='Avoid broad indefinite references in technical claims', layer=<Layer.SURFACE_STYLE: 'surface_style'>, tractability=<Tractability.CLASS_A: 'class_a'>, kind=<RuleKind.SOFT_HEURISTIC: 'soft_heuristic'>, default_severity=<Severity.WARNING: 'warning'>, supported_languages=frozenset({'en'}), default_weight=1.0, default_options={}, profiles_active=frozenset(), abstain_when_flags=frozenset(), evidence_fields=('term',), suggestion_mode=<SuggestionMode.TACTIC_ONLY: 'tactic_only'>, experimental=False)*

Configured value for `metadata`.

<a id="hermeneia.rules.vocabulary.indefinite_reference.IndefiniteReferenceRule.check_source"></a>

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

<a id="hermeneia.rules.vocabulary.indefinite_reference.register"></a>

### hermeneia.rules.vocabulary.indefinite_reference.register(registry)

Register.

* **Parameters:**
  **registry** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Rule registry used to resolve implementations.

<a id="module-hermeneia.rules.vocabulary.nominalization"></a>

<a id="nominalization"></a>

## Nominalization

Nominalization diagnostics with hard-blocker process-noun signals.

<a id="hermeneia.rules.vocabulary.nominalization.PROCESS_NOUN_EXEMPTIONS"></a>

### hermeneia.rules.vocabulary.nominalization.PROCESS_NOUN_EXEMPTIONS *= ('property-nouns', 'baseless-nouns', 'software-artifacts', 'declared-terms')*

Both rules of process nouns exempt the nouns of these term lists by default. The chain rule
vocabulary.stacked_nominalization_chain reads this constant, so both rules count the same
process nouns.

<a id="hermeneia.rules.vocabulary.nominalization.NominalizationRule"></a>

### *class* hermeneia.rules.vocabulary.nominalization.NominalizationRule(settings)

Bases: [`AnnotatedRule`](rules-base.md#hermeneia.rules.base.AnnotatedRule)

Report a process noun whose verb can carry the claim.

A candidate noun ends in a suffix of `nominalization_suffixes`. The option `exempt` names
the term lists of skipped nouns. By default, the option joins four lists:

- `property-nouns`, the nouns of a mathematical property;
- `baseless-nouns`, the nouns without a verb of the same sense;
- `software-artifacts`, the products of software work;
- `declared-terms`, the terms of `terminology.terms`.

<a id="hermeneia.rules.vocabulary.nominalization.NominalizationRule.term_list_options"></a>

#### term_list_options *: ClassVar[[tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), ...]]* *= ('exempt',)*

Options whose value selects term lists, checked against the catalog when the profile
resolves.

<a id="hermeneia.rules.vocabulary.nominalization.NominalizationRule.metadata"></a>

#### metadata *: ClassVar[[RuleMetadata](rules-base.md#hermeneia.rules.base.RuleMetadata)]* *= RuleMetadata(rule_id='vocabulary.nominalization', label='Nominalization obscures direct action', layer=<Layer.SURFACE_STYLE: 'surface_style'>, tractability=<Tractability.CLASS_B: 'class_b'>, kind=<RuleKind.HARD_CONSTRAINT: 'hard_constraint'>, default_severity=<Severity.ERROR: 'error'>, supported_languages=frozenset({'en'}), default_weight=1.0, default_options={'allow_adjective_position_exception': True, 'exempt': {'lists': ('property-nouns', 'baseless-nouns', 'software-artifacts', 'declared-terms'), 'add': (), 'remove': ()}}, profiles_active=frozenset(), abstain_when_flags=frozenset({'symbol_dense_sentence', 'heavy_math_masking'}), evidence_fields=('nominalization', 'support_verb', 'signal_type'), suggestion_mode=<SuggestionMode.TACTIC_ONLY: 'tactic_only'>, experimental=False)*

Configured value for `metadata`.

<a id="hermeneia.rules.vocabulary.nominalization.NominalizationRule.check"></a>

#### check(doc, ctx)

Check.

* **Parameters:**
  * **doc** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Document instance to inspect.
  * **ctx** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Rule evaluation context.
* **Returns:**
  Resulting value produced by this call.
* **Return type:**
  [object](https://docs.python.org/3/builtins/functions.html#object)

<a id="hermeneia.rules.vocabulary.nominalization.register"></a>

### hermeneia.rules.vocabulary.nominalization.register(registry)

Register.

* **Parameters:**
  **registry** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Rule registry used to resolve implementations.

<a id="module-hermeneia.rules.vocabulary.noun_cluster"></a>

<a id="noun-cluster"></a>

## Noun cluster

Noun-cluster density checks.

<a id="hermeneia.rules.vocabulary.noun_cluster.NounClusterRule"></a>

### *class* hermeneia.rules.vocabulary.noun_cluster.NounClusterRule(settings)

Bases: [`AnnotatedRule`](rules-base.md#hermeneia.rules.base.AnnotatedRule)

Nounclusterrule.

<a id="hermeneia.rules.vocabulary.noun_cluster.NounClusterRule.metadata"></a>

#### metadata *: ClassVar[[RuleMetadata](rules-base.md#hermeneia.rules.base.RuleMetadata)]* *= RuleMetadata(rule_id='vocabulary.noun_cluster', label='Sentence contains an overloaded noun cluster', layer=<Layer.SURFACE_STYLE: 'surface_style'>, tractability=<Tractability.CLASS_B: 'class_b'>, kind=<RuleKind.SOFT_HEURISTIC: 'soft_heuristic'>, default_severity=<Severity.WARNING: 'warning'>, supported_languages=frozenset({'en'}), default_weight=1.0, default_options={'max_cluster_tokens': 4}, profiles_active=frozenset(), abstain_when_flags=frozenset({'symbol_dense_sentence', 'heavy_math_masking'}), evidence_fields=('cluster_length', 'cluster'), suggestion_mode=<SuggestionMode.TACTIC_ONLY: 'tactic_only'>, experimental=False)*

Configured value for `metadata`.

<a id="hermeneia.rules.vocabulary.noun_cluster.NounClusterRule.check"></a>

#### check(doc, ctx)

Check.

* **Parameters:**
  * **doc** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Document instance to inspect.
  * **ctx** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Rule evaluation context.
* **Returns:**
  Resulting value produced by this call.
* **Return type:**
  [object](https://docs.python.org/3/builtins/functions.html#object)

<a id="hermeneia.rules.vocabulary.noun_cluster.register"></a>

### hermeneia.rules.vocabulary.noun_cluster.register(registry)

Register.

* **Parameters:**
  **registry** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Rule registry used to resolve implementations.

<a id="module-hermeneia.rules.vocabulary.prep_chain"></a>

<a id="preposition-chain"></a>

## Preposition chain

Prepositional-chain density diagnostics.

<a id="hermeneia.rules.vocabulary.prep_chain.PrepChainRule"></a>

### *class* hermeneia.rules.vocabulary.prep_chain.PrepChainRule(settings)

Bases: [`AnnotatedRule`](rules-base.md#hermeneia.rules.base.AnnotatedRule)

Prepchainrule.

<a id="hermeneia.rules.vocabulary.prep_chain.PrepChainRule.metadata"></a>

#### metadata *: ClassVar[[RuleMetadata](rules-base.md#hermeneia.rules.base.RuleMetadata)]* *= RuleMetadata(rule_id='vocabulary.prep_chain', label='Sentence has dense prepositional chaining', layer=<Layer.SURFACE_STYLE: 'surface_style'>, tractability=<Tractability.CLASS_A: 'class_a'>, kind=<RuleKind.SOFT_HEURISTIC: 'soft_heuristic'>, default_severity=<Severity.WARNING: 'warning'>, supported_languages=frozenset({'en'}), default_weight=1.0, default_options={'max_prepositions': 4}, profiles_active=frozenset(), abstain_when_flags=frozenset(), evidence_fields=('preposition_count', 'prepositions'), suggestion_mode=<SuggestionMode.TACTIC_ONLY: 'tactic_only'>, experimental=False)*

Configured value for `metadata`.

<a id="hermeneia.rules.vocabulary.prep_chain.PrepChainRule.check"></a>

#### check(doc, ctx)

Check.

* **Parameters:**
  * **doc** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Document instance to inspect.
  * **ctx** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Rule evaluation context.
* **Returns:**
  Resulting value produced by this call.
* **Return type:**
  [object](https://docs.python.org/3/builtins/functions.html#object)

<a id="hermeneia.rules.vocabulary.prep_chain.register"></a>

### hermeneia.rules.vocabulary.prep_chain.register(registry)

Register.

* **Parameters:**
  **registry** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Rule registry used to resolve implementations.

<a id="module-hermeneia.rules.vocabulary.redundant_leadin"></a>

<a id="redundant-lead-in"></a>

## Redundant lead-in

Detect redundant lead-in phrases.

<a id="hermeneia.rules.vocabulary.redundant_leadin.RedundantLeadinRule"></a>

### *class* hermeneia.rules.vocabulary.redundant_leadin.RedundantLeadinRule(settings)

Bases: [`SourcePatternRule`](rules-base.md#hermeneia.rules.base.SourcePatternRule)

Redundantleadinrule.

<a id="hermeneia.rules.vocabulary.redundant_leadin.RedundantLeadinRule.metadata"></a>

#### metadata *: ClassVar[[RuleMetadata](rules-base.md#hermeneia.rules.base.RuleMetadata)]* *= RuleMetadata(rule_id='vocabulary.redundant_leadin', label='Avoid redundant lead-in scaffolding', layer=<Layer.SURFACE_STYLE: 'surface_style'>, tractability=<Tractability.CLASS_A: 'class_a'>, kind=<RuleKind.HARD_CONSTRAINT: 'hard_constraint'>, default_severity=<Severity.ERROR: 'error'>, supported_languages=frozenset({'en'}), default_weight=1.0, default_options={}, profiles_active=frozenset(), abstain_when_flags=frozenset(), evidence_fields=('phrase',), suggestion_mode=<SuggestionMode.TACTIC_ONLY: 'tactic_only'>, experimental=False)*

Configured value for `metadata`.

<a id="hermeneia.rules.vocabulary.redundant_leadin.RedundantLeadinRule.check_source"></a>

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

<a id="hermeneia.rules.vocabulary.redundant_leadin.register"></a>

### hermeneia.rules.vocabulary.redundant_leadin.register(registry)

Register.

* **Parameters:**
  **registry** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Rule registry used to resolve implementations.

<a id="module-hermeneia.rules.vocabulary.stacked_nominalization_chain"></a>

<a id="stacked-nominalization-chain"></a>

## Stacked nominalization chain

Detect stacked nominalization chains in a single phrase.

<a id="hermeneia.rules.vocabulary.stacked_nominalization_chain.StackedNominalizationChainRule"></a>

### *class* hermeneia.rules.vocabulary.stacked_nominalization_chain.StackedNominalizationChainRule(settings)

Bases: [`AnnotatedRule`](rules-base.md#hermeneia.rules.base.AnnotatedRule)

Stackednominalizationchainrule.

<a id="hermeneia.rules.vocabulary.stacked_nominalization_chain.StackedNominalizationChainRule.term_list_options"></a>

#### term_list_options *: ClassVar[[tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), ...]]* *= ('exempt',)*

Options whose value selects term lists, checked against the catalog when the profile
resolves.

<a id="hermeneia.rules.vocabulary.stacked_nominalization_chain.StackedNominalizationChainRule.metadata"></a>

#### metadata *: ClassVar[[RuleMetadata](rules-base.md#hermeneia.rules.base.RuleMetadata)]* *= RuleMetadata(rule_id='vocabulary.stacked_nominalization_chain', label='Avoid stacked nominalization chains', layer=<Layer.SURFACE_STYLE: 'surface_style'>, tractability=<Tractability.CLASS_B: 'class_b'>, kind=<RuleKind.HARD_CONSTRAINT: 'hard_constraint'>, default_severity=<Severity.ERROR: 'error'>, supported_languages=frozenset({'en'}), default_weight=1.0, default_options={'min_chain': 3, 'exempt': {'lists': ('property-nouns', 'baseless-nouns', 'software-artifacts', 'declared-terms'), 'add': (), 'remove': ()}}, profiles_active=frozenset(), abstain_when_flags=frozenset(), evidence_fields=('chain_length', 'nominalizations'), suggestion_mode=<SuggestionMode.TACTIC_ONLY: 'tactic_only'>, experimental=False)*

Configured value for `metadata`.

<a id="hermeneia.rules.vocabulary.stacked_nominalization_chain.StackedNominalizationChainRule.check"></a>

#### check(doc, ctx)

Check.

* **Parameters:**
  * **doc** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Document instance to inspect.
  * **ctx** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Rule evaluation context.
* **Returns:**
  Resulting value produced by this call.
* **Return type:**
  [object](https://docs.python.org/3/builtins/functions.html#object)

<a id="hermeneia.rules.vocabulary.stacked_nominalization_chain.register"></a>

### hermeneia.rules.vocabulary.stacked_nominalization_chain.register(registry)

Register.

* **Parameters:**
  **registry** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Rule registry used to resolve implementations.

<a id="module-hermeneia.rules.vocabulary.vague_phrasing"></a>

<a id="vague-phrasing"></a>

## Vague phrasing

Vague mechanism-phrasing checks.

<a id="hermeneia.rules.vocabulary.vague_phrasing.VaguePhrasingRule"></a>

### *class* hermeneia.rules.vocabulary.vague_phrasing.VaguePhrasingRule(settings)

Bases: [`SourcePatternRule`](rules-base.md#hermeneia.rules.base.SourcePatternRule)

Vaguephrasingrule.

<a id="hermeneia.rules.vocabulary.vague_phrasing.VaguePhrasingRule.metadata"></a>

#### metadata *: ClassVar[[RuleMetadata](rules-base.md#hermeneia.rules.base.RuleMetadata)]* *= RuleMetadata(rule_id='vocabulary.vague_phrasing', label='Avoid vague mechanism phrasing', layer=<Layer.SURFACE_STYLE: 'surface_style'>, tractability=<Tractability.CLASS_A: 'class_a'>, kind=<RuleKind.SOFT_HEURISTIC: 'soft_heuristic'>, default_severity=<Severity.WARNING: 'warning'>, supported_languages=frozenset({'en'}), default_weight=1.0, default_options={}, profiles_active=frozenset(), abstain_when_flags=frozenset(), evidence_fields=('phrase',), suggestion_mode=<SuggestionMode.TACTIC_ONLY: 'tactic_only'>, experimental=False)*

Configured value for `metadata`.

<a id="hermeneia.rules.vocabulary.vague_phrasing.VaguePhrasingRule.check_source"></a>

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

<a id="hermeneia.rules.vocabulary.vague_phrasing.register"></a>

### hermeneia.rules.vocabulary.vague_phrasing.register(registry)

Register.

* **Parameters:**
  **registry** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Rule registry used to resolve implementations.

<a id="module-hermeneia.rules.vocabulary.vague_procedural_nominalization"></a>

<a id="vague-procedural-nominalization"></a>

## Vague procedural nominalization

Detect vague procedural nominalizations with missing argument structure.

<a id="hermeneia.rules.vocabulary.vague_procedural_nominalization.VagueProceduralNominalizationRule"></a>

### *class* hermeneia.rules.vocabulary.vague_procedural_nominalization.VagueProceduralNominalizationRule(settings)

Bases: [`SourcePatternRule`](rules-base.md#hermeneia.rules.base.SourcePatternRule)

Vagueproceduralnominalizationrule.

<a id="hermeneia.rules.vocabulary.vague_procedural_nominalization.VagueProceduralNominalizationRule.metadata"></a>

#### metadata *: ClassVar[[RuleMetadata](rules-base.md#hermeneia.rules.base.RuleMetadata)]* *= RuleMetadata(rule_id='vocabulary.vague_procedural_nominalization', label='Procedural nominalization should name its arguments', layer=<Layer.SURFACE_STYLE: 'surface_style'>, tractability=<Tractability.CLASS_A: 'class_a'>, kind=<RuleKind.HARD_CONSTRAINT: 'hard_constraint'>, default_severity=<Severity.ERROR: 'error'>, supported_languages=frozenset({'en'}), default_weight=1.0, default_options={}, profiles_active=frozenset(), abstain_when_flags=frozenset(), evidence_fields=('term', 'signal'), suggestion_mode=<SuggestionMode.TACTIC_ONLY: 'tactic_only'>, experimental=False)*

Configured value for `metadata`.

<a id="hermeneia.rules.vocabulary.vague_procedural_nominalization.VagueProceduralNominalizationRule.check_source"></a>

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

<a id="hermeneia.rules.vocabulary.vague_procedural_nominalization.register"></a>

### hermeneia.rules.vocabulary.vague_procedural_nominalization.register(registry)

Register.

* **Parameters:**
  **registry** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Rule registry used to resolve implementations.

<a id="module-hermeneia.rules.vocabulary.verbose_preamble"></a>

<a id="verbose-preamble"></a>

## Verbose preamble

Detect verbose preambles that delay the operative statement.

<a id="hermeneia.rules.vocabulary.verbose_preamble.VerbosePreambleRule"></a>

### *class* hermeneia.rules.vocabulary.verbose_preamble.VerbosePreambleRule(settings)

Bases: [`SourcePatternRule`](rules-base.md#hermeneia.rules.base.SourcePatternRule)

Verbosepreamblerule.

<a id="hermeneia.rules.vocabulary.verbose_preamble.VerbosePreambleRule.metadata"></a>

#### metadata *: ClassVar[[RuleMetadata](rules-base.md#hermeneia.rules.base.RuleMetadata)]* *= RuleMetadata(rule_id='vocabulary.verbose_preamble', label='Avoid verbose preambles before the main claim', layer=<Layer.SURFACE_STYLE: 'surface_style'>, tractability=<Tractability.CLASS_A: 'class_a'>, kind=<RuleKind.SOFT_HEURISTIC: 'soft_heuristic'>, default_severity=<Severity.WARNING: 'warning'>, supported_languages=frozenset({'en'}), default_weight=1.0, default_options={}, profiles_active=frozenset(), abstain_when_flags=frozenset(), evidence_fields=('phrase',), suggestion_mode=<SuggestionMode.TACTIC_ONLY: 'tactic_only'>, experimental=False)*

Configured value for `metadata`.

<a id="hermeneia.rules.vocabulary.verbose_preamble.VerbosePreambleRule.check_source"></a>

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

<a id="hermeneia.rules.vocabulary.verbose_preamble.register"></a>

### hermeneia.rules.vocabulary.verbose_preamble.register(registry)

Register.

* **Parameters:**
  **registry** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Rule registry used to resolve implementations.

<a id="module-hermeneia.rules.vocabulary.aphorism"></a>

<a id="aphorism"></a>

## Aphorism

Rule reporting a claim compressed into a chain of copulas.

<a id="hermeneia.rules.vocabulary.aphorism.COPULA_CHAIN_RE"></a>

### hermeneia.rules.vocabulary.aphorism.COPULA_CHAIN_RE *= re.compile('\\\\bis\\\\s+(?:a|an|the)\\\\s+(?P<term>[a-z][\\\\w-]\*),?\\\\s+and\\\\s+(?:a|an|the|every)\\\\s+(?P=term)\\\\s+is\\\\b', re.IGNORECASE)*

the second copula restarts on the predicate of the first.

* **Type:**
  “X is a Y, and a Y is …”

<a id="hermeneia.rules.vocabulary.aphorism.AphorismRule"></a>

### *class* hermeneia.rules.vocabulary.aphorism.AphorismRule(settings)

Bases: [`AnnotatedRule`](rules-base.md#hermeneia.rules.base.AnnotatedRule)

Report a chain of copulas, the commonest construction of an aphorism.

“A parser is a function, and a function is a map” compresses an argument into a memorable
form, and leaves the reader to reconstruct the claim that it stands for.

<a id="hermeneia.rules.vocabulary.aphorism.AphorismRule.metadata"></a>

#### metadata *: ClassVar[[RuleMetadata](rules-base.md#hermeneia.rules.base.RuleMetadata)]* *= RuleMetadata(rule_id='vocabulary.aphorism', label='State the claim literally, not as an aphorism', layer=<Layer.SURFACE_STYLE: 'surface_style'>, tractability=<Tractability.CLASS_B: 'class_b'>, kind=<RuleKind.SOFT_HEURISTIC: 'soft_heuristic'>, default_severity=<Severity.WARNING: 'warning'>, supported_languages=frozenset({'en'}), default_weight=1.0, default_options={}, profiles_active=frozenset(), abstain_when_flags=frozenset(), evidence_fields=('check',), suggestion_mode=<SuggestionMode.TACTIC_ONLY: 'tactic_only'>, experimental=False)*

Configured value for `metadata`.

<a id="hermeneia.rules.vocabulary.aphorism.AphorismRule.check"></a>

#### check(doc, ctx)

Report each chain of copulas restarting on the predicate of the first one.

* **Parameters:**
  * **doc** ([*Document*](document.md#hermeneia.document.model.Document)) – Document instance to inspect.
  * **ctx** ([*RuleContext*](rules-base.md#hermeneia.rules.base.RuleContext)) – Rule evaluation context.
* **Returns:**
  One violation per chain.
* **Return type:**
  [list](https://docs.python.org/3/builtins/stdtypes.html#list)[[Violation](rules-base.md#hermeneia.rules.base.Violation)]

<a id="hermeneia.rules.vocabulary.aphorism.register"></a>

### hermeneia.rules.vocabulary.aphorism.register(registry)

Register.

* **Parameters:**
  **registry** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Rule registry used to resolve implementations.

<a id="module-hermeneia.rules.vocabulary.component_kind"></a>

<a id="component-kind"></a>

## Component kind

Rule asking whether the name of a component stands beside the noun of its kind.

<a id="hermeneia.rules.vocabulary.component_kind.NAMING_BLOCKS"></a>

### hermeneia.rules.vocabulary.component_kind.NAMING_BLOCKS *= frozenset({BlockKind.ADMONITION, BlockKind.BLOCK_QUOTE, BlockKind.FOOTNOTE, BlockKind.HEADING, BlockKind.LIST_ITEM, BlockKind.PARAGRAPH, BlockKind.TABLE_CELL})*

a component may also be named in a heading.

* **Type:**
  Blocks scanned

<a id="hermeneia.rules.vocabulary.component_kind.BARE_TAGS"></a>

### hermeneia.rules.vocabulary.component_kind.BARE_TAGS *= frozenset({'ADP', 'ADV', 'AUX', 'CCONJ', 'DET', 'PART', 'PRON', 'SCONJ', 'VERB'})*

articles, prepositions, verbs,
conjunctions, particles, pronouns and adverbs.

* **Type:**
  Parts of speech that leave the kind of the next name unstated

<a id="hermeneia.rules.vocabulary.component_kind.KIND_TAGS"></a>

### hermeneia.rules.vocabulary.component_kind.KIND_TAGS *= frozenset({'NOUN', 'PROPN'})*

Parts of speech of a noun naming a kind. Such a noun may be read as an adjective by the parser.

<a id="hermeneia.rules.vocabulary.component_kind.MODIFIERS"></a>

### hermeneia.rules.vocabulary.component_kind.MODIFIERS *= frozenset({'amod', 'compound', 'nmod', 'nummod', 'poss'})*

Dependency labels of a name placed before the noun of its kind, as in “the x command”.

<a id="hermeneia.rules.vocabulary.component_kind.JOINERS"></a>

### hermeneia.rules.vocabulary.component_kind.JOINERS *= frozenset({',', '/', 'and', 'nor', 'or'})*

Tokens joining coordinated names, which share the noun of their kind.

<a id="hermeneia.rules.vocabulary.component_kind.INTRODUCERS"></a>

### hermeneia.rules.vocabulary.component_kind.INTRODUCERS *= frozenset({':', '–', '—'})*

Marks after which a name is listed or defined, so that its kind is given by the text before them.

<a id="hermeneia.rules.vocabulary.component_kind.CLOSERS"></a>

### hermeneia.rules.vocabulary.component_kind.CLOSERS *= frozenset({')', ',', '.', ';'})*

Marks closing an apposition.

<a id="hermeneia.rules.vocabulary.component_kind.QUOTED"></a>

### hermeneia.rules.vocabulary.component_kind.QUOTED *= re.compile('.\*\\\\s.\*|[\\\\"\\'].\*[\\\\"\\']|[-+]?[\\\\d.]+|true|false|null|none', re.IGNORECASE)*

A code span quoting a command line, an expression, a string, a number or a closed value.

<a id="hermeneia.rules.vocabulary.component_kind.ComponentKindRule"></a>

### *class* hermeneia.rules.vocabulary.component_kind.ComponentKindRule(settings)

Bases: [`AnnotatedRule`](rules-base.md#hermeneia.rules.base.AnnotatedRule)

Report each name of a component that stands without a noun of its kind.

In “The environment `rubric` replaces `graderubric`”, the kind of the second name remains
unknown to the reader. The noun should stand beside it: “the environment `graderubric`”. A
name is a code span, or a proper name listed in the option `names`, such as the name of a
tool.

The name is admitted alone in three constructions: a container giving the kind, such as a list,
a table cell holding the name only, or a plural noun; a name repeated in a paragraph where its
kind has already been given; and a code span quoting a command line, an expression or a value. A
finding is a question, since only the words around the name are scanned, not the object denoted
by the name.

<a id="hermeneia.rules.vocabulary.component_kind.ComponentKindRule.metadata"></a>

#### metadata *: ClassVar[[RuleMetadata](rules-base.md#hermeneia.rules.base.RuleMetadata)]* *= RuleMetadata(rule_id='vocabulary.component_kind', label='Check that the name of a component stands beside the noun of its kind', layer=<Layer.SURFACE_STYLE: 'surface_style'>, tractability=<Tractability.CLASS_B: 'class_b'>, kind=<RuleKind.SOFT_HEURISTIC: 'soft_heuristic'>, default_severity=<Severity.INFO: 'info'>, supported_languages=frozenset({'en'}), default_weight=1.0, default_options={'names': ()}, profiles_active=frozenset(), abstain_when_flags=frozenset(), evidence_fields=('check',), suggestion_mode=<SuggestionMode.TACTIC_ONLY: 'tactic_only'>, experimental=False)*

Configured value for `metadata`.

<a id="hermeneia.rules.vocabulary.component_kind.ComponentKindRule.check"></a>

#### check(doc, ctx)

Report each name of a component without its kind.

* **Parameters:**
  * **doc** ([*Document*](document.md#hermeneia.document.model.Document)) – Document instance to inspect.
  * **ctx** ([*RuleContext*](rules-base.md#hermeneia.rules.base.RuleContext)) – Rule evaluation context.
* **Returns:**
  One finding per name.
* **Return type:**
  [list](https://docs.python.org/3/builtins/stdtypes.html#list)[[Violation](rules-base.md#hermeneia.rules.base.Violation)]

<a id="hermeneia.rules.vocabulary.component_kind.register"></a>

### hermeneia.rules.vocabulary.component_kind.register(registry)

Register.

* **Parameters:**
  **registry** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Rule registry used to resolve implementations.

<a id="module-hermeneia.rules.vocabulary.anthropomorphic_verb"></a>

<a id="anthropomorphic-verb"></a>

## Anthropomorphic verb

Rule reporting a personified subject of a verb of thought or speech.

<a id="hermeneia.rules.vocabulary.anthropomorphic_verb.ACTIVE_SUBJECT"></a>

### hermeneia.rules.vocabulary.anthropomorphic_verb.ACTIVE_SUBJECT *= 'nsubj'*

Dependency of an active nominal subject. A passive, such as “is known”, names no agent.

<a id="hermeneia.rules.vocabulary.anthropomorphic_verb.AnthropomorphicVerbRule"></a>

### *class* hermeneia.rules.vocabulary.anthropomorphic_verb.AnthropomorphicVerbRule(settings)

Bases: [`AnnotatedRule`](rules-base.md#hermeneia.rules.base.AnnotatedRule)

Report verbs that attribute thought or speech to an object.

The subject of “the parser wants a string” denotes a tool.
The option `human_subjects` selects persons from the lists `person-nouns`,
`animal-nouns` and `personal-pronouns`. Proper names can denote tools.
To identify a person by name, use the key `add` of this option.

The option `exempt_pairs` takes a subject lemma followed by a verb lemma.
A space separates the two lemmas. The default set is empty.

The option `terms` selects verbs from four lists:

- `cognition-verbs`;
- `speech-verbs`;
- `volition-verbs`;
- `emotion-verbs`.

Imperatives lack an explicit subject. Quoted text, marked questionnaire responses
and inline code are exempt.

<a id="hermeneia.rules.vocabulary.anthropomorphic_verb.AnthropomorphicVerbRule.term_list_options"></a>

#### term_list_options *: ClassVar[[tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), ...]]* *= ('terms', 'human_subjects', 'exempt_pairs')*

Options whose value selects term lists, checked against the catalog when the profile
resolves.

<a id="hermeneia.rules.vocabulary.anthropomorphic_verb.AnthropomorphicVerbRule.metadata"></a>

#### metadata *: ClassVar[[RuleMetadata](rules-base.md#hermeneia.rules.base.RuleMetadata)]* *= RuleMetadata(rule_id='vocabulary.anthropomorphic_verb', label='Replace a personified verb with the relation that the object bears', layer=<Layer.SURFACE_STYLE: 'surface_style'>, tractability=<Tractability.CLASS_B: 'class_b'>, kind=<RuleKind.SOFT_HEURISTIC: 'soft_heuristic'>, default_severity=<Severity.WARNING: 'warning'>, supported_languages=frozenset({'en'}), default_weight=1.0, default_options={'terms': {'lists': ('cognition-verbs', 'speech-verbs', 'volition-verbs', 'emotion-verbs'), 'add': (), 'remove': ()}, 'exempt_pairs': {'lists': (), 'add': (), 'remove': ()}, 'human_subjects': {'lists': ('person-nouns', 'animal-nouns', 'personal-pronouns'), 'add': (), 'remove': ()}}, profiles_active=frozenset(), abstain_when_flags=frozenset(), evidence_fields=('check', 'term', 'subject'), suggestion_mode=<SuggestionMode.TACTIC_ONLY: 'tactic_only'>, experimental=False)*

Configured value for `metadata`.

<a id="hermeneia.rules.vocabulary.anthropomorphic_verb.AnthropomorphicVerbRule.check"></a>

#### check(doc, ctx)

Report each verb of mental state or speech borne by a subject other than a person.

* **Parameters:**
  * **doc** ([*Document*](document.md#hermeneia.document.model.Document)) – Document to inspect.
  * **ctx** ([*RuleContext*](rules-base.md#hermeneia.rules.base.RuleContext)) – Rule evaluation context.
* **Returns:**
  One finding per personified verb.
* **Return type:**
  [list](https://docs.python.org/3/builtins/stdtypes.html#list)[[Violation](rules-base.md#hermeneia.rules.base.Violation)]

<a id="hermeneia.rules.vocabulary.anthropomorphic_verb.register"></a>

### hermeneia.rules.vocabulary.anthropomorphic_verb.register(registry)

Register the rule.

* **Parameters:**
  **registry** ([*RuleRegistry*](engine.md#hermeneia.engine.registry.RuleRegistry)) – Rule registry used to resolve implementations.

<a id="module-hermeneia.rules.vocabulary.evaluative_adjective"></a>

<a id="evaluative-adjective"></a>

## Evaluative adjective

Rule reporting an adjective or adverb that grades an object against no stated criterion.

<a id="hermeneia.rules.vocabulary.evaluative_adjective.GRADING_TAGS"></a>

### hermeneia.rules.vocabulary.evaluative_adjective.GRADING_TAGS *= frozenset({'ADJ', 'ADV'})*

Tags for adjectives and adverbs.

<a id="hermeneia.rules.vocabulary.evaluative_adjective.EvaluativeAdjectiveRule"></a>

### *class* hermeneia.rules.vocabulary.evaluative_adjective.EvaluativeAdjectiveRule(settings)

Bases: [`AnnotatedRule`](rules-base.md#hermeneia.rules.base.AnnotatedRule)

Report adjectives and adverbs that grade an object without a criterion.

A comparative can identify its standard with “than”. A verb in the list
`comparison-verbs` can also give the standard as its direct object.
For example, “matches the data better” specifies the target.

The rule exempts spatial modifiers such as “upper-right” and “right beside the title”.
The rule also exempts “right” before a time marker, as in “right after the test”.

The option `exempt_phrases` selects technical pairs such as “simple eigenvalue”.
Quoted text, marked questionnaire responses and inline code are exempt.

The option `terms` selects words from three lists:

- `quality-judgments`;
- `ease-judgments`;
- `appeal-judgments`.

<a id="hermeneia.rules.vocabulary.evaluative_adjective.EvaluativeAdjectiveRule.term_list_options"></a>

#### term_list_options *: ClassVar[[tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), ...]]* *= ('terms', 'exempt_phrases')*

Options whose value selects term lists, checked against the catalog when the profile
resolves.

<a id="hermeneia.rules.vocabulary.evaluative_adjective.EvaluativeAdjectiveRule.metadata"></a>

#### metadata *: ClassVar[[RuleMetadata](rules-base.md#hermeneia.rules.base.RuleMetadata)]* *= RuleMetadata(rule_id='vocabulary.evaluative_adjective', label='Replace an evaluative adjective with the criterion or the measured property', layer=<Layer.SURFACE_STYLE: 'surface_style'>, tractability=<Tractability.CLASS_B: 'class_b'>, kind=<RuleKind.SOFT_HEURISTIC: 'soft_heuristic'>, default_severity=<Severity.WARNING: 'warning'>, supported_languages=frozenset({'en'}), default_weight=1.0, default_options={'terms': {'lists': ('quality-judgments', 'ease-judgments', 'appeal-judgments'), 'add': (), 'remove': ()}, 'exempt_phrases': {'lists': ('math-phrases', 'software-phrases', 'position-phrases'), 'add': (), 'remove': ()}}, profiles_active=frozenset(), abstain_when_flags=frozenset(), evidence_fields=('check', 'term'), suggestion_mode=<SuggestionMode.TACTIC_ONLY: 'tactic_only'>, experimental=False)*

Configured value for `metadata`.

<a id="hermeneia.rules.vocabulary.evaluative_adjective.EvaluativeAdjectiveRule.check"></a>

#### check(doc, ctx)

Report each evaluative word of the prose sentences.

* **Parameters:**
  * **doc** ([*Document*](document.md#hermeneia.document.model.Document)) – Document to inspect.
  * **ctx** ([*RuleContext*](rules-base.md#hermeneia.rules.base.RuleContext)) – Rule evaluation context.
* **Returns:**
  One finding per evaluative word.
* **Return type:**
  [list](https://docs.python.org/3/builtins/stdtypes.html#list)[[Violation](rules-base.md#hermeneia.rules.base.Violation)]

<a id="hermeneia.rules.vocabulary.evaluative_adjective.register"></a>

### hermeneia.rules.vocabulary.evaluative_adjective.register(registry)

Register the rule.

* **Parameters:**
  **registry** ([*RuleRegistry*](engine.md#hermeneia.engine.registry.RuleRegistry)) – Rule registry used to resolve implementations.

<a id="module-hermeneia.rules.vocabulary.vague_verb"></a>

<a id="vague-verb"></a>

## Vague verb

Rule reporting vague or colloquial verbs.

<a id="hermeneia.rules.vocabulary.vague_verb.PARTICLE_DEPENDENCIES"></a>

### hermeneia.rules.vocabulary.vague_verb.PARTICLE_DEPENDENCIES *= frozenset({'prep', 'prt'})*

Dependencies that attach a particle to a verb, as in “end up” or “deal with”.

<a id="hermeneia.rules.vocabulary.vague_verb.OBJECT_DEPENDENCIES"></a>

### hermeneia.rules.vocabulary.vague_verb.OBJECT_DEPENDENCIES *= frozenset({'dobj', 'obj'})*

Dependencies of a direct object. A verb of `vague_verb_object_required` requires one.

<a id="hermeneia.rules.vocabulary.vague_verb.VagueVerbRule"></a>

### *class* hermeneia.rules.vocabulary.vague_verb.VagueVerbRule(settings)

Bases: [`AnnotatedRule`](rules-base.md#hermeneia.rules.base.AnnotatedRule)

Report vague verbs such as “go” or “deal with”.

The rule exempts “stay” with an explicit property or bound.
The property can be geometric, as in “stays planar”.
The bound can be numeric, as in “stays at zero”.

The rule exempts “land” for physical trajectories of objects or the gaze.

The rule exempts literal loss of data, information or completed work.
The rule still reports “lost in a flood of detail”.

A hyphenated adjective such as “short-lived” is exempt when its final token
has the dependency `amod` or `acomp`. Auxiliary verbs are exempt.
Quoted text, marked questionnaire responses and inline code are exempt.

A verb in the lexicon `vague_verb_object_required` must have a preceding subject
and a direct object to trigger the rule. For example, “and so does the log” has
no preceding subject.

The option `terms` selects verbs from the lists `everyday-verbs` and
`phrasal-verbs`. A phrasal verb matches through its particle.

<a id="hermeneia.rules.vocabulary.vague_verb.VagueVerbRule.term_list_options"></a>

#### term_list_options *: ClassVar[[tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), ...]]* *= ('terms',)*

Options whose value selects term lists, checked against the catalog when the profile
resolves.

<a id="hermeneia.rules.vocabulary.vague_verb.VagueVerbRule.metadata"></a>

#### metadata *: ClassVar[[RuleMetadata](rules-base.md#hermeneia.rules.base.RuleMetadata)]* *= RuleMetadata(rule_id='vocabulary.vague_verb', label='Replace a vague or colloquial verb with the relation that holds', layer=<Layer.SURFACE_STYLE: 'surface_style'>, tractability=<Tractability.CLASS_B: 'class_b'>, kind=<RuleKind.SOFT_HEURISTIC: 'soft_heuristic'>, default_severity=<Severity.WARNING: 'warning'>, supported_languages=frozenset({'en'}), default_weight=1.0, default_options={'terms': {'lists': ('everyday-verbs', 'phrasal-verbs'), 'add': (), 'remove': ()}}, profiles_active=frozenset(), abstain_when_flags=frozenset(), evidence_fields=('check', 'term'), suggestion_mode=<SuggestionMode.TACTIC_ONLY: 'tactic_only'>, experimental=False)*

Configured value for `metadata`.

<a id="hermeneia.rules.vocabulary.vague_verb.VagueVerbRule.check"></a>

#### check(doc, ctx)

Report each vague verb of the prose sentences.

* **Parameters:**
  * **doc** ([*Document*](document.md#hermeneia.document.model.Document)) – Document to inspect.
  * **ctx** ([*RuleContext*](rules-base.md#hermeneia.rules.base.RuleContext)) – Rule evaluation context.
* **Returns:**
  One finding per vague verb.
* **Return type:**
  [list](https://docs.python.org/3/builtins/stdtypes.html#list)[[Violation](rules-base.md#hermeneia.rules.base.Violation)]

<a id="hermeneia.rules.vocabulary.vague_verb.register"></a>

### hermeneia.rules.vocabulary.vague_verb.register(registry)

Register the rule.

* **Parameters:**
  **registry** ([*RuleRegistry*](engine.md#hermeneia.engine.registry.RuleRegistry)) – Rule registry used to resolve implementations.
