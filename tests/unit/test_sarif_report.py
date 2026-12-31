"""Tests of the conversion of a violation into the records of the findings log."""

from __future__ import annotations

import dataclasses
from pathlib import Path

import pytest
from elenchos_profile import Region

from hermeneia.document.markdown import MarkdownDocumentParser
from hermeneia.document.model import Document, SourceKind
from hermeneia.document.parser import ParseRequest
from hermeneia.report.sarif import region, relative_path

SOURCE = "A first claim holds. A second claim follows.\n"


@pytest.fixture
def document(language_pack) -> Document:
    return MarkdownDocumentParser(language_pack).parse(
        ParseRequest(source=SOURCE, path=Path("demo.md"))
    )


def test_the_region_of_a_structured_source_holds_lines_only(document) -> None:
    span = document.blocks[0].sentences[1].span
    assert span.start_column > 1
    assert region(document, span) == Region(
        span.start_line, span.start_column, span.end_line, span.end_column
    )
    structured = dataclasses.replace(document, source_kind=SourceKind.YAML)
    assert region(structured, span) == Region(span.start_line, None, span.end_line, None)


def test_the_relative_path_keeps_its_characters(tmp_path) -> None:
    path = tmp_path / "notes" / "a#b%c d:e.md"
    assert relative_path(path, tmp_path) == "notes/a#b%c d:e.md"
    with pytest.raises(ValueError, match="outside the root"):
        relative_path(tmp_path.parent / "elsewhere.md", tmp_path)
