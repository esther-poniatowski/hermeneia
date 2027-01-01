"""Language-pack contracts and shared settings."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Mapping


@dataclass(frozen=True)
class PreprocessingPolicy:
    """Preprocessingpolicy."""

    heavy_math_masking_ratio: float = 0.4
    symbol_dense_threshold: int = 4
    fragment_token_threshold: int = 4
    code_dominant_ratio: float = 0.5


@dataclass(frozen=True)
class LanguageLexicons:
    """Languagelexicons."""

    weak_support_verbs: frozenset[str] = frozenset()
    nominalization_suffixes: tuple[str, ...] = ()
    nominalization_allowlist: frozenset[str] = frozenset()
    nominalization_baseless_nouns: frozenset[str] = frozenset()
    personal_pronoun_markers: tuple[str, ...] = ()
    generic_one_markers: tuple[str, ...] = ()
    bare_pronoun_openers: tuple[str, ...] = ()
    bare_pronoun_predicate_starters: tuple[str, ...] = ()
    strong_claim_markers: tuple[str, ...] = ()
    negative_markers: tuple[str, ...] = ()
    imperative_opening_verbs: tuple[str, ...] = ()
    indefinite_reference_terms: tuple[str, ...] = ()
    evaluative_terms: frozenset[str] = frozenset()
    evaluative_technical_phrases: frozenset[str] = frozenset()
    vague_verb_lemmas: frozenset[str] = frozenset()
    vague_phrasal_verbs: frozenset[str] = frozenset()
    vague_verb_object_required: frozenset[str] = frozenset()
    mental_state_verb_lemmas: frozenset[str] = frozenset()
    human_subject_terms: frozenset[str] = frozenset()
    contractions: tuple[str, ...] = ()
    vague_mechanism_phrases: tuple[str, ...] = ()
    assumption_markers: tuple[str, ...] = ()
    proof_context_formal_openers: tuple[str, ...] = ()
    motivation_action_verbs: tuple[str, ...] = ()
    semicolon_parallel_starters: tuple[str, ...] = ()
    subordinate_clause_markers: tuple[str, ...] = ()
    display_interpretive_nouns: tuple[str, ...] = ()
    ambiguous_reference_verbs: tuple[str, ...] = ()
    ambiguous_reference_positions: tuple[str, ...] = ()
    explicit_reference_targets: tuple[str, ...] = ()
    citation_agent_verbs: tuple[str, ...] = ()
    citation_object_verbs: tuple[str, ...] = ()
    citation_forbidden_prepositions: tuple[str, ...] = ()
    citation_context_nouns: tuple[str, ...] = ()
    structural_metalanguage_terms: tuple[str, ...] = ()
    structural_metalanguage_positions: tuple[str, ...] = ()
    generic_link_reference_labels: tuple[str, ...] = ()
    procedural_link_terms: tuple[str, ...] = ()
    prose_math_phrases: tuple[str, ...] = ()
    assumption_hypothesis_terms: tuple[str, ...] = ()
    nominalization_linking_prepositions: frozenset[str] = frozenset()
    prepositions: frozenset[str] = frozenset()
    jargon_terms: frozenset[str] = frozenset()
    weak_final_words: frozenset[str] = frozenset()
    contrast_markers: tuple[str, ...] = ()
    explicit_contrast_markers: tuple[str, ...] = ()
    contrast_polarity_positive_terms: tuple[str, ...] = ()
    contrast_polarity_negative_terms: tuple[str, ...] = ()
    transition_connectors: tuple[str, ...] = ()
    transition_reference_heads: tuple[str, ...] = ()
    conditional_consequence_markers: tuple[str, ...] = ()
    inline_case_condition_markers: tuple[str, ...] = ()
    inline_case_fallback_markers: tuple[str, ...] = ()
    topic_sentence_openers: tuple[str, ...] = ()
    vague_rhetorical_openers: tuple[str, ...] = ()
    banned_transitions: tuple[str, ...] = ()
    abstract_framing_phrases: tuple[str, ...] = ()
    procedural_nominalization_terms: tuple[str, ...] = ()
    procedural_argument_markers: tuple[str, ...] = ()
    concrete_subject_terms: tuple[str, ...] = ()
    concrete_subject_action_verbs: tuple[str, ...] = ()
    abstract_compound_suffixes: tuple[str, ...] = ()
    lexicalized_compound_adjectives: tuple[str, ...] = ()
    verbose_preamble_markers: tuple[str, ...] = ()
    redundant_leadin_markers: tuple[str, ...] = ()
    list_framing_markers: tuple[str, ...] = ()
    concept_reference_labels: tuple[str, ...] = ()
    reformulation_markers: tuple[str, ...] = ()
    taxonomy_cardinality_targets: tuple[str, ...] = ()
    cardinality_number_words: tuple[str, ...] = ()
    filler_noun_terms: tuple[str, ...] = ()
    acronym_allowlist: frozenset[str] = frozenset()
    acronym_definition_stopwords: frozenset[str] = frozenset()
    definitional_markers: tuple[str, ...] = ()
    assumption_purpose_markers: tuple[str, ...] = ()
    formula_interpretation_markers: tuple[str, ...] = ()
    semicolon_connectors: tuple[str, ...] = ()
    qualitative_claim_markers: tuple[str, ...] = ()
    assumption_hypothesis_ignored_modifiers: frozenset[str] = frozenset()
    opening_purpose_markers: tuple[str, ...] = ()
    boilerplate_openers: tuple[str, ...] = ()
    imprecise_quantifier_terms: tuple[str, ...] = ()
    purpose_heading_markers: tuple[str, ...] = ()
    installation_heading_markers: tuple[str, ...] = ()
    usage_heading_markers: tuple[str, ...] = ()
    configuration_heading_markers: tuple[str, ...] = ()
    advanced_heading_markers: tuple[str, ...] = ()


@dataclass(frozen=True)
class LanguagePack:
    """Languagepack."""

    code: str
    name: str
    parser_model: str | None
    preprocessing: PreprocessingPolicy
    lexicons: LanguageLexicons
    rule_defaults: Mapping[str, Mapping[str, object]] = field(default_factory=dict)
    supported_rules: frozenset[str] = frozenset()
