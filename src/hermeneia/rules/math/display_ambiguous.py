"""Ambiguous display-math delimiter checks.

The delimiters are those of the display formulas located by Merismos: the opening of each formula,
and the closing of each closed formula. A line holding three delimiters or more joins two formulas.
A delimiter inside a sentence that no later delimiter closes stays literal, so it is not counted.
"""

from __future__ import annotations

from collections import Counter

from hermeneia.document.regions import display_delimiters, display_formulas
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


class DisplayAmbiguousRule(SourcePatternRule):
    """Displayambiguousrule."""

    metadata = RuleMetadata(
        rule_id="math.display_ambiguous",
        label="Avoid ambiguous multiple display delimiters on one line",
        layer=Layer.SURFACE_STYLE,
        tractability=Tractability.CLASS_A,
        kind=RuleKind.HARD_CONSTRAINT,
        default_severity=Severity.ERROR,
        supported_languages=frozenset({"en"}),
        evidence_fields=("delimiter_count",),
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
        delimiters_by_line = Counter(
            doc.source.count("\n", 0, offset) + 1
            for region in display_formulas(doc.source)
            for offset in display_delimiters(region)
        )
        for line in lines:
            delimiter_count = delimiters_by_line.get(line.span.start_line, 0)
            if delimiter_count < 3:
                continue
            violations.append(
                Violation(
                    rule_id=self.rule_id,
                    message=(
                        "Display math delimiters are ambiguous on this line; "
                        "split the expression into one explicit $$...$$ block."
                    ),
                    span=span_from_lines(line),
                    severity=self.settings.severity,
                    layer=self.metadata.layer,
                    evidence=RuleEvidence(features={"delimiter_count": delimiter_count}),
                    rewrite_tactics=(
                        "Use one opening '$$' and one closing '$$' for each display equation.",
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
    registry.add(DisplayAmbiguousRule)
