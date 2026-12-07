"""See-link scaffolding checks.

The links come from Merismos: a Markdown link or a wikilink, an embed left out. The rule reports
the word "see", with an optional colon, ending the text of a line before a link.
"""

from __future__ import annotations

import re

from hermeneia.document.model import Span
from hermeneia.document.regions import source_links
from hermeneia.rules.base import (
    Layer,
    RuleEvidence,
    RuleKind,
    RuleMetadata,
    Severity,
    SourcePatternRule,
    Tractability,
    Violation,
)
from hermeneia.rules.common import line_text_outside_excluded

SEE_LEAD_RE = re.compile(r"\bsee\b\s*:?\s*$", re.IGNORECASE)


class SeeLinkRule(SourcePatternRule):
    """Seelinkrule."""

    metadata = RuleMetadata(
        rule_id="reference.see_link",
        label="Avoid 'See [link]' scaffolding",
        layer=Layer.SURFACE_STYLE,
        tractability=Tractability.CLASS_A,
        kind=RuleKind.SOFT_HEURISTIC,
        default_severity=Severity.INFO,
        supported_languages=frozenset({"en"}),
        evidence_fields=("phrase",),
    )

    def check_source(self, lines, doc, ctx):
        """Check source.

        Parameters
        ----------
        lines : object
            Source lines involved in this computation.
        doc : object
            Document instance to inspect.
        ctx : object
            Rule evaluation context.

        Returns
        -------
        object
            Resulting value produced by this call.
        """
        _ = ctx
        violations: list[Violation] = []
        by_line = {line.span.start_line: line for line in lines}
        for link in source_links(doc.source):
            line = by_line.get(doc.source.count("\n", 0, link.range.start) + 1)
            if line is None or any(
                kind.value in {"code_block", "display_math"} for kind in line.container_kinds
            ):
                continue
            column = link.range.start - line.span.start
            match = SEE_LEAD_RE.search(line_text_outside_excluded(line)[:column])
            if match is None:
                continue
            phrase = line.text[match.start() : column + 1]
            violations.append(
                Violation(
                    rule_id=self.rule_id,
                    message=(
                        "Avoid 'See [link]' scaffolding; integrate the reference into the "
                        "sentence with descriptive anchor text."
                    ),
                    span=_match_span(line, match.start(), column + 1),
                    severity=self.settings.severity,
                    layer=self.metadata.layer,
                    evidence=RuleEvidence(features={"phrase": phrase.lower()}),
                    rewrite_tactics=(
                        "Name the referenced object directly and keep the link as part of the clause.",
                    ),
                )
            )
        return violations


def _match_span(line, start: int, end: int) -> Span:
    """Match span."""
    return Span(
        start=line.span.start + start,
        end=line.span.start + end,
        start_line=line.span.start_line,
        start_column=line.span.start_column + start,
        end_line=line.span.start_line,
        end_column=line.span.start_column + end,
    )


def register(registry) -> None:
    """Register.

    Parameters
    ----------
    registry : object
        Rule registry used to resolve implementations.
    """
    registry.add(SeeLinkRule)
