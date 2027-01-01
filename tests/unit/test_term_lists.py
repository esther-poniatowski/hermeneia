"""Selections of term lists, from the catalog of the pack and from the lists of a project."""

from __future__ import annotations

from pathlib import Path

import pytest

from hermeneia.config.profile import ProfileResolver
from hermeneia.config.schema import ConfigError, parse_project_config
from hermeneia.document.annotator import SpaCyDocumentAnnotator
from hermeneia.document.indexes import FeatureStore
from hermeneia.document.markdown import MarkdownDocumentParser
from hermeneia.document.parser import ParseRequest
from hermeneia.language.term_lists import TermListError, TermSelection, parse_selection
from hermeneia.rules.base import RuleContext

NOMINALIZATION = "vocabulary.nominalization"
SELECTING_RULES = (
    NOMINALIZATION,
    "vocabulary.stacked_nominalization_chain",
    "vocabulary.evaluative_adjective",
    "vocabulary.vague_verb",
    "vocabulary.anthropomorphic_verb",
)
PROCESS_NOUN = "The migration of the records keeps each identity.\n"


def _resolve(registry, language_pack, raw: dict[str, object]):
    """Return the profile of a raw configuration."""
    return ProfileResolver(registry).resolve(parse_project_config(raw), language_pack)


def _nouns(registry, language_pack, raw: dict[str, object]) -> list[str]:
    """Return the nouns that the nominalization rule reports on ``PROCESS_NOUN``."""
    profile = _resolve(registry, language_pack, {"rules": {"active": [NOMINALIZATION]}, **raw})
    document = MarkdownDocumentParser(language_pack).parse(
        ParseRequest(source=PROCESS_NOUN, path=Path("demo.md"))
    )
    document = (
        SpaCyDocumentAnnotator(language_pack.parser_model).annotate(document, profile).document
    )
    context = RuleContext(profile, language_pack, FeatureStore(document, document.indexes))
    violations = registry.instantiate(profile.rules[NOMINALIZATION]).check(document, context)
    return [violation.evidence.features["nominalization"] for violation in violations]


@pytest.mark.parametrize(
    "raw",
    (["baseless-nouns"], {"lists": "baseless-nouns"}, {"list": ["baseless-nouns"]}, {"add": [1]}),
)
def test_a_malformed_selection_is_rejected(raw) -> None:
    with pytest.raises(TermListError):
        parse_selection(raw, option="exempt")


def test_a_selection_removes_added_words() -> None:
    selection = TermSelection(("a",), frozenset({"y"}), frozenset({"x", "y"}))
    assert selection.resolve({"a": frozenset({"x", "z"})}) == frozenset({"z"})


def test_each_default_selection_names_lists_of_the_pack(registry, language_pack) -> None:
    profile = _resolve(registry, language_pack, {"rules": {"active": list(SELECTING_RULES)}})
    assert set(profile.rules) == set(SELECTING_RULES)


def test_an_unknown_list_fails_when_the_profile_resolves(registry, language_pack) -> None:
    override = {NOMINALIZATION: {"options": {"exempt": {"lists": ["lab-nouns"]}}}}
    with pytest.raises(ValueError, match="lab-nouns"):
        _resolve(registry, language_pack, {"rules": {"overrides": override}})


def test_a_project_list_joins_a_selection(registry, language_pack) -> None:
    assert _nouns(registry, language_pack, {}) == ["migration"]
    lists = ["property-nouns", "baseless-nouns", "software-artifacts", "lab-nouns"]
    raw = {
        "term_lists": {"lab-nouns": ["Migration"]},
        "rules": {
            "active": [NOMINALIZATION],
            "overrides": {NOMINALIZATION: {"options": {"exempt": {"lists": lists}}}},
        },
    }
    assert _nouns(registry, language_pack, raw) == []


def test_a_project_list_cannot_take_the_name_of_a_pack_list(registry, language_pack) -> None:
    with pytest.raises(ValueError, match="baseless-nouns"):
        _resolve(registry, language_pack, {"term_lists": {"baseless-nouns": ["migration"]}})


def test_a_project_list_name_is_lowercase_words_joined_by_hyphens() -> None:
    with pytest.raises(ConfigError, match="Lab Nouns"):
        parse_project_config({"term_lists": {"Lab Nouns": ["migration"]}})


def test_declared_terms_join_the_default_exemptions(registry, language_pack) -> None:
    raw = {"terminology": {"terms": ["Migration"]}}
    profile = _resolve(registry, language_pack, raw)
    assert profile.term_catalog(language_pack)["declared-terms"] == frozenset({"migration"})
    assert _nouns(registry, language_pack, raw) == []
