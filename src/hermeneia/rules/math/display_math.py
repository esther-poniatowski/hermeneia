"""Display-math structure and lead-in checks."""

from __future__ import annotations

import re

from hermeneia.document.model import BlockKind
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

CONTENT_FREE_LEADIN_RE = re.compile(
    r"^(?:therefore|hence|then|this gives|more explicitly|equivalently|rewriting)\s*:?\s*$",
    re.IGNORECASE,
)
TRAILING_PUNCTUATION_RE = re.compile(r"[.,;:!?]\s*$")
PUNCTUATION_BEFORE_LINEBREAK_RE = re.compile(r"[.,;:!?]\s*\\\\\s*$")
LEADIN_COLON_RE = re.compile(r":\s*$")
QUOTE_PREFIX_RE = re.compile(r"^(?:\s*>)+\s?")
DELIMITER = "$$"


class DisplayMathRule(SourcePatternRule):
    """Displaymathrule."""

    metadata = RuleMetadata(
        rule_id="math.display_math",
        label="Display math must have a meaningful lead-in and no line-break punctuation",
        layer=Layer.SURFACE_STYLE,
        tractability=Tractability.CLASS_A,
        kind=RuleKind.HARD_CONSTRAINT,
        default_severity=Severity.ERROR,
        supported_languages=frozenset({"en"}),
        default_options={"require_leadin": True, "require_leadin_colon": True},
        evidence_fields=("check",),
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
        violations: list[Violation] = []
        require_leadin = bool(self.settings.options.get("require_leadin", True))
        require_leadin_colon = bool(self.settings.options.get("require_leadin_colon", True))
        # The source rule receives the body, but block spans use the original line numbers.
        first_line = lines[0].span.start_line if lines else 1
        for block in doc.iter_blocks():
            if block.kind != BlockKind.DISPLAY_MATH:
                continue
            start = block.span.start_line - first_line
            block_lines = lines[start : block.span.end_line - first_line + 1]
            inner_lines = [
                content
                for content in (_display_content(line.text) for line in block_lines)
                if content
            ]
            punctuation_issue = _display_punctuation_issue(inner_lines)
            if punctuation_issue is not None:
                violations.append(
                    Violation(
                        rule_id=self.rule_id,
                        message=(
                            "Move punctuation out of display math when it appears at line ends "
                            "or directly before LaTeX line breaks."
                        ),
                        span=block.span,
                        severity=self.settings.severity,
                        layer=self.metadata.layer,
                        evidence=RuleEvidence(features={"check": punctuation_issue}),
                        rewrite_tactics=(
                            "Move punctuation into the surrounding prose rather than "
                            "leaving it inside the $$...$$ block.",
                        ),
                    )
                )
            if require_leadin:
                leadin = _previous_nonempty_line(lines, start)
                leadin_text = "" if leadin is None else _unquoted(leadin.text)
                placement = _misplaced_leadin(leadin_text)
                if leadin is not None and placement is not None:
                    violations.append(
                        Violation(
                            rule_id=self.rule_id,
                            message=(
                                "Display math directly follows "
                                + (
                                    "another display"
                                    if placement == "follows_display"
                                    else "a heading"
                                )
                                + "; introduce it with an explanatory lead-in sentence."
                            ),
                            span=block.span,
                            severity=self.settings.severity,
                            layer=self.metadata.layer,
                            evidence=RuleEvidence(features={"check": placement}),
                            rewrite_tactics=(
                                "Name the quantity, operation, or argumentative role before the display equation.",
                            ),
                        )
                    )
                elif leadin is None or CONTENT_FREE_LEADIN_RE.search(leadin_text):
                    span = block.span if leadin is None else leadin.span
                    violations.append(
                        Violation(
                            rule_id=self.rule_id,
                            message="Display math should be introduced by a non-empty explanatory lead-in sentence.",
                            span=span,
                            severity=self.settings.severity,
                            layer=self.metadata.layer,
                            evidence=RuleEvidence(
                                features={"check": "missing_or_content_free_leadin"}
                            ),
                            rewrite_tactics=(
                                "Name the quantity, operation, or argumentative role before the display equation.",
                            ),
                        )
                    )
                elif require_leadin_colon and not LEADIN_COLON_RE.search(leadin_text):
                    violations.append(
                        Violation(
                            rule_id=self.rule_id,
                            message="Display math lead-in should end with ':' to announce the equation.",
                            span=leadin.span,
                            severity=self.settings.severity,
                            layer=self.metadata.layer,
                            evidence=RuleEvidence(features={"check": "missing_leadin_colon"}),
                            rewrite_tactics=(
                                "End the lead-in sentence with ':' before the $$...$$ block.",
                            ),
                        )
                    )
        return violations


def _previous_nonempty_line(lines, before_index: int):
    """Return the last nonempty line before the given index in the body."""
    for index in range(before_index - 1, -1, -1):
        if lines[index].text.strip():
            return lines[index]
    return None


def _unquoted(text: str) -> str:
    """Return a line without its block-quote markers, stripped.

    Examples
    --------
    >>> _unquoted("> > The bound reads:")
    'The bound reads:'
    """
    return QUOTE_PREFIX_RE.sub("", text).strip()


def _display_content(text: str) -> str:
    """Return the mathematical content of a line of a display block, without its delimiters.

    Examples
    --------
    >>> _display_content("> $$ y = 2, $$")
    'y = 2,'
    >>> _display_content("$$")
    ''
    """
    content = _unquoted(text)
    content = content.removeprefix(DELIMITER).removesuffix(DELIMITER)
    return content.strip()


def _misplaced_leadin(leadin_text: str) -> str | None:
    """Return the check failed when the line before a display is a display or a heading.

    Examples
    --------
    >>> _misplaced_leadin("$$")
    'follows_display'
    >>> _misplaced_leadin("## Bound")
    'follows_heading'
    >>> _misplaced_leadin("The bound reads:") is None
    True
    """
    if leadin_text.endswith(DELIMITER):
        return "follows_display"
    if leadin_text.startswith("#"):
        return "follows_heading"
    return None


def _display_punctuation_issue(inner_lines: list[str]) -> str | None:
    """Display punctuation issue."""
    for line in inner_lines:
        if PUNCTUATION_BEFORE_LINEBREAK_RE.search(line):
            return "punctuation_before_linebreak"
        if TRAILING_PUNCTUATION_RE.search(line):
            return "trailing_line_punctuation"
    return None


def register(registry) -> None:
    """Register.

    Parameters
    ----------
    registry : object
        Rule registry used to resolve implementations.
    """
    registry.add(DisplayMathRule)
