"""CLI adapter for the Hermeneia analysis pipeline."""

from __future__ import annotations

import dataclasses
import json
from pathlib import Path

import typer
from elenchos_profile import log_text, write_log

from hermeneia import __version__, info
from hermeneia.config.defaults import DEFAULT_PROFILE
from hermeneia.config.loader import discover_configuration, load_project_config
from hermeneia.config.profile import CliOverrides, ProfileResolver
from hermeneia.config.schema import ProjectConfig
from hermeneia.engine.registry import RuleRegistry
from hermeneia.engine.runner import AnalysisInput, AnalysisPolicy, AnalysisResult, AnalysisRunner
from hermeneia.engine.targets import UNPARSABLE_FILE, UNREADABLE_FILE, UnanalyzedTarget
from hermeneia.infrastructure.embeddings import build_embedding_backend
from hermeneia.language.registry import LanguageRegistry
from hermeneia.document.annotator import SpaCyDocumentAnnotator
from hermeneia.document.markdown import MarkdownDocumentParser
from hermeneia.document.model import SourceKind
from hermeneia.document.structured import project, project_frontmatter, source_kind
from hermeneia.infrastructure.changes import changed_files, changed_lines, replaced_lines
from hermeneia.report.annotations import build_excerpt
from hermeneia.report.sarif import sarif_log
from hermeneia.rules.base import Severity, SuggestionMode, Violation
from hermeneia.rules.loader import load_builtin_rules, load_external_rules

app = typer.Typer(add_completion=False, no_args_is_help=True)

SUPPORTED_SCORING_OUTPUTS = frozenset({"layer_scores", "global_score", "violation_list"})


@app.command("info")
def cli_info() -> None:
    """Display version and platform diagnostics."""

    typer.echo(info())


