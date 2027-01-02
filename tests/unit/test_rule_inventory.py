from __future__ import annotations

from pathlib import Path

import pytest

from hermeneia.config.profile import ProfileResolver
from hermeneia.config.schema import parse_project_config
from hermeneia.document.annotator import SpaCyDocumentAnnotator
from hermeneia.document.indexes import FeatureStore
from hermeneia.document.markdown import MarkdownDocumentParser
from hermeneia.document.model import Document
from hermeneia.document.parser import ParseRequest
from hermeneia.engine.registry import RuleRegistry
from hermeneia.language.base import LanguagePack
from hermeneia.rules.base import ResolvedProfile, RuleContext


def _parse(language_pack: LanguagePack, source: str) -> Document:
    return MarkdownDocumentParser(language_pack).parse(
        ParseRequest(source=source, path=Path("demo.md"))
    )


def _annotate(
    language_pack: LanguagePack,
    profile: ResolvedProfile,
    document: Document,
) -> Document:
    return SpaCyDocumentAnnotator(language_pack.parser_model).annotate(document, profile).document


def _profile_for_rule(
    registry: RuleRegistry,
    language_pack: LanguagePack,
    rule_id: str,
) -> ResolvedProfile:
    """Return a profile with one explicitly selected rule."""
    return ProfileResolver(registry).resolve(
        parse_project_config({"rules": {"active": [rule_id]}}),
        language_pack,
    )


def test_passive_voice_rule_emits(registry, language_pack, research_profile) -> None:
    document = _parse(language_pack, "The theorem was proved by contradiction.\n")
    document = _annotate(language_pack, research_profile, document)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(research_profile.rules["syntax.passive_voice"])
    violations = rule.check(document, context)
    assert len(violations) == 1
    assert violations[0].rule_id == "syntax.passive_voice"


def test_stress_position_rule_emits_on_weak_terminal_token(
    registry, language_pack, research_profile
) -> None:
    source = "The residual bound is this.\n"
    document = _parse(language_pack, source)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(research_profile.rules["linkage.stress_position"])
    violations = rule.check(document, context)
    assert len(violations) == 1
    assert violations[0].rule_id == "linkage.stress_position"


def test_subordinate_clause_rule_emits_on_clause_stacking(
    registry, language_pack, research_profile
) -> None:
    source = (
        "Although the estimator is stable because the data are bounded, "
        "while the update remains small, the residual converges.\n"
    )
    document = _parse(language_pack, source)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(research_profile.rules["syntax.subordinate_clause"])
    violations = rule.check(document, context)
    assert len(violations) == 1
    assert violations[0].rule_id == "syntax.subordinate_clause"


def test_embedding_depth_rule_emits_on_highly_embedded_sentence(
    registry, language_pack, research_profile
) -> None:
    source = (
        "Although the estimator, which we introduced when the benchmark that the paper "
        "defines was released, improves accuracy, the variance remains unstable.\n"
    )
    document = _annotate(language_pack, research_profile, _parse(language_pack, source))
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(research_profile.rules["syntax.embedding_depth"])
    violations = rule.check(document, context)
    assert len(violations) >= 1
    assert violations[0].rule_id == "syntax.embedding_depth"


def test_sentence_length_rule_ignores_front_matter_metadata(
    registry, language_pack, research_profile
) -> None:
    source = (
        "---\n"
        "title: This metadata line is intentionally long and should never be parsed as prose even if it contains many words for threshold checks.\n"
        "---\n"
        "Short body sentence.\n"
    )
    document = _parse(language_pack, source)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(research_profile.rules["syntax.sentence_length"])
    violations = rule.check(document, context)
    assert violations == []


def test_sentence_length_rule_applies_inside_table_cells(
    registry, language_pack, research_profile
) -> None:
    source = (
        "| Column |\n"
        "| --- |\n"
        "| This table cell sentence is intentionally verbose because it contains enough words to cross the profile limit, includes multiple subordinate details, repeats context qualifiers, and still represents one sentence that should be linted like ordinary paragraph prose by the sentence-length rule. |\n"
    )
    document = _parse(language_pack, source)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(research_profile.rules["syntax.sentence_length"])
    violations = rule.check(document, context)
    assert len(violations) == 1
    assert violations[0].rule_id == "syntax.sentence_length"


def test_sentence_length_rule_applies_inside_callout_text(
    registry, language_pack, research_profile
) -> None:
    source = "> [!NOTE] This callout title is intentionally long, introduces several qualifying phrases, repeats the central claim with contextual framing, and keeps everything in one sentence so the sentence-length rule must evaluate it as prose rather than callout marker syntax.\n"
    document = _parse(language_pack, source)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(research_profile.rules["syntax.sentence_length"])
    violations = rule.check(document, context)
    assert len(violations) == 1
    assert violations[0].rule_id == "syntax.sentence_length"


def test_transition_quality_rule_emits_on_unmarked_shift(
    registry, language_pack, research_profile
) -> None:
    source = (
        "The estimator controls the leading residual term.\n"
        "We now classify boundary regularity across unrelated domains.\n"
    )
    document = _parse(language_pack, source)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(research_profile.rules["linkage.transition_quality"])
    violations = rule.check(document, context)
    assert len(violations) == 1
    assert violations[0].rule_id == "linkage.transition_quality"


def test_transition_quality_rule_emits_on_if_consequence_without_then(
    registry, language_pack, research_profile
) -> None:
    source = "If the residual stays bounded, the estimate converges.\n"
    document = _parse(language_pack, source)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(research_profile.rules["linkage.transition_quality"])
    violations = rule.check(document, context)
    assert len(violations) == 1
    assert violations[0].rule_id == "linkage.transition_quality"
    assert violations[0].evidence is not None
    assert violations[0].evidence.features["issue"] == "if_consequence_without_then"


def test_transition_quality_rule_accepts_if_consequence_with_then(
    registry, language_pack, research_profile
) -> None:
    source = "If the residual stays bounded, then the estimate converges.\n"
    document = _parse(language_pack, source)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(research_profile.rules["linkage.transition_quality"])
    violations = rule.check(document, context)
    assert violations == []


def test_transition_quality_rule_skips_if_question_sentence(
    registry, language_pack, research_profile
) -> None:
    source = "If the basis is arbitrary, why does specialization emerge?\n"
    document = _parse(language_pack, source)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(research_profile.rules["linkage.transition_quality"])
    violations = rule.check(document, context)
    assert violations == []


