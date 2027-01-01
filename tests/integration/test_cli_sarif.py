"""Tests of the SARIF log of `hermeneia lint`.

Every log is checked with the package `elenchos_profile` of Elenchos, which holds the rules of
the findings profile; the tests copy none of them and check only the values that Hermeneia
writes.
"""

from __future__ import annotations

import json
import sys

import pytest
from elenchos_profile import log_text, violations
from typer.testing import CliRunner

import hermeneia.cli
from hermeneia.cli import app


def _log(path):
    """Return the log written at a path, once checked against the findings profile."""
    log = json.loads(path.read_text(encoding="utf-8"))
    assert violations(log) == []
    return log


def test_cli_lint_writes_a_sarif_log(tmp_path) -> None:
    source = tmp_path / "notes" / "sample.md"
    source.parent.mkdir()
    source.write_text("It's obvious.\n", encoding="utf-8")
    output = tmp_path / "build" / "hermeneia.sarif"
    result = CliRunner().invoke(
        app,
        [
            "lint",
            str(source),
            "--format",
            "sarif",
            "--output",
            str(output),
            "--root",
            str(tmp_path),
            "--rule",
            "vocabulary.contraction",
        ],
    )
    assert result.exit_code == 0, result.output
    run = _log(output)["runs"][0]
    assert run["tool"]["driver"]["name"] == "hermeneia"
    assert "vocabulary.contraction" in {rule["id"] for rule in run["tool"]["driver"]["rules"]}
    assert run["invocations"] == [{"executionSuccessful": True}]
    assert run["columnKind"] == "unicodeCodePoints"
    (finding,) = run["results"]
    assert finding["ruleId"] == "vocabulary.contraction"
    assert finding["level"] == "warning"
    location = finding["locations"][0]
    assert location["physicalLocation"]["artifactLocation"] == {
        "uri": "notes/sample.md",
        "uriBaseId": "SRCROOT",
    }
    assert location["logicalLocations"] == [{"name": "path:notes/sample.md"}]
    assert finding["partialFingerprints"]["discriminator/v1"] == "[It's] It's obvious."


@pytest.mark.parametrize("to_file", [True, False])
def test_cli_lint_writes_the_text_of_the_writer(tmp_path, monkeypatch, to_file) -> None:
    """The file or the standard output holds the canonical text of the log, byte for byte."""
    built = []
    original = hermeneia.cli.sarif_log

    def recording(*args, **kwargs):
        log = original(*args, **kwargs)
        built.append(log)
        return log

    monkeypatch.setattr(hermeneia.cli, "sarif_log", recording)
    source = tmp_path / "notes" / "a#b%c d.md"
    source.parent.mkdir()
    source.write_text("It's obvious.\n", encoding="utf-8")
    output = tmp_path / "build" / "hermeneia.sarif"
    arguments = ["lint", str(source), "--format", "sarif", "--root", str(tmp_path)]
    arguments += ["--rule", "vocabulary.contraction"]
    if to_file:
        arguments += ["--output", str(output)]
    result = CliRunner().invoke(app, arguments)
    assert result.exit_code == 0, result.output
    assert len(built) == 1
    expected = log_text(built[0]).encode("utf-8")
    assert (output.read_bytes() if to_file else result.stdout_bytes) == expected
    (finding,) = built[0]["runs"][0]["results"]
    location = finding["locations"][0]
    assert location["physicalLocation"]["artifactLocation"]["uri"] == "notes/a%23b%25c%20d.md"
    assert location["logicalLocations"] == [{"name": "path:notes/a%23b%25c d.md"}]


