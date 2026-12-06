"""Tests of the terms read from the files of a project, through the field paths of Anagraphe."""

from __future__ import annotations

from pathlib import Path

import pytest
from pydantic import ValidationError

from hermeneia.config.schema import TerminologyConfig
from hermeneia.infrastructure.lexicon_files import load_terms


def _config(select: str) -> TerminologyConfig:
    return TerminologyConfig.model_validate({"files": [{"path": "terms.yml", "select": select}]})


def test_a_pattern_names_the_terms_of_a_mapping_and_of_a_sequence(tmp_path: Path) -> None:
    (tmp_path / "terms.yml").write_text(
        "terms:\n  g: {label: Gain}\nlist: [{label: drive}]\nplain: [finding, violation]\n",
        encoding="utf-8",
    )
    assert load_terms(_config("terms.*.label"), tmp_path) == {"gain"}
    assert load_terms(_config("list[*].label"), tmp_path) == {"drive"}
    assert load_terms(_config("plain"), tmp_path) == {"finding", "violation"}


def test_a_sequence_is_crossed_only_by_its_wildcard(tmp_path: Path) -> None:
    (tmp_path / "terms.yml").write_text("list: [{label: drive}]\n", encoding="utf-8")
    assert load_terms(_config("list.label"), tmp_path) == frozenset()


def test_a_text_that_is_no_field_path_pattern_is_rejected() -> None:
    with pytest.raises(ValidationError, match="invalid field path"):
        _config("terms[01].label")
