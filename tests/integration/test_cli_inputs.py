"""Integration tests of the inputs of the command line: changed lines, kinds, exclusions and terms.

Each test builds a small project in a temporary directory, with a git repository where the test
requires a repository, and runs ``hermeneia lint`` in compact format, one finding per line. A test
reading a configuration file runs from that directory, where the search for the root finds the file.
"""

from __future__ import annotations

import subprocess
from pathlib import Path

import pytest
from typer.testing import CliRunner

from hermeneia.cli import app

CONTRACTION = "The bound doesn't hold.\n"
CLEAN = "The bound holds for every gain.\n"


def _git(root: Path, *args: str) -> None:
    """Run a git command in a test repository, with a fixed identity."""
    subprocess.run(
        ["git", "-c", "user.name=t", "-c", "user.email=t@t", "-c", "commit.gpgsign=false", *args],
        cwd=root,
        check=True,
        capture_output=True,
    )


def _lint(*args: str) -> list[str]:
    """Run the linter in compact format and return the reported rule ids."""
    result = CliRunner().invoke(app, ["lint", "--format", "compact", "--fail-on", "error", *args])
    assert result.exit_code in {0, 1}, result.output
    return [line.split()[2].rstrip(":") for line in result.stdout.splitlines() if line.strip()]


def test_changed_reports_only_the_changed_lines(tmp_path: Path) -> None:
    note = tmp_path / "note.md"
    note.write_text(CONTRACTION + "\n" + CLEAN, encoding="utf-8")
    _git(tmp_path, "init", "-q")
    _git(tmp_path, "add", "-A")
    _git(tmp_path, "commit", "-q", "-m", "base")
    note.write_text(CONTRACTION + "\n" + "The rate doesn't change.\n", encoding="utf-8")
    untracked = tmp_path / "new.md"
    untracked.write_text(CONTRACTION, encoding="utf-8")
    full = _lint(str(note), "--rule", "vocabulary.contraction")
    changed = _lint(str(tmp_path), "--changed", "--rule", "vocabulary.contraction")
    assert full.count("vocabulary.contraction") == 2
    # the unchanged first line of note.md is dropped; the untracked file counts in full
    assert changed.count("vocabulary.contraction") == 2


def test_changed_reports_a_removed_modal(tmp_path: Path) -> None:
    note = tmp_path / "note.md"
    kept = "Each gain must stay positive.\n"
    note.write_text("Each module can be loaded by its name.\n\n" + kept, encoding="utf-8")
    _git(tmp_path, "init", "-q")
    _git(tmp_path, "add", "-A")
    _git(tmp_path, "commit", "-q", "-m", "base")
    note.write_text("Each module is loaded by its name.\n\n" + kept, encoding="utf-8")
    rule = ("--rule", "linkage.removed_modal")
    assert _lint(str(tmp_path), "--changed", *rule) == ["linkage.removed_modal"]
    assert _lint(str(note), *rule) == []
    note.write_text("Each module can now be loaded by its name.\n\n" + kept, encoding="utf-8")
    assert _lint(str(tmp_path), "--changed", *rule) == []