@app.command("lint")
def cli_lint(
    targets: list[Path] = typer.Argument(..., exists=True, readable=True, resolve_path=True),
    profile: str | None = typer.Option(
        None,
        "--profile",
        help=(
            "Profile preset to resolve before user overrides; default: profile.name of the "
            f"configuration, else {DEFAULT_PROFILE}."
        ),
    ),
    config: Path | None = typer.Option(
        None,
        "--config",
        "-c",
        help=(
            "Configuration file, relative to the current folder; default: hermeneia.yml at the "
            "root, in .config/, or in config/."
        ),
    ),
    output_format: str | None = typer.Option(
        None,
        "--format",
        help=(
            "Output format: text, compact, json or sarif; default: reporting.format of the "
            "configuration, else text."
        ),
    ),
    output: Path | None = typer.Option(
        None, "--output", "-o", help="File receiving the report, instead of standard output."
    ),
    root: Path | None = typer.Option(
        None,
        "--root",
        "-r",
        help=(
            "Folder holding the configuration file, against which its paths and the paths of a "
            "SARIF log resolve; default: HERMENEIA_ROOT, else the nearest ancestor holding the "
            "configuration file, else the current folder."
        ),
    ),
    rule: list[str] = typer.Option([], "--rule", help="Restrict analysis to these rule ids."),
    disable_rule: list[str] = typer.Option(
        [], "--disable-rule", help="Disable specific rule ids after profile resolution."
    ),
    load_rules: list[str] = typer.Option(
        [], "--load-rules", help="External rule modules exposing register(registry)."
    ),
    experimental: bool | None = typer.Option(
        None,
        "--experimental",
        help=(
            "Enable experimental rules; default: runtime.experimental_rules of the "
            "configuration, else disabled."
        ),
    ),
    fail_on: Severity = typer.Option(
        Severity.ERROR,
        "--fail-on",
        help="Exit non-zero when this severity or higher is present.",
    ),
    changed: bool = typer.Option(
        False, "--changed", help="Report only the findings on lines changed since --base."
    ),
    base: str = typer.Option("HEAD", "--base", help="Revision compared by --changed."),
    kinds: list[str] = typer.Option(
        [],
        "--kind",
        help=(
            "Source kinds collected from a directory (markdown, yaml, python, commit); default: "
            "inputs.kinds of the configuration, else markdown."
        ),
    ),
    no_exclude: bool = typer.Option(
        False, "--no-exclude", help="Collect the directories excluded by inputs.exclude_dirs."
    ),
) -> None:
    """Lint Markdown files, structured sources, or directories.

    Parameters
    ----------
    targets : list[Path]
        Files or directories to analyse, relative to the current folder.
    profile : str | None
        Profile preset, overriding ``profile.name``; the configuration decides when absent.
    config : Path | None
        Configuration file; the one that Hodegos finds below the root when absent.
    output_format : str | None
        Input value for ``output_format``.
    output : Path | None
        File receiving the report; standard output when absent.
    root : Path | None
        Root of the run, holding the configuration file; found by Hodegos when absent.
    rule : list[str]
        Input value for ``rule``.
    disable_rule : list[str]
        Input value for ``disable_rule``.
    load_rules : list[str]
        Input value for ``load_rules``.
    experimental : bool | None
        Whether to enable the experimental rules, overriding ``runtime.experimental_rules``; the
        configuration decides when absent.
    fail_on : Severity
        Input value for ``fail_on``.
    changed : bool
        Whether to report only the findings on lines changed since ``base``.
    base : str
        Revision compared by ``changed``.
    kinds : list[str]
        Source kinds collected from a directory, overriding ``inputs.kinds``.
    no_exclude : bool
        Whether to collect the directories excluded by ``inputs.exclude_dirs``.
    """

    try:
        run_root, config = discover_configuration(root, config)
        project_config = load_project_config(config)
        effective_format = output_format or project_config.reporting.format
        if effective_format == "sarif" and changed:
            raise typer.BadParameter(
                "the SARIF format reports every finding, so it cannot be combined with --changed."
            )
        registry = RuleRegistry()
        load_builtin_rules(registry)
        for module_name in (*project_config.runtime.external_rule_modules, *load_rules):
            load_external_rules(module_name, registry)

        language_registry = LanguageRegistry()
        language_pack = language_registry.get(project_config.language.code)
        resolved_profile = ProfileResolver(registry).resolve(
            project_config,
            language_pack,
            cli=CliOverrides(
                profile_name=profile,
                rule_ids=tuple(rule),
                disabled_rule_ids=tuple(disable_rule),
                reporting_format=output_format,
                enable_experimental=experimental,
            ),
        )
        embedding_backend = build_embedding_backend(project_config.runtime.embeddings)
        policy = _analysis_policy_from_config(project_config)

        runner = AnalysisRunner(
            parser=MarkdownDocumentParser(language_pack),
            annotator=SpaCyDocumentAnnotator(language_pack.parser_model),
            registry=registry,
            language_pack=language_pack,
            embedding_backend=embedding_backend,
            policy=policy,
        )
        collected_kinds = frozenset(
            SourceKind(kind) for kind in (kinds or project_config.inputs.kinds)
        )
        excluded = () if no_exclude else project_config.inputs.exclude_dirs
        collected = [
            _collect_inputs(
                target,
                collected_kinds,
                excluded,
                changed_files(target, base) if changed and target.is_dir() else None,
                frozenset(project_config.inputs.frontmatter_keys),
            )
            for target in targets
        ]
        inputs = tuple(item for found, _ in collected for item in found)
        unanalyzed = tuple(item for _, skipped in collected for item in skipped)
        if not inputs and not unanalyzed:
            if changed:
                return
            raise typer.BadParameter("No analysable files were found at the requested target.")
        if changed:
            inputs = tuple(
                (
                    dataclasses.replace(item, base_lines=replaced_lines(item.path, base))
                    if item.path is not None
                    else item
                )
                for item in inputs
            )
        batch = dataclasses.replace(runner.analyze(inputs, resolved_profile), unanalyzed=unanalyzed)
        if changed:
            batch = _restrict_to_changes(batch, base)

        if effective_format == "sarif":
            log = sarif_log(batch, registry.all(), __version__, run_root)
            if output is None:
                typer.echo(log_text(log), nl=False)
            else:
                write_log(output, log)
        elif effective_format == "json":
            _write_or_echo(_render_json(batch), output)
        elif effective_format == "compact":
            _write_or_echo(_render_compact(batch), output)
        else:
            _write_or_echo(_render_text(batch), output)

        if _has_failure(batch, fail_on):
            raise typer.Exit(code=1)
    except typer.Exit:
        raise
    except Exception as exc:  # pragma: no cover - CLI boundary guard
        typer.echo(f"error: {exc}", err=True)
        raise typer.Exit(code=2) from exc


def _print_version(value: bool) -> None:
    """Print the version and exit, before any command is required."""
    if value:
        typer.echo(__version__)
        raise typer.Exit()


@app.callback()
def main_callback(
    version: bool = typer.Option(
        False,
        "--version",
        "-v",
        is_eager=True,
        callback=_print_version,
        help="Show the package version and exit.",
    )
) -> None:
    """Root command for the Hermeneia command-line interface.

    Parameters
    ----------
    version : bool
        Whether to print the version and exit; handled by ``_print_version``.
    """
    _ = version