def test_transition_quality_rule_emits_on_implicit_contrast_without_marker(
    registry, language_pack, research_profile
) -> None:
    source = (
        "The baseline trajectory converges under regularization. "
        "The baseline trajectory diverges under perturbation.\n"
    )
    document = _parse(language_pack, source)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(research_profile.rules["linkage.transition_quality"])
    violations = rule.check(document, context)
    assert len(violations) == 1
    assert violations[0].rule_id == "linkage.transition_quality"
    assert violations[0].evidence is not None
    assert violations[0].evidence.features["issue"] == "implicit_contrast_without_marker"


def test_transition_quality_rule_accepts_explicit_contrast_marker(
    registry, language_pack, research_profile
) -> None:
    source = "The baseline converges. By contrast, the variant diverges under perturbation.\n"
    document = _parse(language_pack, source)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(research_profile.rules["linkage.transition_quality"])
    violations = rule.check(document, context)
    assert violations == []


def test_transition_quality_rule_emits_on_inline_clause_contrast_without_marker(
    registry, language_pack, research_profile
) -> None:
    source = (
        "The baseline converges under regularization, the variant diverges under perturbation.\n"
    )
    document = _parse(language_pack, source)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(research_profile.rules["linkage.transition_quality"])
    violations = rule.check(document, context)
    assert len(violations) == 1
    assert violations[0].rule_id == "linkage.transition_quality"
    assert violations[0].evidence is not None
    assert violations[0].evidence.features["issue"] == "implicit_contrast_without_marker"


def test_transition_quality_rule_accepts_inline_clause_explicit_contrast_marker(
    registry, language_pack, research_profile
) -> None:
    source = (
        "The baseline converges under regularization, whereas the variant diverges "
        "under perturbation.\n"
    )
    document = _parse(language_pack, source)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(research_profile.rules["linkage.transition_quality"])
    violations = rule.check(document, context)
    assert violations == []


def test_sentence_redundancy_rule_emits_on_adjacent_restatement(
    registry, language_pack, research_profile
) -> None:
    source = (
        "The argument controls the leading term in the expansion.\n"
        "The argument controls the leading term in the expansion.\n"
    )
    document = _parse(language_pack, source)
    document = _annotate(language_pack, research_profile, document)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(research_profile.rules["paragraph.sentence_redundancy"])
    violations = rule.check(document, context)
    assert len(violations) == 1
    assert violations[0].rule_id == "paragraph.sentence_redundancy"


def test_lexical_repetition_rule_emits_on_nonadjacent_restatement(
    registry, language_pack, research_profile
) -> None:
    source = (
        "The mapping controls the leading residual term.\n"
        "This sentence introduces notation for the boundary set.\n"
        "The mapping controls the leading residual term.\n"
    )
    document = _parse(language_pack, source)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(research_profile.rules["paragraph.lexical_repetition"])
    violations = rule.check(document, context)
    assert len(violations) == 1
    assert violations[0].rule_id == "paragraph.lexical_repetition"


def test_concept_reference_drift_rule_emits_on_label_churn(
    registry, language_pack, research_profile
) -> None:
    source = (
        "The method updates parameters with a projected step.\n"
        "The approach updates parameters with a projected step.\n"
        "The framework updates parameters with a projected step.\n"
    )
    document = _parse(language_pack, source)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(research_profile.rules["paragraph.concept_reference_drift"])
    violations = rule.check(document, context)
    assert len(violations) == 1
    assert violations[0].rule_id == "paragraph.concept_reference_drift"


def test_reformulation_inflation_rule_emits_on_restatement_marker(
    registry, language_pack, research_profile
) -> None:
    source = (
        "The estimate bounds the residual term uniformly.\n"
        "In other words, the estimate bounds the residual term uniformly.\n"
    )
    document = _parse(language_pack, source)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(research_profile.rules["paragraph.reformulation_inflation"])
    violations = rule.check(document, context)
    assert len(violations) == 1
    assert violations[0].rule_id == "paragraph.reformulation_inflation"


def test_paragraph_redundancy_rule_emits_on_duplicate_paragraphs(
    registry, language_pack, research_profile
) -> None:
    source = (
        "The contraction argument controls the nonlinear residual term.\n\n"
        "The contraction argument controls the nonlinear residual term.\n"
    )
    document = _parse(language_pack, source)
    document = _annotate(language_pack, research_profile, document)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(research_profile.rules["paragraph.paragraph_redundancy"])
    violations = rule.check(document, context)
    assert len(violations) == 1
    assert violations[0].rule_id == "paragraph.paragraph_redundancy"


def test_heading_capitalization_rule_emits_for_mixed_styles(
    registry, language_pack, research_profile
) -> None:
    source = "# Intro\n\n## Main Result\n\n## main derivation\n"
    document = _parse(language_pack, source)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(research_profile.rules["structure.heading_capitalization"])
    violations = rule.check(document, context)
    assert len(violations) == 1
    assert violations[0].rule_id == "structure.heading_capitalization"


