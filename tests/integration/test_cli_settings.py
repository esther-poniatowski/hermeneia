"""Integration tests of the reserved options: root, configuration file and version."""

from __future__ import annotations

from pathlib import Path

import pytest
from typer.testing import CliRunner

from hermeneia import __version__
from hermeneia.cli import app

CONTRACTION = "The bound doesn't hold.\n"


def test_version_has_the_short_form() -> None:
    result = CliRunner().invoke(app, ["-v"])
    assert result.exit_code == 0
    assert result.stdout.strip() == __version__


def test_absent_settings_file_named_by_config_is_a_usage_error(tmp_path: Path) -> None:
    note = tmp_path / "note.md"
    note.write_text(CONTRACTION, encoding="utf-8")
    result = CliRunner().invoke(app, ["lint", str(note), "-c", str(tmp_path / "absent.yml")])
    assert result.exit_code == 2


def test_two_settings_files_stop_the_run(tmp_path: Path) -> None:
    note = tmp_path / "note.md"
    note.write_text(CONTRACTION, encoding="utf-8")
    (tmp_path / ".config").mkdir()
    (tmp_path / ".config" / "hermeneia.yml").write_text("{}\n", encoding="utf-8")
    (tmp_path / "hermeneia.yml").write_text("{}\n", encoding="utf-8")
    result = CliRunner().invoke(app, ["lint", str(note), "-r", str(tmp_path)])
    assert result.exit_code == 2
    assert "two places hold a configuration" in result.output


def test_root_from_the_variable_selects_the_settings_file(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    note = tmp_path / "note.md"
    note.write_text(CONTRACTION, encoding="utf-8")
    (tmp_path / "hermeneia.yml").write_text("reporting:\n  format: json\n", encoding="utf-8")
    arguments = ["lint", str(note), "--rule", "vocabulary.contraction"]
    assert '"results"' not in CliRunner().invoke(app, arguments).stdout
    monkeypatch.setenv("HERMENEIA_ROOT", str(tmp_path))
    assert '"results"' in CliRunner().invoke(app, arguments).stdout


def _reported_rules(note: Path, root: Path, *options: str) -> set[str]:
    """Return the ids of the rules reported on a note, under the configuration of a root."""
    result = CliRunner().invoke(
        app, ["lint", str(note), "--root", str(root), "--format", "compact", *options]
    )
    assert result.exit_code in {0, 1}, result.output
    return {line.split()[2].rstrip(":") for line in result.stdout.splitlines() if line.strip()}


@pytest.mark.parametrize(
    ("settings", "options", "reported"),
    [
        pytest.param("profile: {name: math}\n", [], False, id="configuration-decides"),
        pytest.param("{}\n", [], True, id="default-of-the-model"),
        pytest.param("profile: {name: math}\n", ["--profile", "research"], True, id="option-wins"),
        pytest.param("{}\n", ["--profile", "math"], False, id="option-without-key"),
    ],
)
def test_profile_comes_from_the_option_then_the_configuration_then_the_default(
    tmp_path: Path, settings: str, options: list[str], reported: bool
) -> None:
    # the profile math leaves out the rule on contractions, which the profile research activates
    note = tmp_path / "note.md"
    note.write_text(CONTRACTION, encoding="utf-8")
    (tmp_path / "hermeneia.yml").write_text(settings, encoding="utf-8")
    assert ("vocabulary.contraction" in _reported_rules(note, tmp_path, *options)) is reported


@pytest.mark.parametrize(
    ("runtime", "options", "reported"),
    [
        pytest.param("{experimental_rules: true}", [], True, id="configuration-decides"),
        pytest.param("{}", [], False, id="default-of-the-model"),
        pytest.param("{experimental_rules: false}", ["--experimental"], True, id="option-wins"),
    ],
)
def test_experimental_rules_come_from_the_option_then_the_configuration_then_the_default(
    tmp_path: Path, runtime: str, options: list[str], reported: bool
) -> None:
    note = tmp_path / "note.md"
    note.write_text("In this context, the sequence converges.\n", encoding="utf-8")
    (tmp_path / "hermeneia.yml").write_text(
        f"runtime: {runtime}\nrules: {{active: [paragraph.vague_rhetorical_opener]}}\n",
        encoding="utf-8",
    )
    rules = _reported_rules(note, tmp_path, *options)
    assert ("paragraph.vague_rhetorical_opener" in rules) is reported