def _collect_inputs(
    target: Path,
    kinds: frozenset[SourceKind],
    exclude_dirs: tuple[str, ...],
    paths: tuple[Path, ...] | None = None,
    frontmatter_keys: frozenset[str] = frozenset(),
) -> tuple[tuple[AnalysisInput, ...], tuple[UnanalyzedTarget, ...]]:
    """Collect the sources of a target, each projected to Markdown when it is structured, and the
    files left unanalyzed.

    A file target is analysed whatever its kind. A directory target yields its files of the
    requested kinds, outside the excluded directories, or only the listed paths when given. A
    Markdown file also yields the values of its frontmatter keys listed in ``frontmatter_keys``,
    analysed as a structured source located in the same file. A file that cannot be read as UTF-8
    text, or a structured source that does not parse, yields an unanalyzed target instead. A
    Markdown file whose frontmatter does not parse keeps its body, and also yields an unanalyzed
    target.
    """
    if target.is_file():
        candidates: tuple[Path, ...] = (target,)
    else:
        pool = paths if paths is not None else tuple(sorted(target.rglob("*")))
        candidates = tuple(
            path
            for path in pool
            if path.is_file()
            and source_kind(path) in kinds
            and not any(part in exclude_dirs for part in path.relative_to(target).parts[:-1])
        )
    inputs: list[AnalysisInput] = []
    unanalyzed: list[UnanalyzedTarget] = []
    for path in candidates:
        kind = source_kind(path) or SourceKind.MARKDOWN
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError) as error:
            unanalyzed.append(UnanalyzedTarget(path, UNREADABLE_FILE, _one_line(error)))
            continue
        primary = project(kind, text)
        if primary.error is not None:
            unanalyzed.append(
                UnanalyzedTarget(path, UNPARSABLE_FILE, f"{kind.value}: {_one_line(primary.error)}")
            )
            continue
        projections = [(kind, primary)]
        if kind == SourceKind.MARKDOWN and frontmatter_keys:
            frontmatter = project_frontmatter(text, frontmatter_keys)
            if frontmatter.error is not None:
                unanalyzed.append(
                    UnanalyzedTarget(
                        path, UNPARSABLE_FILE, f"frontmatter: {_one_line(frontmatter.error)}"
                    )
                )
            elif frontmatter.fields:
                projections.append((SourceKind.YAML, frontmatter))
        inputs.extend(
            AnalysisInput(
                path=path,
                source=projection.markdown,
                source_kind=projected_kind,
                fields=projection.fields,
                line_map=projection.line_map,
            )
            for projected_kind, projection in projections
        )
    return tuple(inputs), tuple(unanalyzed)


def _restrict_to_changes(batch, base: str):
    """Keep the findings whose source lines intersect the lines changed since a base revision."""
    results = []
    for result in batch.results:
        path = result.report.path
        lines = changed_lines(path, base) if path is not None else None
        if lines is None:
            results.append(result)
            continue
        document = result.document
        kept = tuple(
            violation
            for violation in result.violations
            if any(
                document.source_line(line) in lines
                for line in range(violation.span.start_line, violation.span.end_line + 1)
            )
        )
        report = dataclasses.replace(result.report, violations=kept)
        results.append(dataclasses.replace(result, violations=kept, report=report))
    return dataclasses.replace(batch, results=tuple(results))


def _one_line(error: object) -> str:
    """Return the text of an error on one line, since each format gives a finding one line."""
    return " ".join(str(error).split())


def _render_compact(batch) -> str:
    """Render one line per finding, located in the source file."""
    lines: list[str] = []
    for diagnostic in batch.diagnostics:
        location = f"{diagnostic.path}: " if diagnostic.path is not None else ""
        lines.append(f"[diagnostic] {location}{diagnostic.message}")
    for target in batch.unanalyzed:
        lines.append(f"{target.path}: error {target.rule_id}: {target.message}")
    for result in batch.results:
        path_label = str(result.report.path) if result.report.path is not None else "<memory>"
        for violation in result.violations:
            document = result.document
            location = f"{document.source_line(violation.span.start_line)}"
            if document.source_kind == SourceKind.MARKDOWN:
                location += f":{violation.span.start_column}"
            lines.append(
                f"{path_label}:{location}: "
                f"{violation.severity.value} {violation.rule_id}: {violation.message}"
            )
    return "\n".join(lines)