def test_jargon_density_rule_emits_for_learner_profile(registry, language_pack) -> None:
    config = parse_project_config(
        {
            "profile": {"name": "pedagogical", "audience": "learner"},
            "rules": {"active": ["terminology.jargon_density"]},
        }
    )
    profile = ProfileResolver(registry).resolve(config, language_pack)
    source = (
        "The homomorphism and isomorphism induce a stochastic asymptotic cohomology argument.\n"
    )
    document = _parse(language_pack, source)
    context = RuleContext(profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(profile.rules["terminology.jargon_density"])
    violations = rule.check(document, context)
    assert len(violations) == 1
    assert violations[0].rule_id == "terminology.jargon_density"


def test_math_proof_marker_rule_emits_without_proof_opener(
    registry, language_pack, research_profile
) -> None:
    source = "The estimate follows.\n\n$\\square$\n"
    document = _parse(language_pack, source)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(research_profile.rules["math.proof_marker"])
    violations = rule.check(document, context)
    assert len(violations) == 1
    assert violations[0].rule_id == "math.proof_marker"


def test_math_prose_math_rule_emits_on_paraphrased_relation(
    registry, language_pack, research_profile
) -> None:
    source = "The gain is given by the product of x times y.\n"
    document = _parse(language_pack, source)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(research_profile.rules["math.prose_math"])
    violations = rule.check(document, context)
    assert len(violations) == 1
    assert violations[0].rule_id == "math.prose_math"


def test_surface_abstract_framing_rule_emits(registry, language_pack, research_profile) -> None:
    source = "The fact that the residual decays implies stability.\n"
    document = _parse(language_pack, source)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(research_profile.rules["vocabulary.abstract_framing"])
    violations = rule.check(document, context)
    assert len(violations) == 1
    assert violations[0].rule_id == "vocabulary.abstract_framing"


def test_surface_vague_phrasing_rule_emits(registry, language_pack, research_profile) -> None:
    source = "The update affects convergence in many ways.\n"
    document = _parse(language_pack, source)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(research_profile.rules["vocabulary.vague_phrasing"])
    violations = rule.check(document, context)
    assert len(violations) == 1
    assert violations[0].rule_id == "vocabulary.vague_phrasing"


def test_surface_vague_phrasing_rule_emits_on_vague_way_pattern(
    registry, language_pack, research_profile
) -> None:
    source = "The update offers a way to improve outcomes.\n"
    document = _parse(language_pack, source)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(research_profile.rules["vocabulary.vague_phrasing"])
    violations = rule.check(document, context)
    assert len(violations) == 1
    assert violations[0].rule_id == "vocabulary.vague_phrasing"
    assert violations[0].evidence is not None
    assert violations[0].evidence.features["phrase"] == "way to"


def test_surface_vague_phrasing_rule_emits_inside_list_item(
    registry, language_pack, research_profile
) -> None:
    source = "- This adjustment works in a way that masks the mechanism.\n"
    document = _parse(language_pack, source)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(research_profile.rules["vocabulary.vague_phrasing"])
    violations = rule.check(document, context)
    assert len(violations) == 1
    assert violations[0].rule_id == "vocabulary.vague_phrasing"
    assert violations[0].evidence is not None
    assert violations[0].evidence.features["phrase"] == "in a way"


def test_surface_noun_cluster_rule_emits(registry, language_pack, research_profile) -> None:
    source = "High-order sparse tensor factorization pipeline design improves robustness.\n"
    document = _parse(language_pack, source)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(research_profile.rules["vocabulary.noun_cluster"])
    violations = rule.check(document, context)
    assert len(violations) == 1
    assert violations[0].rule_id == "vocabulary.noun_cluster"


def test_surface_cross_reference_rule_emits(registry, language_pack, research_profile) -> None:
    source = "As discussed above, the estimate remains stable.\n"
    document = _parse(language_pack, source)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(research_profile.rules["reference.cross_reference"])
    violations = rule.check(document, context)
    assert len(violations) == 1
    assert violations[0].rule_id == "reference.cross_reference"


def test_surface_abstract_compound_modifier_rule_emits(
    registry, language_pack, research_profile
) -> None:
    source = "This is a context-dependent strategy for calibration.\n"
    document = _parse(language_pack, source)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(research_profile.rules["vocabulary.abstract_compound_modifier"])
    violations = rule.check(document, context)
    assert len(violations) == 1
    assert violations[0].rule_id == "vocabulary.abstract_compound_modifier"


def test_surface_abstract_compound_modifier_rule_emits_on_spaced_suffix_form(
    registry, language_pack, research_profile
) -> None:
    source = "We use a context dependent strategy for calibration.\n"
    document = _parse(language_pack, source)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(research_profile.rules["vocabulary.abstract_compound_modifier"])
    violations = rule.check(document, context)
    assert len(violations) == 1
    assert violations[0].rule_id == "vocabulary.abstract_compound_modifier"
    assert violations[0].evidence is not None
    assert violations[0].evidence.features["signal"] == "spaced_suffix"


def test_surface_assumption_hypothesis_framing_rule_emits(
    registry, language_pack, research_profile
) -> None:
    source = "Under the compactness assumption, the sequence converges.\n"
    document = _parse(language_pack, source)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(research_profile.rules["vocabulary.assumption_hypothesis_framing"])
    violations = rule.check(document, context)
    assert len(violations) == 1
    assert violations[0].rule_id == "vocabulary.assumption_hypothesis_framing"


def test_surface_indefinite_reference_rule_emits(registry, language_pack, research_profile) -> None:
    source = "Everything improves somehow in the argument.\n"
    document = _parse(language_pack, source)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(research_profile.rules["vocabulary.indefinite_reference"])
    violations = rule.check(document, context)
    assert len(violations) == 1
    assert violations[0].rule_id == "vocabulary.indefinite_reference"


def test_surface_double_negative_rule_emits(registry, language_pack, research_profile) -> None:
    source = "The estimate is not without error.\n"
    document = _parse(language_pack, source)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(research_profile.rules["vocabulary.double_negative"])
    violations = rule.check(document, context)
    assert len(violations) == 1
    assert violations[0].rule_id == "vocabulary.double_negative"


def test_surface_boilerplate_opener_rule_emits(registry, language_pack, research_profile) -> None:
    source = "Recently, there has been an increasing interest in this model.\n"
    document = _parse(language_pack, source)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(research_profile.rules["vocabulary.boilerplate_opener"])
    violations = rule.check(document, context)
    assert len(violations) == 1
    assert violations[0].rule_id == "vocabulary.boilerplate_opener"


def test_math_display_ambiguous_rule_emits(registry, language_pack, research_profile) -> None:
    source = "$$ a $$ and $$ b $$\n"
    document = _parse(language_pack, source)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(research_profile.rules["math.display_ambiguous"])
    violations = rule.check(document, context)
    assert len(violations) == 1
    assert violations[0].rule_id == "math.display_ambiguous"


def test_math_display_unclosed_rule_emits_and_closed_display_passes(
    registry, language_pack, research_profile
) -> None:
    unclosed = _parse(language_pack, "$$\na+b\n")
    context = RuleContext(research_profile, language_pack, FeatureStore(unclosed, unclosed.indexes))
    rule = registry.instantiate(research_profile.rules["math.display_unclosed"])
    unclosed_violations = rule.check(unclosed, context)
    assert len(unclosed_violations) == 1
    assert unclosed_violations[0].rule_id == "math.display_unclosed"

    closed = _parse(language_pack, "$$\na+b\n$$\n")
    closed_context = RuleContext(
        research_profile, language_pack, FeatureStore(closed, closed.indexes)
    )
    assert rule.check(closed, closed_context) == []


def test_math_display_rules_read_the_formulas_of_merismos(
    registry, language_pack, research_profile
) -> None:
    unclosed = registry.instantiate(research_profile.rules["math.display_unclosed"])
    ambiguous = registry.instantiate(research_profile.rules["math.display_ambiguous"])

    def lines(rule, source: str) -> list[int]:
        document = _parse(language_pack, source)
        context = RuleContext(
            research_profile, language_pack, FeatureStore(document, document.indexes)
        )
        return [violation.span.start_line for violation in rule.check(document, context)]

    # A delimiter inside a code span opens no formula.
    assert lines(unclosed, "Write `$$` to open.\n\n$$\na\n$$\n") == []
    assert lines(ambiguous, "Write `$$` or `$$` around $$a$$.\n") == []
    # A delimiter inside the frontmatter opens no formula.
    assert lines(unclosed, "---\nnote: costs $$\n---\nText.\n") == []
    # A delimiter in a sentence that no later delimiter closes stays literal, as in Obsidian.
    assert lines(unclosed, "$$ a $$ $$\n") == []
    assert lines(ambiguous, "$$ a $$ $$\n") == []


def test_math_inline_math_rule_emits_on_equation_like_inline(
    registry, language_pack, research_profile
) -> None:
    source = "We use $a = b + c$ in the argument.\n"
    document = _parse(language_pack, source)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(research_profile.rules["math.inline_math"])
    violations = rule.check(document, context)
    assert len(violations) == 1
    assert violations[0].rule_id == "math.inline_math"


def test_math_bare_symbol_rule_emits(registry, language_pack, research_profile) -> None:
    source = "We study a function on $\\Theta$ under perturbations.\n"
    document = _parse(language_pack, source)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(research_profile.rules["math.bare_symbol"])
    violations = rule.check(document, context)
    assert len(violations) == 1
    assert violations[0].rule_id == "math.bare_symbol"


def test_math_shorthand_rule_emits_on_input_magnitude_alias(
    registry, language_pack, research_profile
) -> None:
    source = "$$\n\\rho := \\|\\mathbf{u}\\|\n$$\n"
    document = _parse(language_pack, source)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(research_profile.rules["math.shorthand"])
    violations = rule.check(document, context)
    assert len(violations) == 1
    assert violations[0].rule_id == "math.shorthand"


def test_math_imperative_opening_rule_emits_on_fix(
    registry, language_pack, research_profile
) -> None:
    source = "Fix x in X.\n"
    document = _parse(language_pack, source)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(research_profile.rules["math.imperative_opening"])
    violations = rule.check(document, context)
    assert len(violations) == 1
    assert violations[0].rule_id == "math.imperative_opening"


def test_surface_see_link_rule_emits(registry, language_pack, research_profile) -> None:
    source = "See [Lemma 2](#^lemma-two).\n"
    document = _parse(language_pack, source)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(research_profile.rules["reference.see_link"])
    violations = rule.check(document, context)
    assert len(violations) == 1
    assert violations[0].rule_id == "reference.see_link"


def test_surface_see_link_rule_reads_the_links_of_merismos(
    registry, language_pack, research_profile
) -> None:
    rule = registry.instantiate(research_profile.rules["reference.see_link"])

    def phrases(source: str) -> list[str]:
        document = _parse(language_pack, source)
        context = RuleContext(
            research_profile, language_pack, FeatureStore(document, document.indexes)
        )
        return [
            violation.evidence.features["phrase"] for violation in rule.check(document, context)
        ]

    # Each link led by "see" is reported, a wikilink included.
    assert phrases("See [the bound](a.md), and see: [[note]].\n") == ["see [", "see: ["]
    # A bracket opening no link, a footnote and an embed are not links.
    assert phrases("See [the bound] below, see [^1] and see ![a figure](f.png).\n") == []


def test_surface_generic_link_text_rule_emits(registry, language_pack, research_profile) -> None:
    source = "[Lemma (Boundary bound)](#^lemma-two)\n"
    document = _parse(language_pack, source)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(research_profile.rules["reference.generic_link_text"])
    violations = rule.check(document, context)
    assert len(violations) == 1
    assert violations[0].rule_id == "reference.generic_link_text"


def test_surface_generic_link_text_rule_emits_on_procedural_term(
    registry, language_pack, research_profile
) -> None:
    source = "[normality specialization](#^note-specialization)\n"
    document = _parse(language_pack, source)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(research_profile.rules["reference.generic_link_text"])
    violations = rule.check(document, context)
    assert len(violations) == 1
    assert violations[0].rule_id == "reference.generic_link_text"
    assert violations[0].evidence is not None
    assert violations[0].evidence.features["signal"] == "procedural_term"


def test_surface_generic_link_text_rule_reads_a_text_crossing_a_line(
    registry, language_pack, research_profile
) -> None:
    source = "The bound follows from the [cache\nspecialization](#^note) of the model.\n"
    document = _parse(language_pack, source)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(research_profile.rules["reference.generic_link_text"])
    (violation,) = rule.check(document, context)
    assert (violation.span.start_line, violation.span.end_line) == (1, 2)
    assert source[violation.span.start : violation.span.end] == "cache\nspecialization"


def test_surface_generic_link_text_rule_leaves_embeds_and_wikilinks(
    registry, language_pack, research_profile
) -> None:
    source = "![cache specialization](f.png) and [[note|cache specialization]]\n"
    document = _parse(language_pack, source)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(research_profile.rules["reference.generic_link_text"])
    assert rule.check(document, context) == []


def test_surface_generic_link_text_rule_uses_configurable_reference_labels(
    registry, language_pack
) -> None:
    config = parse_project_config(
        {
            "rules": {
                "active": ["reference.generic_link_text"],
                "overrides": {
                    "reference.generic_link_text": {
                        "options": {"reference_labels": ["fact"]},
                    }
                },
            }
        }
    )
    profile = ProfileResolver(registry).resolve(config, language_pack)
    source = "[Fact 2](#^fact-two)\n"
    document = _parse(language_pack, source)
    context = RuleContext(profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(profile.rules["reference.generic_link_text"])
    violations = rule.check(document, context)
    assert len(violations) == 1
    assert violations[0].rule_id == "reference.generic_link_text"
    assert violations[0].evidence is not None
    assert violations[0].evidence.features["signal"] == "citation_label"


def test_surface_numbered_case_rule_emits(registry, language_pack, research_profile) -> None:
    source = "Case 1: the residual is bounded.\n"
    document = _parse(language_pack, source)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(research_profile.rules["linkage.numbered_case"])
    violations = rule.check(document, context)
    assert len(violations) == 1
    assert violations[0].rule_id == "linkage.numbered_case"


def test_surface_case_scaffolding_rule_emits_on_plural_case_form(
    registry, language_pack, research_profile
) -> None:
    source = "In the non-normal cases, the residual term grows.\n"
    document = _parse(language_pack, source)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(research_profile.rules["linkage.case_scaffolding"])
    violations = rule.check(document, context)
    assert len(violations) == 1
    assert violations[0].rule_id == "linkage.case_scaffolding"


def test_structure_section_opener_block_kind_rule_emits(
    registry, language_pack, research_profile
) -> None:
    source = "# Setup\n\n$$\na=b\n$$\n"
    document = _parse(language_pack, source)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(research_profile.rules["structure.section_opener_block_kind"])
    violations = rule.check(document, context)
    assert len(violations) == 1
    assert violations[0].rule_id == "structure.section_opener_block_kind"


def test_structure_section_opener_block_kind_rule_emits_on_list_opening(
    registry, language_pack, research_profile
) -> None:
    source = "# Setup\n\n- item\n"
    document = _parse(language_pack, source)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(research_profile.rules["structure.section_opener_block_kind"])
    violations = rule.check(document, context)
    assert len(violations) == 1
    assert violations[0].rule_id == "structure.section_opener_block_kind"
    assert violations[0].evidence is not None
    assert violations[0].evidence.features["first_block_kind"] == "list"


def test_structure_section_opener_block_kind_rule_respects_heading_level_scope(
    registry, language_pack
) -> None:
    config = parse_project_config(
        {
            "profile": {"name": "research"},
            "rules": {
                "overrides": {
                    "structure.section_opener_block_kind": {
                        "options": {"apply_heading_levels": [2]},
                    }
                }
            },
        }
    )
    profile = ProfileResolver(registry).resolve(config, language_pack)
    source = "# Top\n\n- top item\n\n## Details\n\n- detail item\n"
    document = _parse(language_pack, source)
    context = RuleContext(profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(profile.rules["structure.section_opener_block_kind"])
    violations = rule.check(document, context)
    assert len(violations) == 1
    assert violations[0].rule_id == "structure.section_opener_block_kind"
    assert violations[0].span.start_line == 7


def test_structure_section_opener_block_kind_rule_respects_block_kind_filter(
    registry, language_pack
) -> None:
    config = parse_project_config(
        {
            "profile": {"name": "research"},
            "rules": {
                "overrides": {
                    "structure.section_opener_block_kind": {
                        "options": {"blocked_block_kinds": ["display_math", "code_block"]},
                    }
                }
            },
        }
    )
    profile = ProfileResolver(registry).resolve(config, language_pack)
    source = "# Setup\n\n- item\n"
    document = _parse(language_pack, source)
    context = RuleContext(profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(profile.rules["structure.section_opener_block_kind"])
    assert rule.check(document, context) == []


def test_structure_opening_sentence_presence_rule_respects_block_kind_filter(
    registry, language_pack
) -> None:
    config = parse_project_config(
        {
            "profile": {"name": "research"},
            "rules": {
                "overrides": {
                    "structure.opening_sentence_presence": {
                        "options": {"forbidden_block_kinds": ["table"]},
                    }
                }
            },
        }
    )
    profile = ProfileResolver(registry).resolve(config, language_pack)
    list_opening = _parse(language_pack, "- item\n")
    list_context = RuleContext(
        profile, language_pack, FeatureStore(list_opening, list_opening.indexes)
    )
    rule = registry.instantiate(profile.rules["structure.opening_sentence_presence"])
    assert rule.check(list_opening, list_context) == []

    table_opening = _parse(language_pack, "| A |\n| - |\n| x |\n")
    table_context = RuleContext(
        profile, language_pack, FeatureStore(table_opening, table_opening.indexes)
    )
    violations = rule.check(table_opening, table_context)
    assert len(violations) == 1
    assert violations[0].rule_id == "structure.opening_sentence_presence"
    assert violations[0].evidence is not None
    assert violations[0].evidence.features["first_structured_kind"] == "table"


def test_structure_section_balance_rule_emits(registry, language_pack, research_profile) -> None:
    source = (
        "# Long section\n\n"
        "This section introduces the central assumptions, then expands each premise with detailed "
        "motivations, examples, and implications for each stage of the argument progression.\n\n"
        "# Short section\n\n"
        "Brief note.\n"
    )
    document = _parse(language_pack, source)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(research_profile.rules["structure.section_balance"])
    violations = rule.check(document, context)
    assert len(violations) == 1
    assert violations[0].rule_id == "structure.section_balance"


def test_structure_section_order_sequence_rule_emits(
    registry, language_pack, research_profile
) -> None:
    source = (
        "# Installation\n\n"
        "Run the setup command.\n\n"
        "# Overview\n\n"
        "This page explains the purpose.\n"
    )
    document = _parse(language_pack, source)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(research_profile.rules["structure.section_order_sequence"])
    violations = rule.check(document, context)
    assert len(violations) == 1
    assert violations[0].rule_id == "structure.section_order_sequence"


def test_structure_opening_message_focus_rule_emits_on_enumeration_dominance(
    registry, language_pack, research_profile
) -> None:
    source = (
        "Clear, concise, convincing, fluid, organized, interesting, and useful prose matters.\n\n"
        "# Setup\n\n"
        "Details.\n"
    )
    document = _parse(language_pack, source)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(research_profile.rules["structure.opening_message_focus"])
    violations = rule.check(document, context)
    assert len(violations) == 1
    assert violations[0].rule_id == "structure.opening_message_focus"
    assert violations[0].evidence is not None
    assert violations[0].evidence.features["issue"] == "enumeration_dominant_opening"


def test_structure_orphan_section_rule_emits(registry, language_pack, research_profile) -> None:
    source = (
        "# Methods\n\n"
        "Short intro.\n\n"
        "## Algorithm\n\n"
        "The algorithm section contains details.\n"
    )
    document = _parse(language_pack, source)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(research_profile.rules["structure.orphan_section"])
    violations = rule.check(document, context)
    assert len(violations) == 1
    assert violations[0].rule_id == "structure.orphan_section"


def test_math_assumption_motivation_order_rule_emits(
    registry, language_pack, research_profile
) -> None:
    source = "Assume the sequence is bounded.\n"
    document = _parse(language_pack, source)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(research_profile.rules["math.assumption_motivation_order"])
    violations = rule.check(document, context)
    assert len(violations) == 1
    assert violations[0].rule_id == "math.assumption_motivation_order"


def test_math_proof_placement_context_rule_emits(registry, language_pack, research_profile) -> None:
    source = "Lemma 2. The bound holds.\n\nProof.\nThe argument is standard.\n"
    document = _parse(language_pack, source)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(research_profile.rules["math.proof_placement_context"])
    violations = rule.check(document, context)
    assert len(violations) == 1
    assert violations[0].rule_id == "math.proof_placement_context"


def test_math_display_followup_interpretation_rule_emits(registry, language_pack) -> None:
    source = "We derive the bound:\n\n$$\na=b+c+d+e+f+g\n$$\n\n" "The claim is immediate.\n"
    document = _parse(language_pack, source)
    profile = _profile_for_rule(registry, language_pack, "math.display_followup_interpretation")
    context = RuleContext(profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(profile.rules["math.display_followup_interpretation"])
    violations = rule.check(document, context)
    assert len(violations) == 1
    assert violations[0].rule_id == "math.display_followup_interpretation"


def test_math_consecutive_display_blocks_without_bridge_rule_emits(
    registry, language_pack, research_profile
) -> None:
    source = "Values are:\n\n$$\na=b\n$$\n\n$$\nc=d\n$$\n"
    document = _parse(language_pack, source)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(
        research_profile.rules["math.consecutive_display_blocks_without_bridge"]
    )
    violations = rule.check(document, context)
    assert len(violations) == 1
    assert violations[0].rule_id == "math.consecutive_display_blocks_without_bridge"


def test_math_display_followup_interpretation_rule_accepts_interpretive_followup(
    registry, language_pack
) -> None:
    source = (
        "We derive the bound:\n\n$$\na=b+c+d+e+f+g\n$$\n\n"
        "The equation shows how the correction term controls the residual.\n"
    )
    document = _parse(language_pack, source)
    profile = _profile_for_rule(registry, language_pack, "math.display_followup_interpretation")
    context = RuleContext(profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(profile.rules["math.display_followup_interpretation"])
    violations = rule.check(document, context)
    assert violations == []


def test_math_display_followup_interpretation_rule_skips_bare_pronoun_followup(
    registry, language_pack
) -> None:
    source = "We derive the bound:\n\n$$\na=b+c+d+e+f+g\n$$\n\nIt follows.\n"
    document = _parse(language_pack, source)
    profile = _profile_for_rule(registry, language_pack, "math.display_followup_interpretation")
    context = RuleContext(profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(profile.rules["math.display_followup_interpretation"])
    violations = rule.check(document, context)
    assert violations == []


@pytest.mark.parametrize(
    ("placement", "before", "after", "expected"),
    [
        ("before", True, False, 0),
        ("before", False, True, 1),
        ("after", True, False, 1),
        ("after", False, True, 0),
        ("either", True, False, 0),
        ("either", False, True, 0),
        ("either", False, False, 1),
    ],
)
def test_display_interpretation_placement(
    registry, language_pack, placement, before, after, expected
) -> None:
    explanation = "The bound controls the error."
    filler = "The claim is immediate."
    source = "\n\n".join(
        (
            explanation if before else filler,
            "$$\na=b+c+d+e+f+g\n$$",
            explanation if after else filler,
        )
    )
    document = _parse(language_pack, source)
    rule_id = "math.display_followup_interpretation"
    overrides = {rule_id: {"enabled": True, "options": {"placement": placement}}}
    profile = ProfileResolver(registry).resolve(
        parse_project_config({"rules": {"overrides": overrides}}), language_pack
    )
    context = RuleContext(profile, language_pack, FeatureStore(document, document.indexes))
    violations = registry.instantiate(profile.rules[rule_id]).check(document, context)
    assert len(violations) == expected
    if violations:
        assert placement in violations[0].message


@pytest.mark.parametrize(
    ("placement", "grouped", "separator", "expected"),
    [
        ("after", False, "\n\n", 1),
        ("after", True, "\n\n", 0),
        ("before", True, "\n\n", 0),
        ("either", True, "\n\n", 0),
        ("after", True, "\n\n# Next\n\n", 1),
        ("before", True, "\n\n# Next\n\n", 1),
        ("after", True, "\n\nThe claim is immediate.\n\n", 1),
    ],
)
def test_display_interpretation_groups_only_adjacent_displays(
    registry, language_pack, placement, grouped, separator, expected
) -> None:
    display = "$$\na=b+c+d+e+f+g\n$$"
    explanation = "The bound controls the error."
    source = f"{explanation}\n\n{display}{separator}{display}\n\n{explanation}"
    document = _parse(language_pack, source)
    rule_id = "math.display_followup_interpretation"
    options = {"placement": placement, "group_consecutive": grouped}
    overrides = {rule_id: {"enabled": True, "options": options}}
    profile = ProfileResolver(registry).resolve(
        parse_project_config({"rules": {"overrides": overrides}}), language_pack
    )
    context = RuleContext(profile, language_pack, FeatureStore(document, document.indexes))
    violations = registry.instantiate(profile.rules[rule_id]).check(document, context)
    assert len(violations) == expected


@pytest.mark.parametrize("options", [{"placement": "around"}, {"group_consecutive": "maybe"}])
def test_display_interpretation_rejects_invalid_options(registry, language_pack, options) -> None:
    rule_id = "math.display_followup_interpretation"
    overrides = {rule_id: {"enabled": True, "options": options}}
    config = parse_project_config({"rules": {"overrides": overrides}})
    with pytest.raises(ValueError, match="Invalid options for rule"):
        ProfileResolver(registry).resolve(config, language_pack)


def test_surface_bare_pronoun_opening_rule_emits(registry, language_pack, research_profile) -> None:
    source = "It follows that the estimate converges.\n"
    document = _parse(language_pack, source)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(research_profile.rules["reference.bare_pronoun_opening"])
    violations = rule.check(document, context)
    assert len(violations) == 1
    assert violations[0].rule_id == "reference.bare_pronoun_opening"
    assert violations[0].evidence is not None
    assert violations[0].evidence.features["pronoun"] == "it"


def test_surface_bare_pronoun_opening_rule_accepts_named_subject(
    registry, language_pack, research_profile
) -> None:
    source = "This expression implies stability.\n"
    document = _parse(language_pack, source)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(research_profile.rules["reference.bare_pronoun_opening"])
    violations = rule.check(document, context)
    assert violations == []


def test_math_display_math_rule_emits_on_punctuation_before_linebreak(
    registry, language_pack, research_profile
) -> None:
    source = (
        "We compute the decomposition:\n\n$$\n\\begin{aligned}\n"
        "a &= b, \\\\\n"
        "c &= d\n"
        "\\end{aligned}\n$$\n"
    )
    document = _parse(language_pack, source)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(research_profile.rules["math.display_math"])
    violations = rule.check(document, context)
    assert len(violations) == 1
    assert violations[0].rule_id == "math.display_math"
    assert violations[0].evidence is not None
    assert violations[0].evidence.features["check"] == "punctuation_before_linebreak"


def test_math_display_math_rule_allows_internal_nonterminal_punctuation(
    registry, language_pack, research_profile
) -> None:
    source = "We define the map:\n\n$$\nf(a,b)=a+b\n$$\n"
    document = _parse(language_pack, source)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(research_profile.rules["math.display_math"])
    violations = rule.check(document, context)
    assert violations == []


def test_math_display_math_rule_emits_on_missing_colon_in_leadin(
    registry, language_pack, research_profile
) -> None:
    source = "We define the map\n\n$$\nf(a,b)=a+b\n$$\n"
    document = _parse(language_pack, source)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(research_profile.rules["math.display_math"])
    violations = rule.check(document, context)
    assert len(violations) == 1
    assert violations[0].rule_id == "math.display_math"
    assert violations[0].evidence is not None
    assert violations[0].evidence.features["check"] == "missing_leadin_colon"


def test_math_display_math_rule_respects_leadin_colon_override(registry, language_pack) -> None:
    config = parse_project_config(
        {
            "rules": {
                "active": ["math.display_math"],
                "overrides": {"math.display_math": {"options": {"require_leadin_colon": False}}},
            }
        }
    )
    profile = ProfileResolver(registry).resolve(config, language_pack)
    source = "We define the map\n\n$$\nf(a,b)=a+b\n$$\n"
    document = _parse(language_pack, source)
    context = RuleContext(profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(profile.rules["math.display_math"])
    assert rule.check(document, context) == []


def test_math_consecutive_display_blocks_without_bridge_rule_passes_with_motivation(
    registry, language_pack, research_profile
) -> None:
    source = "We introduce two identities:\n\n$$\na=b\n$$\n\n" "$$\nc=d\n$$\n"
    document = _parse(language_pack, source)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(
        research_profile.rules["math.consecutive_display_blocks_without_bridge"]
    )
    violations = rule.check(document, context)
    assert violations == []


def test_discourse_semicolon_connector_rule_emits(
    registry, language_pack, research_profile
) -> None:
    source = "The bound is stable; the estimate remains tight.\n"
    document = _parse(language_pack, source)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(research_profile.rules["linkage.semicolon_connector"])
    violations = rule.check(document, context)
    assert len(violations) == 1
    assert violations[0].rule_id == "linkage.semicolon_connector"


def test_discourse_semicolon_connector_rule_accepts_whereas_connector(
    registry, language_pack, research_profile
) -> None:
    source = "The bound is stable; whereas the baseline diverges.\n"
    document = _parse(language_pack, source)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(research_profile.rules["linkage.semicolon_connector"])
    violations = rule.check(document, context)
    assert violations == []


def test_paragraph_inline_enumeration_overload_rule_emits(
    registry, language_pack, research_profile
) -> None:
    source = (
        "We consider (i) the linear regime, (ii) the nonlinear regime, and "
        "(iii) the stochastic regime.\n"
    )
    document = _parse(language_pack, source)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(research_profile.rules["paragraph.inline_enumeration_overload"])
    violations = rule.check(document, context)
    assert len(violations) == 1
    assert violations[0].rule_id == "paragraph.inline_enumeration_overload"


def test_paragraph_inline_case_split_rule_emits(registry, language_pack, research_profile) -> None:
    source = "When g < 1, the series converges; when g >= 1, it diverges.\n"
    document = _parse(language_pack, source)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(research_profile.rules["paragraph.inline_case_split"])
    violations = rule.check(document, context)
    assert len(violations) == 1
    assert violations[0].rule_id == "paragraph.inline_case_split"


def test_paragraph_inline_case_split_rule_emits_on_if_otherwise_semicolon(
    registry, language_pack, research_profile
) -> None:
    source = "If g < 1, the series converges; otherwise, it diverges.\n"
    document = _parse(language_pack, source)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(research_profile.rules["paragraph.inline_case_split"])
    violations = rule.check(document, context)
    assert len(violations) == 1
    assert violations[0].rule_id == "paragraph.inline_case_split"
    assert violations[0].evidence is not None
    assert violations[0].evidence.features["issue"] == "conditional_fallback_semicolon"


def test_paragraph_inline_case_split_rule_emits_on_comma_repeated_conditionals(
    registry, language_pack, research_profile
) -> None:
    source = "If g < 1, the series converges, if g >= 1, it diverges.\n"
    document = _parse(language_pack, source)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(research_profile.rules["paragraph.inline_case_split"])
    violations = rule.check(document, context)
    assert len(violations) == 1
    assert violations[0].rule_id == "paragraph.inline_case_split"
    assert violations[0].evidence is not None
    assert violations[0].evidence.features["issue"] == "repeated_conditional_comma"


def test_paragraph_parallelism_rule_emits(registry, language_pack, research_profile) -> None:
    source = (
        "- Computing the residual map.\n"
        "- Bounding the correction term.\n"
        "- The final convergence statement.\n"
    )
    document = _parse(language_pack, source)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(research_profile.rules["paragraph.parallelism"])
    violations = rule.check(document, context)
    assert len(violations) == 1
    assert violations[0].rule_id == "paragraph.parallelism"


def test_audience_qualitative_claim_without_quant_support_rule_emits(
    registry, language_pack, research_profile
) -> None:
    source = "The method is robust across settings.\n"
    document = _parse(language_pack, source)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(
        research_profile.rules["evidence.qualitative_claim_without_quant_support"]
    )
    violations = rule.check(document, context)
    assert len(violations) == 1
    assert violations[0].rule_id == "evidence.qualitative_claim_without_quant_support"


def test_audience_imprecise_quantifier_without_citation_rule_emits(
    registry, language_pack, research_profile
) -> None:
    source = "Several methods improve the estimate, while others fail near the boundary.\n"
    document = _parse(language_pack, source)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(
        research_profile.rules["evidence.imprecise_quantifier_without_citation"]
    )
    violations = rule.check(document, context)
    assert len(violations) == 1
    assert violations[0].rule_id == "evidence.imprecise_quantifier_without_citation"


def test_reference_citation_as_agent_rule_emits_on_subject_citation(
    registry, language_pack, research_profile
) -> None:
    source = "[author2020] shows that the parser halts.\n"
    document = _parse(language_pack, source)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(research_profile.rules["reference.citation_as_agent"])
    violations = rule.check(document, context)
    assert len(violations) == 1
    assert violations[0].rule_id == "reference.citation_as_agent"
    assert violations[0].evidence is not None
    assert violations[0].evidence.features["issue"] == "citation_subject"


def test_reference_citation_as_agent_rule_emits_on_preposition_object(
    registry, language_pack, research_profile
) -> None:
    source = "The proof follows from [author2020].\n"
    document = _parse(language_pack, source)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(research_profile.rules["reference.citation_as_agent"])
    violations = rule.check(document, context)
    assert len(violations) == 1
    assert violations[0].rule_id == "reference.citation_as_agent"
    assert violations[0].evidence is not None
    assert violations[0].evidence.features["issue"] == "citation_preposition"


def test_reference_citation_as_agent_rule_supports_numeric_bracket_style(
    registry, language_pack
) -> None:
    profile = ProfileResolver(registry).resolve(
        parse_project_config(
            {
                "rules": {
                    "active": ["reference.citation_as_agent"],
                    "overrides": {
                        "reference.citation_as_agent": {
                            "options": {"citation_styles": ["numeric_bracket"]}
                        }
                    },
                }
            }
        ),
        language_pack,
    )
    source = "[12] shows that the parser halts.\n"
    document = _parse(language_pack, source)
    context = RuleContext(profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(profile.rules["reference.citation_as_agent"])
    violations = rule.check(document, context)
    assert len(violations) == 1
    assert violations[0].rule_id == "reference.citation_as_agent"
    assert violations[0].evidence is not None
    assert violations[0].evidence.features["issue"] == "citation_subject"


def test_reference_citation_tail_parenthetical_rule_emits_on_mid_sentence_citation(
    registry, language_pack, research_profile
) -> None:
    source = "In [author2020], the parser halts on every input.\n"
    document = _parse(language_pack, source)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(research_profile.rules["reference.citation_tail_parenthetical"])
    violations = rule.check(document, context)
    assert len(violations) == 1
    assert violations[0].rule_id == "reference.citation_tail_parenthetical"


def test_reference_citation_tail_parenthetical_rule_accepts_tail_citation(
    registry, language_pack, research_profile
) -> None:
    source = "The parser halts on every input [author2020].\n"
    document = _parse(language_pack, source)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(research_profile.rules["reference.citation_tail_parenthetical"])
    violations = rule.check(document, context)
    assert violations == []


def test_reference_citation_tail_parenthetical_rule_supports_author_year_parenthetical_style(
    registry, language_pack
) -> None:
    profile = ProfileResolver(registry).resolve(
        parse_project_config(
            {
                "rules": {
                    "active": ["reference.citation_tail_parenthetical"],
                    "overrides": {
                        "reference.citation_tail_parenthetical": {
                            "options": {"citation_styles": ["author_year_parenthetical"]}
                        }
                    },
                }
            }
        ),
        language_pack,
    )
    source = "In (Smith, 2020), the parser halts on every input.\n"
    document = _parse(language_pack, source)
    context = RuleContext(profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(profile.rules["reference.citation_tail_parenthetical"])
    violations = rule.check(document, context)
    assert len(violations) == 1
    assert violations[0].rule_id == "reference.citation_tail_parenthetical"


def test_reference_citation_tail_parenthetical_rule_accepts_tail_author_year_parenthetical(
    registry, language_pack
) -> None:
    profile = ProfileResolver(registry).resolve(
        parse_project_config(
            {
                "rules": {
                    "active": ["reference.citation_tail_parenthetical"],
                    "overrides": {
                        "reference.citation_tail_parenthetical": {
                            "options": {"citation_styles": ["author_year_parenthetical"]}
                        }
                    },
                }
            }
        ),
        language_pack,
    )
    source = "The parser halts on every input (Smith, 2020).\n"
    document = _parse(language_pack, source)
    context = RuleContext(profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(profile.rules["reference.citation_tail_parenthetical"])
    violations = rule.check(document, context)
    assert violations == []


def test_reference_structural_metalanguage_rule_emits(
    registry, language_pack, research_profile
) -> None:
    source = "The section below lists the remaining studies.\n"
    document = _parse(language_pack, source)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(research_profile.rules["reference.structural_metalanguage"])
    violations = rule.check(document, context)
    assert len(violations) == 1
    assert violations[0].rule_id == "reference.structural_metalanguage"


def test_vocabulary_filler_noun_scaffolding_rule_emits(
    registry, language_pack, research_profile
) -> None:
    source = "Several aspects remain unclear.\n"
    document = _parse(language_pack, source)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(research_profile.rules["vocabulary.filler_noun_scaffolding"])
    violations = rule.check(document, context)
    assert len(violations) == 1
    assert violations[0].rule_id == "vocabulary.filler_noun_scaffolding"


def test_vocabulary_cardinality_framing_rule_emits(
    registry, language_pack, research_profile
) -> None:
    source = "Three levels organize the item taxonomy.\n"
    document = _parse(language_pack, source)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(research_profile.rules["vocabulary.cardinality_framing"])
    violations = rule.check(document, context)
    assert len(violations) == 1
    assert violations[0].rule_id == "vocabulary.cardinality_framing"


def test_syntax_multi_action_sentence_rule_emits(registry, language_pack, research_profile) -> None:
    strict_profile = ProfileResolver(registry).resolve(
        parse_project_config(
            {
                "profile": {"name": "research"},
                "rules": {
                    "overrides": {
                        "syntax.multi_action_sentence": {"options": {"max_load_bearing_verbs": 1}}
                    }
                },
            }
        ),
        language_pack,
    )
    source = "The method identifies the boundary and measures the transfer.\n"
    document = _annotate(language_pack, strict_profile, _parse(language_pack, source))
    context = RuleContext(strict_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(strict_profile.rules["syntax.multi_action_sentence"])
    violations = rule.check(document, context)
    assert len(violations) == 1
    assert violations[0].rule_id == "syntax.multi_action_sentence"


def test_syntax_multi_action_sentence_rule_accepts_single_action(
    registry, language_pack, research_profile
) -> None:
    source = "The method identifies the boundary.\n"
    document = _annotate(language_pack, research_profile, _parse(language_pack, source))
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(research_profile.rules["syntax.multi_action_sentence"])
    violations = rule.check(document, context)
    assert violations == []


def test_structure_declarative_heading_rule_emits_on_question_heading(
    registry, language_pack, research_profile
) -> None:
    source = "# Why does transfer emerge?\n\nThe section states the answer.\n"
    document = _parse(language_pack, source)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(research_profile.rules["structure.declarative_heading"])
    violations = rule.check(document, context)
    assert len(violations) == 1
    assert violations[0].rule_id == "structure.declarative_heading"
    assert violations[0].evidence is not None
    assert violations[0].evidence.features["issue"] == "question_heading"


def test_structure_declarative_heading_rule_emits_on_imperative_heading(
    registry, language_pack, research_profile
) -> None:
    source = "# Define transfer geometry\n\nThe section states the answer.\n"
    document = _parse(language_pack, source)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(research_profile.rules["structure.declarative_heading"])
    violations = rule.check(document, context)
    assert len(violations) == 1
    assert violations[0].rule_id == "structure.declarative_heading"
    assert violations[0].evidence is not None
    assert violations[0].evidence.features["issue"] == "imperative_heading"


def test_passive_voice_rule_allows_topic_preserving_passive(
    registry, language_pack, research_profile
) -> None:
    source = (
        "The cache holds the index of every file across runs.\n"
        "This index is held by the cache of the reader across runs.\n"
    )
    document = _annotate(language_pack, research_profile, _parse(language_pack, source))
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(research_profile.rules["syntax.passive_voice"])
    violations = rule.check(document, context)
    assert violations == []
