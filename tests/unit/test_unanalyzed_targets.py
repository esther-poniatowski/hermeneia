"""Unit tests of the files that Hermeneia reports as unanalyzed targets."""

from __future__ import annotations

from pathlib import Path

import pytest

from hermeneia.document.structured import SourceKind, project
from hermeneia.engine.targets import REASONS, UNREADABLE_FILE, UnanalyzedTarget


def test_a_target_takes_only_a_declared_reason() -> None:
    target = UnanalyzedTarget(Path("a.md"), UNREADABLE_FILE, "error")
    assert target.rule_id == "target/unreadable-file"
    with pytest.raises(ValueError, match="unknown reason"):
        UnanalyzedTarget(Path("a.md"), "crashed-rule", "error")


def test_every_reason_is_described() -> None:
    assert all(description.strip() for description in REASONS.values())


@pytest.mark.parametrize(
    ("kind", "source"),
    [(SourceKind.YAML, "key: [unclosed\n"), (SourceKind.PYTHON, "def broken(:\n")],
)
def test_a_source_that_does_not_parse_keeps_the_error(kind: SourceKind, source: str) -> None:
    projection = project(kind, source)
    assert projection.error
    assert projection.fields == ()


def test_a_source_that_parses_has_no_error() -> None:
    assert project(SourceKind.YAML, "key: value\n").error is None