def _render_text(batch) -> str:
    """Render text."""
    lines: list[str] = []
    for diagnostic in batch.diagnostics:
        location = f"{diagnostic.path}: " if diagnostic.path is not None else ""
        lines.append(f"[diagnostic] {location}{diagnostic.message}")
    for target in batch.unanalyzed:
        lines.append(f"{target.path}:")
        lines.append(f"  ERROR {target.rule_id}: {target.message}")
    for result in batch.results:
        path_label = str(result.report.path) if result.report.path is not None else "<memory>"
        lines.append(f"{path_label}:")
        if not result.violations:
            lines.append("  no violations")
            continue
        for violation in result.violations:
            excerpt = build_excerpt(result.document.source, violation.span)
            lines.append(
                f"  {violation.severity.value.upper()} {violation.rule_id}: {violation.message}"
            )
            for row in excerpt.lines:
                lines.append(f"    {result.document.source_line(row.line_number)}: {row.line_text}")
                lines.append(f"       {row.marker_line}")
            _append_violation_details(lines, violation)
        if result.report.scorecard is not None and "global_score" in result.report.scoring_output:
            lines.append(f"  global score: {result.report.scorecard.global_score}")
    return "\n".join(lines)


def _render_json(batch) -> str:
    """Render json."""
    payload = {
        "diagnostics": [
            {
                "code": diagnostic.code,
                "message": diagnostic.message,
                "path": str(diagnostic.path) if diagnostic.path else None,
            }
            for diagnostic in batch.diagnostics
        ],
        "unanalyzed": [
            {"message": target.message, "path": str(target.path), "rule": target.rule_id}
            for target in batch.unanalyzed
        ],
        "results": [_located(result) for result in batch.results],
    }
    return json.dumps(payload, indent=2, sort_keys=True)


def _located(result: AnalysisResult) -> dict[str, object]:
    """Return the report of a result, with every span located in the source file."""
    payload: dict[str, object] = result.report.to_dict()
    violations = payload.get("violations", [])
    for violation in violations if isinstance(violations, list) else []:
        span = violation.get("span")
        if isinstance(span, dict):
            for key in ("start_line", "end_line"):
                span[key] = result.document.source_line(span[key])
    return payload


def _write_or_echo(text: str, output: Path | None) -> None:
    """Write ``text`` to ``output``, creating its folder, or echo it when ``output`` is absent."""
    if output is None:
        typer.echo(text)
        return
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(text + "\n", encoding="utf-8")


def _has_failure(batch, threshold: Severity) -> bool:
    """Has failure."""
    ranks = {Severity.INFO: 1, Severity.WARNING: 2, Severity.ERROR: 3}
    minimum = ranks[threshold]
    # An unanalyzed file has the level error, the highest threshold, so it fails every threshold.
    if batch.unanalyzed:
        return True
    return any(
        ranks[violation.severity] >= minimum
        for result in batch.results
        for violation in result.violations
    )


def _append_violation_details(lines: list[str], violation: Violation) -> None:
    """Append violation details."""
    evidence = violation.evidence
    if evidence is not None:
        if evidence.score is not None:
            lines.append(f"    evidence.score={evidence.score:.3f}")
        if evidence.threshold is not None:
            lines.append(f"    evidence.threshold={evidence.threshold:.3f}")
        if evidence.features:
            lines.append(
                "    evidence.features="
                + json.dumps(evidence.features, sort_keys=True, ensure_ascii=False)
            )
        if evidence.upstream_limits:
            lines.append(
                "    evidence.upstream_limits="
                + json.dumps(evidence.upstream_limits, ensure_ascii=False)
            )
    if violation.confidence is not None:
        lines.append(f"    confidence={violation.confidence:.3f}")
    if violation.rationale:
        lines.append(f"    rationale={violation.rationale}")


def _analysis_policy_from_config(project_config: ProjectConfig) -> AnalysisPolicy:
    """Analysis policy from config."""
    scoring_aggregation = project_config.scoring.aggregation
    if scoring_aggregation != "hierarchical":
        raise ValueError(
            "Unsupported scoring.aggregation " f"'{scoring_aggregation}'. Expected 'hierarchical'."
        )
    scoring_output = frozenset(project_config.scoring.output)
    unknown_outputs = sorted(scoring_output - SUPPORTED_SCORING_OUTPUTS)
    if unknown_outputs:
        raise ValueError(
            "Unsupported scoring.output entries: "
            + ", ".join(unknown_outputs)
            + ". Supported values are: "
            + ", ".join(sorted(SUPPORTED_SCORING_OUTPUTS))
            + "."
        )
    try:
        suggestion_mode = SuggestionMode(project_config.suggestions.default_mode)
    except ValueError as exc:
        raise ValueError(
            "Unsupported suggestions.default_mode "
            f"'{project_config.suggestions.default_mode}'. "
            "Expected one of: template, tactic_only, none."
        ) from exc
    return AnalysisPolicy(
        scoring_aggregation=scoring_aggregation,
        scoring_output=scoring_output,
        debug_mode=project_config.runtime.debug,
        suggestions_enabled=project_config.suggestions.enabled,
        suggestion_default_mode=suggestion_mode,
    )
