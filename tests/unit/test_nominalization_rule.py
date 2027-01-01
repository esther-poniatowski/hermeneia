from __future__ import annotations

from pathlib import Path

import pytest

from hermeneia.document.indexes import FeatureStore
from hermeneia.document.markdown import MarkdownDocumentParser
from hermeneia.document.parser import ParseRequest
from hermeneia.rules.base import RuleContext


def _parse(language_pack, source: str):
    return MarkdownDocumentParser(language_pack).parse(
        ParseRequest(source=source, path=Path("demo.md"))
    )


def test_nominalization_rule_emits_on_weak_support_verb(
    registry, language_pack, research_profile
) -> None:
    source = "The construction is a stable mechanism for approximation.\n"
    document = _parse(language_pack, source)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(research_profile.rules["vocabulary.nominalization"])
    violations = rule.check(document, context)
    assert len(violations) == 1
    violation = violations[0]
    assert violation.rule_id == "vocabulary.nominalization"
    assert violation.evidence is not None
    assert violation.evidence.features["signal_type"] == "weak_support_verb"


def test_nominalization_rule_emits_on_abstract_noun_phrase(
    registry, language_pack, research_profile
) -> None:
    source = "The composition of f with g yields a contraction.\n"
    document = _parse(language_pack, source)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(research_profile.rules["vocabulary.nominalization"])
    violations = rule.check(document, context)
    assert len(violations) == 1
    violation = violations[0]
    assert violation.rule_id == "vocabulary.nominalization"
    assert violation.evidence is not None
    assert violation.evidence.features["signal_type"] == "abstract_noun_phrase"


def test_nominalization_rule_allows_configured_technical_exceptions(
    registry, language_pack, research_profile
) -> None:
    source = "Uniqueness holds under compactness.\n"
    document = _parse(language_pack, source)
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    rule = registry.instantiate(research_profile.rules["vocabulary.nominalization"])
    violations = rule.check(document, context)
    assert violations == []


def _annotated_check(registry, language_pack, source: str, overrides=None, rule_id=None):
    """Return the findings of one rule on an annotated document."""
    from hermeneia.config.profile import ProfileResolver
    from hermeneia.config.schema import parse_project_config
    from hermeneia.document.annotator import SpaCyDocumentAnnotator

    rule_id = rule_id or "vocabulary.nominalization"
    rules: dict[str, object] = {"active": [rule_id]}
    if overrides:
        rules["overrides"] = {rule_id: {"options": overrides}}
    profile = ProfileResolver(registry).resolve(
        parse_project_config({"rules": rules}), language_pack
    )
    document = _parse(language_pack, source)
    document = (
        SpaCyDocumentAnnotator(language_pack.parser_model).annotate(document, profile).document
    )
    context = RuleContext(profile, language_pack, FeatureStore(document, document.indexes))
    return registry.instantiate(profile.rules[rule_id]).check(document, context)


PROCESS_NOUN_SENTENCES = (
    ("application", "The application of regularization results in a reduction of overfitting.\n"),
    ("derivation", "The derivation of the bound requires two lemmas.\n"),
    ("approval", "The approval of the researcher gates the release.\n"),
    ("crossing", "Vitruv reports each crossing of a boundary.\n"),
    ("reference", "The reference of the command lists each option.\n"),
    ("composition", "The composition of f with g yields a contraction.\n"),
)

OBJECT_NOUN_SENTENCES = (
    "The session holds commits of another agent.\n",
    "Pip lists the package in that environment.\n",
    "Each result keeps its version of the package.\n",
    "The brief lists ten open questions for the design.\n",
    "The key sets each option of the command.\n",
)


@pytest.mark.parametrize(("noun", "source"), PROCESS_NOUN_SENTENCES)
def test_nominalization_rule_flags_process_nouns(registry, language_pack, noun, source) -> None:
    violations = _annotated_check(registry, language_pack, source)
    assert [v.evidence.features["nominalization"] for v in violations] == [noun]


@pytest.mark.parametrize("source", OBJECT_NOUN_SENTENCES)
def test_nominalization_rule_skips_nouns_that_no_verb_forms(
    registry, language_pack, source
) -> None:
    assert _annotated_check(registry, language_pack, source) == []


def test_nominalization_baseless_exception_can_be_disabled(registry, language_pack) -> None:
    violations = _annotated_check(
        registry,
        language_pack,
        OBJECT_NOUN_SENTENCES[0],
        overrides={"allow_baseless_noun_exception": False},
    )
    assert [v.evidence.features["nominalization"] for v in violations] == ["session"]


def test_nominalization_extra_baseless_nouns_extend_the_lexicon(registry, language_pack) -> None:
    violations = _annotated_check(
        registry,
        language_pack,
        PROCESS_NOUN_SENTENCES[1][1],
        overrides={"extra_baseless_nouns": ["derivation"]},
    )
    assert violations == []


def test_nominalization_flags_documentation_unless_configured(registry, language_pack) -> None:
    source = "The documentation of the module lists each command.\n"
    assert len(_annotated_check(registry, language_pack, source)) == 1
    configured = _annotated_check(
        registry,
        language_pack,
        source,
        overrides={"extra_lexicalized_nouns": ["documentation"]},
    )
    assert configured == []


def test_indefinite_pronoun_moves_to_its_owning_rule(registry, language_pack) -> None:
    source = "The check found nothing in the log.\n"
    assert _annotated_check(registry, language_pack, source) == []
    owner = _annotated_check(
        registry, language_pack, source, rule_id="vocabulary.indefinite_reference"
    )
    assert [v.evidence.features["term"] for v in owner] == ["nothing"]


def test_baseless_lexicon_holds_only_suffix_candidates(language_pack) -> None:
    lexicons = language_pack.lexicons
    suffixes = tuple(lexicons.nominalization_suffixes)
    for noun in lexicons.nominalization_baseless_nouns:
        assert len(noun) >= 6 and noun.endswith(suffixes), noun
        assert noun not in lexicons.nominalization_allowlist, noun