def test_directory_collects_the_declared_kinds_outside_excluded_dirs(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    (tmp_path / "_backup").mkdir()
    (tmp_path / "_backup" / "old.md").write_text(CONTRACTION, encoding="utf-8")
    (tmp_path / "note.md").write_text(CONTRACTION, encoding="utf-8")
    (tmp_path / "settings.yaml").write_text(
        "# Capitalized comment doesn't fit.\nkey: 1\n", encoding="utf-8"
    )
    (tmp_path / "hermeneia.yml").write_text(
        "inputs:\n  kinds: [markdown, yaml]\n  exclude_dirs: [_backup]\n", encoding="utf-8"
    )
    found = _lint(str(tmp_path), "--rule", "vocabulary.contraction")
    assert found.count("vocabulary.contraction") == 2  # note.md and the YAML comment
    assert len(_lint(str(tmp_path), "--rule", "vocabulary.contraction", "--no-exclude")) == 3


def test_declared_terms_are_exempt(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)
    note = tmp_path / "note.md"
    note.write_text("The violation of the rule fails the run.\n", encoding="utf-8")
    assert "vocabulary.nominalization" in _lint(str(note), "--rule", "vocabulary.nominalization")
    (tmp_path / "hermeneia.yml").write_text(
        "terminology:\n  terms: [Violation]\n", encoding="utf-8"
    )
    assert "vocabulary.nominalization" not in _lint(
        str(note), "--rule", "vocabulary.nominalization"
    )


def test_several_targets_are_linted_together(tmp_path: Path) -> None:
    first, second = tmp_path / "a.md", tmp_path / "b.md"
    first.write_text(CONTRACTION, encoding="utf-8")
    second.write_text(CONTRACTION, encoding="utf-8")
    assert (
        _lint(str(first), str(second), "--rule", "vocabulary.contraction").count(
            "vocabulary.contraction"
        )
        == 2
    )


def test_frontmatter_keys_are_linted_on_their_lines(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    note = tmp_path / "note.md"
    note.write_text(
        '---\nsummary: "The violation of the rule fails the run."\n---\n# Note\n', encoding="utf-8"
    )
    rule = ("--rule", "vocabulary.nominalization")
    assert not _lint(str(note), *rule)
    (tmp_path / "hermeneia.yml").write_text(
        "inputs:\n  frontmatter_keys: [summary]\n", encoding="utf-8"
    )
    result = CliRunner().invoke(app, ["lint", "--format", "compact", *rule, str(note)])
    assert f"{note}:2: " in result.stdout
    assert "vocabulary.nominalization" in result.stdout


def test_source_rules_read_only_selected_frontmatter_values(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Report each selected value once and keep the original line of the body."""
    monkeypatch.chdir(tmp_path)
    note = tmp_path / "note.md"
    note.write_text(
        f'---\nsummary: "{CONTRACTION.strip()}"\n'
        f'private: "{CONTRACTION.strip()}"\n---\n{CONTRACTION}',
        encoding="utf-8",
    )
    args = ["lint", "--format", "compact", "--rule", "vocabulary.contraction", str(note)]
    result = CliRunner().invoke(app, args)
    assert [line.split(":")[1] for line in result.stdout.splitlines()] == ["5"]
    (tmp_path / "hermeneia.yml").write_text(
        "inputs:\n  frontmatter_keys: [summary]\n", encoding="utf-8"
    )
    result = CliRunner().invoke(app, args)
    assert sorted(line.split(":")[1] for line in result.stdout.splitlines()) == ["2", "5"]


def test_frontmatter_is_not_a_display_leadin(tmp_path: Path) -> None:
    """The first display in the body has no lead-in when only frontmatter precedes it."""
    note = tmp_path / "note.md"
    note.write_text("---\ntitle: A rate model\n---\n\n$$\nx = 1\n$$\n", encoding="utf-8")
    result = CliRunner().invoke(
        app, ["lint", "--format", "compact", "--rule", "math.display_math", str(note)]
    )
    assert f"{note}:5:" in result.stdout


def test_yaml_values_keep_prose_checks_without_field_form_warnings(tmp_path: Path) -> None:
    """Check the wording of a YAML value and leave its format to the schema."""
    record = tmp_path / "record.yml"
    record.write_text(
        "title: Cognitive Computational Neuroscience 2026\n"
        "gloss: inputs, outputs, etc.\n"
        "statement: how does the rate vary?\n"
        f'description: "{CONTRACTION.strip()}"\n',
        encoding="utf-8",
    )
    assert _lint(str(record), "--rule", "vocabulary.contraction") == ["vocabulary.contraction"]
    assert "structure.field_form" not in _lint(str(record))


def test_unparsable_frontmatter_keeps_the_body(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    (tmp_path / "hermeneia.yml").write_text(
        "inputs:\n  frontmatter_keys: [summary]\n", encoding="utf-8"
    )
    note = tmp_path / "note.md"
    note.write_text("---\nsummary: [unclosed\n---\n" + CONTRACTION, encoding="utf-8")
    found = _lint(str(note), "--rule", "vocabulary.contraction")
    assert sorted(found) == ["target/unparsable-file", "vocabulary.contraction"]