def test_cli_lint_declares_an_incomplete_run_on_a_rule_failure(tmp_path) -> None:
    module_path = tmp_path / "broken_sarif_module.py"
    module_path.write_text(
        "\n".join(
            [
                "from hermeneia.rules.base import Layer, RuleKind, RuleMetadata, Severity, SourcePatternRule, Tractability",
                "class BrokenRule(SourcePatternRule):",
                "    metadata = RuleMetadata(",
                "        rule_id='test.broken',",
                "        label='broken',",
                "        layer=Layer.SURFACE_STYLE,",
                "        tractability=Tractability.CLASS_A,",
                "        kind=RuleKind.SOFT_HEURISTIC,",
                "        default_severity=Severity.INFO,",
                "        supported_languages=frozenset({'en'}),",
                "    )",
                "    def check_source(self, lines, doc, ctx):",
                "        raise RuntimeError('synthetic rule failure')",
                "def register(registry):",
                "    registry.add(BrokenRule)",
            ]
        ),
        encoding="utf-8",
    )
    source = tmp_path / "sample.md"
    source.write_text("A plain sentence.\n", encoding="utf-8")
    output = tmp_path / "hermeneia.sarif"
    sys.path.insert(0, str(tmp_path))
    try:
        result = CliRunner().invoke(
            app,
            [
                "lint",
                str(source),
                "--format",
                "sarif",
                "--output",
                str(output),
                "--root",
                str(tmp_path),
                "--rule",
                "test.broken",
                "--load-rules",
                "broken_sarif_module",
            ],
        )
    finally:
        sys.path.remove(str(tmp_path))
    assert result.exit_code == 0, result.output
    (invocation,) = _log(output)["runs"][0]["invocations"]
    assert invocation["executionSuccessful"] is False
    (notification,) = invocation["toolExecutionNotifications"]
    assert notification["level"] == "error"
    assert "rule_execution_error" in notification["message"]["text"]


def test_cli_lint_refuses_sarif_with_changed(tmp_path) -> None:
    source = tmp_path / "sample.md"
    source.write_text("A plain sentence.\n", encoding="utf-8")
    changed = CliRunner().invoke(app, ["lint", str(source), "--format", "sarif", "--changed"])
    assert changed.exit_code == 2
    assert "--changed" in changed.output


def test_cli_lint_writes_any_format_to_the_output_file(tmp_path) -> None:
    source = tmp_path / "sample.md"
    source.write_text("It's obvious.\n", encoding="utf-8")
    output = tmp_path / "report.txt"
    result = CliRunner().invoke(
        app,
        ["lint", str(source), "--format", "compact", "-o", str(output)]
        + ["--rule", "vocabulary.contraction"],
    )
    assert result.exit_code == 0, result.output
    assert result.stdout == ""
    assert "warning vocabulary.contraction" in output.read_text(encoding="utf-8")


def test_unanalyzed_files_are_located_targets_of_a_complete_run(tmp_path, monkeypatch) -> None:
    """A file that cannot be read or parsed gives one located result; the others keep theirs."""
    monkeypatch.chdir(tmp_path)
    (tmp_path / "hermeneia.yml").write_text(
        "inputs:\n  kinds: [markdown, yaml]\n", encoding="utf-8"
    )
    (tmp_path / "note.md").write_text("It's obvious.\n", encoding="utf-8")
    (tmp_path / "latin.md").write_bytes(b"It's caf\xe9.\n")
    (tmp_path / "broken.yaml").write_text("key: [unclosed\n", encoding="utf-8")
    output = tmp_path / "hermeneia.sarif"
    result = CliRunner().invoke(
        app,
        [
            "lint",
            str(tmp_path),
            "--format",
            "sarif",
            "--output",
            str(output),
            "--root",
            str(tmp_path),
            "--rule",
            "vocabulary.contraction",
        ],
    )
    assert result.exit_code == 1, result.output
    run = _log(output)["runs"][0]
    assert run["invocations"] == [{"executionSuccessful": True}]
    located = sorted(
        (finding["ruleId"], finding["locations"][0]["logicalLocations"][0]["name"])
        for finding in run["results"]
    )
    assert located == [
        ("target/unparsable-file", "path:broken.yaml"),
        ("target/unreadable-file", "path:latin.md"),
        ("vocabulary.contraction", "path:note.md"),
    ]
    rules = {rule["id"]: rule for rule in run["tool"]["driver"]["rules"]}
    assert rules["target/unreadable-file"]["defaultConfiguration"]["level"] == "error"
    assert "target/unparsable-file" in rules
