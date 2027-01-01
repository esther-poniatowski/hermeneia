"""Write analysis results as a log of the findings profile of Elenchos, a subset of SARIF 2.1.0.

The package ``elenchos_profile`` writes the log; this module converts the results of a batch into
its records. The tool ``hermeneia`` lists every registered rule. Each finding names its rule, its
level and its message, the analysed file as the resource ``path:<file>`` relative to the root, and
the region of the violation. The gate builds the identity of each result from the tool, the rule,
the resource and the discriminator, and writes the suppressions; a producer writes neither.

A violation has no locus that survives edits, so the locus is empty and the discriminator holds
the text that the rule judged, as `hermeneia.rules.judged_text` states it.

A file that could not be read or parsed yields one result of the rule ``target/<reason>``, at level
``error``, as ``hermeneia.engine.targets`` states, and the run stays complete. Every operational
diagnostic of the batch, such as a rule that failed, means that some rule was not evaluated on some
file by a failure of Hermeneia. The run is then incomplete, with one reason per diagnostic, and
keeps the results detected.
"""

from __future__ import annotations

from collections.abc import Iterable, Sequence
from pathlib import Path
from typing import Any, Literal

import elenchos_profile as profile

from hermeneia.document.model import Document, SourceKind, Span
from hermeneia.engine.registry import RuleRegistration
from hermeneia.engine.runner import BatchAnalysisResult, OperationalDiagnostic
from hermeneia.engine.targets import REASONS, TARGET_NAMESPACE
from hermeneia.rules.base import Severity, Violation
from hermeneia.rules.judged_text import judged_text

TOOL_NAME = "hermeneia"

LEVELS: dict[Severity, Literal["error", "warning", "note"]] = {
    Severity.ERROR: "error",
    Severity.WARNING: "warning",
    Severity.INFO: "note",
}
"""SARIF has no level ``info``; the profile maps it to ``note``."""


def relative_path(path: Path, root: Path) -> str:
    """Return the POSIX path of ``path`` relative to ``root``; raise when it lies outside."""
    resolved = path.resolve()
    if not resolved.is_relative_to(root.resolve()):
        raise ValueError(f"{path} lies outside the root {root}")
    return resolved.relative_to(root.resolve()).as_posix()


def region(document: Document, span: Span) -> profile.Region:
    """Return the region of ``span``, its lines located in the source file.

    The columns of a structured source count positions in its Markdown projection, not in the
    file, so its region holds lines only.
    """
    markdown = document.source_kind == SourceKind.MARKDOWN
    return profile.Region(
        start_line=document.source_line(span.start_line),
        start_column=span.start_column if markdown else None,
        end_line=document.source_line(span.end_line),
        end_column=span.end_column if markdown else None,
    )


def _properties(violation: Violation) -> dict[str, Any]:
    """Return the payload of Hermeneia for a result, each name prefixed by the tool name."""
    properties: dict[str, Any] = {"hermeneia/layer": violation.layer.value}
    if violation.confidence is not None:
        properties["hermeneia/confidence"] = violation.confidence
    if violation.rationale:
        properties["hermeneia/rationale"] = violation.rationale
    if violation.rewrite_tactics:
        properties["hermeneia/rewrite_tactics"] = list(violation.rewrite_tactics)
    evidence = violation.evidence
    if evidence is not None:
        properties["hermeneia/evidence"] = {
            "score": evidence.score,
            "threshold": evidence.threshold,
            "features": dict(evidence.features),
        }
    return properties


def _finding(document: Document, violation: Violation, relative: str) -> profile.Finding:
    """Return the finding of ``violation``, found in the file at ``relative``."""
    return profile.Finding(
        rule_id=violation.rule_id,
        message=violation.message,
        resource=f"path:{relative}",
        region=region(document, violation.span),
        level=LEVELS[violation.severity],
        discriminator=judged_text(document, violation),
        properties=_properties(violation),
    )


def _reason(diagnostic: OperationalDiagnostic, root: Path) -> str:
    """Return the reason for which ``diagnostic`` left a rule unevaluated."""
    location = ""
    if diagnostic.path is not None:
        location = f"{relative_path(diagnostic.path, root)}: "
    return f"{location}{diagnostic.code}: {diagnostic.message}"


def _outcome(
    diagnostics: Sequence[OperationalDiagnostic], root: Path
) -> profile.Complete | profile.Incomplete:
    """Return the outcome of the run, incomplete when any operational diagnostic arose."""
    if not diagnostics:
        return profile.Complete()
    return profile.Incomplete([_reason(item, root) for item in diagnostics])


def sarif_log(
    batch: BatchAnalysisResult,
    rules: Iterable[RuleRegistration],
    version: str,
    root: Path,
) -> dict[str, Any]:
    """Return the log of one run of Hermeneia of ``version``, with paths relative to ``root``.

    ``rules`` lists every rule that the run can emit, whether or not the profile activates it.
    Every result of ``batch`` must come from a file under ``root``.
    """
    findings: list[profile.Finding] = []
    diagnostics = [*batch.diagnostics]
    for analysis in batch.results:
        diagnostics.extend(analysis.diagnostics)
        if analysis.report.path is None:
            raise ValueError("a findings log requires every analysed source to be a file")
        relative = relative_path(analysis.report.path, root)
        findings.extend(
            _finding(analysis.document, violation, relative) for violation in analysis.violations
        )
    findings.extend(
        profile.Finding(
            rule_id=target.rule_id,
            message=target.message,
            resource=f"path:{relative_path(target.path, root)}",
            level="error",
        )
        for target in batch.unanalyzed
    )
    tool = profile.Tool(
        TOOL_NAME,
        version,
        [
            *(
                profile.Rule(
                    registration.metadata.rule_id,
                    registration.metadata.label,
                    LEVELS[registration.metadata.default_severity],
                )
                for registration in sorted(rules, key=lambda item: item.metadata.rule_id)
            ),
            *(
                profile.Rule(f"{TARGET_NAMESPACE}/{reason}", description, "error")
                for reason, description in sorted(REASONS.items())
            ),
        ],
    )
    return profile.build_log(tool, findings, _outcome(diagnostics, root))
