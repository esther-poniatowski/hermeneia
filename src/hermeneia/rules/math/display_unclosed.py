"""Unclosed display-math delimiter checks.

The display formulas come from Merismos, which reads a delimiter as Obsidian does. A delimiter that
no later delimiter closes opens a formula running to the end of its container when it opens a line,
and stays literal inside a sentence. The rule reports each formula left unclosed.
"""

from __future__ import annotations

from hermeneia.document.regions import display_formulas, is_closed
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
from hermeneia.rules.common import span_from_lines


class DisplayUnclosedRule(SourcePatternRule):
    """Displayunclosedrule."""

    metadata = RuleMetadata(
        rule_id="math.display_unclosed",
        label="Display math delimiters must be properly closed",
        layer=Layer.SURFACE_STYLE,
        tractability=Tractability.CLASS_A,
        kind=RuleKind.HARD_CONSTRAINT,
        default_severity=Severity.ERROR,
        supported_languages=frozenset({"en"}),
        evidence_fields=("opening_line",),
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
        for region in display_formulas(doc.source):
            if is_closed(region):
                continue
            open_line = by_line.get(doc.source.count("\n", 0, region.range.start) + 1)
            if open_line is None:
                continue
            violations.append(
                Violation(
                    rule_id=self.rule_id,
                    message="Display math block starts with '$$' but is never closed.",
                    span=span_from_lines(open_line),
                    severity=self.settings.severity,
                    layer=self.metadata.layer,
                    evidence=RuleEvidence(features={"opening_line": open_line.span.start_line}),
                    rewrite_tactics=(
                        "Add a closing '$$' delimiter for the opened display equation.",
                    ),
                )
            )
        return violations


def register(registry) -> None:
    """Register.

    Parameters
    ----------
    registry : object
        Rule registry used to resolve implementations.
    """
    registry.add(DisplayUnclosedRule)
