from __future__ import annotations

from pathlib import Path

import pytest

from hermeneia.config.profile import ProfileResolver
from hermeneia.config.schema import parse_project_config
from hermeneia.document.indexes import FeatureStore
from hermeneia.document.markdown import MarkdownDocumentParser
from hermeneia.document.parser import ParseRequest
from hermeneia.rules.base import RuleContext


def _parse(language_pack, source: str):
    return MarkdownDocumentParser(language_pack).parse(
        ParseRequest(source=source, path=Path("demo.md"))
    )


def _rule_from_profile(registry, language_pack, config_payload: dict[str, object]):
    config = parse_project_config(config_payload)
    profile = ProfileResolver(registry).resolve(config, language_pack)
    settings = profile.rules["paragraph.vague_rhetorical_opener"]
    rule = registry.instantiate(settings)
    return profile, rule


def test_vague_rhetorical_opener_emits_for_default_phrase(registry, language_pack) -> None:
    profile, rule = _rule_from_profile(
        registry,
        language_pack,
        {
            "runtime": {"experimental_rules": True},
            "rules": {"active": ["paragraph.vague_rhetorical_opener"]},
        },
    )
    document = _parse(language_pack, "In this context, the sequence converges.\n")
    context = RuleContext(profile, language_pack, FeatureStore(document, document.indexes))
    violations = rule.check(document, context)
    assert len(violations) == 1
    assert violations[0].rule_id == "paragraph.vague_rhetorical_opener"
    assert violations[0].evidence is not None
    assert violations[0].evidence.features.get("opener") == "in this context"


@pytest.mark.parametrize(
    ("prefix", "opener", "condition"),
    [
        ("The model assumes a finite state space. ", "In this context", "assumes"),
        ("Assume a finite state space.\n\n", "In this context", "assume"),
        ("If the states are finite, the chain has a stationary law. ", "In this regard", "if"),
        ("The model has two parameters. ", "In this context", None),
        ("The model assumes a finite state space.\n\n# Result\n\n", "In this context", None),
        ("The model assumes a finite state space. ", "It should be noted that", None),
        ("The model assumes a finite state space. ", "As can be seen", None),
    ],
)
def test_rhetorical_opener_checks_the_preceding_condition(
    registry, language_pack, prefix, opener, condition
) -> None:
    profile, rule = _rule_from_profile(
        registry,
        language_pack,
        {
            "runtime": {"experimental_rules": True},
            "rules": {"active": ["paragraph.vague_rhetorical_opener"]},
        },
    )
    document = _parse(language_pack, f"{prefix}{opener}, the sequence converges.\n")
    context = RuleContext(profile, language_pack, FeatureStore(document, document.indexes))
    (finding,) = rule.check(document, context)
    assert finding.evidence is not None
    features = finding.evidence.features
    assert features["opener"] == opener.lower()
    if condition is None:
        assert "previous_sentence_id" not in features
        assert "?" not in finding.message
    else:
        previous = document.sentence_by_id(features["previous_sentence_id"])
        assert previous is not None
        assert previous.source_text == prefix.strip()
        assert features["condition_marker"] == condition
        assert finding.message.endswith("?")
        assert "condition" in finding.message
        assert "State the claim directly" not in finding.message


def test_vague_rhetorical_opener_honors_silenced_patterns(registry, language_pack) -> None:
    profile, rule = _rule_from_profile(
        registry,
        language_pack,
        {
            "runtime": {"experimental_rules": True},
            "rules": {
                "active": ["paragraph.vague_rhetorical_opener"],
                "overrides": {
                    "paragraph.vague_rhetorical_opener": {"silenced_patterns": ["in this context"]}
                },
            },
        },
    )
    document = _parse(language_pack, "In this context, the sequence converges.\n")
    context = RuleContext(profile, language_pack, FeatureStore(document, document.indexes))
    assert rule.check(document, context) == []


def test_vague_rhetorical_opener_supports_extra_patterns(registry, language_pack) -> None:
    profile, rule = _rule_from_profile(
        registry,
        language_pack,
        {
            "runtime": {"experimental_rules": True},
            "rules": {
                "active": ["paragraph.vague_rhetorical_opener"],
                "overrides": {
                    "paragraph.vague_rhetorical_opener": {"extra_patterns": ["for clarity"]}
                },
            },
        },
    )
    document = _parse(language_pack, "For clarity, we show the estimate.\n")
    context = RuleContext(profile, language_pack, FeatureStore(document, document.indexes))
    violations = rule.check(document, context)
    assert len(violations) == 1
    assert violations[0].evidence is not None
    assert violations[0].evidence.features.get("opener") == "for clarity"
