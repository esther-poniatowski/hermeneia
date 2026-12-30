"""Tests of the option of ``vocabulary.component_kind``, which the planted cases cannot set."""

from __future__ import annotations

from dataclasses import replace
from pathlib import Path

import pytest

from hermeneia.document.annotator import SpaCyDocumentAnnotator
from hermeneia.document.indexes import FeatureStore
from hermeneia.document.markdown import MarkdownDocumentParser
from hermeneia.document.parser import ParseRequest
from hermeneia.rules.base import RuleContext

RULE = "vocabulary.component_kind"


@pytest.mark.parametrize(
    ("source", "names", "count"),
    [
        ("The report is compiled by Chromata.\n", ("Chromata",), 1),
        ("The report is compiled by the tool Chromata.\n", ("Chromata",), 0),
        ("The report is compiled by Chromata.\n", (), 0),
    ],
)
def test_names_option_extends_the_scan(
    source, names, count, registry, language_pack, research_profile
) -> None:
    document = MarkdownDocumentParser(language_pack).parse(
        ParseRequest(source=source, path=Path("case.md"))
    )
    document = (
        SpaCyDocumentAnnotator(language_pack.parser_model)
        .annotate(document, research_profile)
        .document
    )
    settings = replace(research_profile.rules[RULE], options={"names": names})
    context = RuleContext(research_profile, language_pack, FeatureStore(document, document.indexes))
    assert len(registry.instantiate(settings).check(document, context)) == count
