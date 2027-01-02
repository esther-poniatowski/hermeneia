"""Vague rhetorical opener checks."""

from __future__ import annotations

import re

from hermeneia.document.model import BlockKind, Sentence
from hermeneia.rules.base import (
    HeuristicSemanticRule,
    Layer,
    RuleEvidence,
    RuleKind,
    RuleMetadata,
    Severity,
    Tractability,
    Violation,
)
from hermeneia.rules.judged_text import PREVIOUS_SENTENCE_FEATURE
from hermeneia.rules.patterns import compile_inline_phrase_regex

_LEADING_PUNCTUATION_RE = re.compile(r'^[\s"\'`([{]+')
_CONTEXTUAL_OPENERS = frozenset({"in this context", "in this regard"})


class VagueRhetoricalOpenerRule(HeuristicSemanticRule):
    """Flag empty openers and check contextual phrases.

    The rule checks the preceding sentence for words such as "assume" or "if".
    For example, the rule asks whether "In this context" refers to a premise.
    """

    metadata = RuleMetadata(
        rule_id="paragraph.vague_rhetorical_opener",
        label="Avoid vague rhetorical openers that delay the claim",
        layer=Layer.PARAGRAPH_RHETORIC,
        tractability=Tractability.CLASS_H,
        kind=RuleKind.RHETORICAL_EXPECTATION,
        default_severity=Severity.INFO,
        supported_languages=frozenset({"en"}),
        evidence_fields=("opener", PREVIOUS_SENTENCE_FEATURE, "condition_marker"),
        experimental=True,
    )

    def check(self, doc, ctx):
        """Check.

        Parameters
        ----------
        doc : object
            Document instance to inspect.
        ctx : object
            Rule evaluation context.

        Returns
        -------
        object
            Resulting value produced by this call.
        """
        patterns = _resolve_patterns(
            base=tuple(ctx.language_pack.lexicons.vague_rhetorical_openers),
            extra=self.settings.extra_patterns,
            silenced=self.settings.silenced_patterns,
        )
        if not patterns:
            return []
        lexicons = ctx.language_pack.lexicons
        conditions = compile_inline_phrase_regex(
            lexicons.inline_case_condition_markers
            + lexicons.assumption_markers
            + (
                "provided that",
                "given that",
                "under the assumption",
                "assumes",
                "assumed",
                "supposes",
                "imposes",
            )
        )
        violations: list[Violation] = []
        previous: Sentence | None = None
        for block in doc.iter_blocks():
            if block.kind != BlockKind.PARAGRAPH:
                previous = None
            for sentence in block.sentences:
                opener = _matched_opener(sentence.projection.text, patterns)
                if opener is not None:
                    condition = None
                    if opener in _CONTEXTUAL_OPENERS and previous is not None:
                        condition = _condition_marker(previous, conditions)
                    violations.append(_finding(self, sentence, opener, previous, condition))
                previous = sentence if block.kind == BlockKind.PARAGRAPH else None
        return violations


def _condition_marker(sentence: Sentence, conditions: re.Pattern[str]) -> str | None:
    """Locate a condition with content beyond its introductory marker."""
    text = sentence.projection.text
    match = conditions.search(text)
    if match is None or not re.search(r"\w", text[match.end() :]):
        return None
    return match.group().lower()


def _finding(
    rule: VagueRhetoricalOpenerRule,
    sentence: Sentence,
    opener: str,
    previous: Sentence | None,
    condition: str | None,
) -> Violation:
    """Distinguish a possible reference from an opener with no detected antecedent."""
    features = {"opener": opener}
    if previous is not None and condition is not None:
        features[PREVIOUS_SENTENCE_FEATURE] = previous.id
        features["condition_marker"] = condition
        message = f"Does '{opener}' refer to the condition in the preceding sentence?"
        rationale = "The preceding sentence introduces a condition that the opener may recall."
        tactic = "Name the condition if the claim depends on it. Otherwise omit the opener."
        confidence = 0.5
    else:
        message = (
            f"Sentence opens with vague rhetorical scaffolding ('{opener}'). "
            "State the claim directly."
        )
        rationale = "The opener matches a phrase that can delay the claim."
        tactic = "Replace the opener with the concrete claim, operation, or result."
        confidence = 0.84
    return Violation(
        rule_id=rule.rule_id,
        message=message,
        span=sentence.span,
        severity=rule.settings.severity,
        layer=rule.metadata.layer,
        evidence=RuleEvidence(features=features),
        confidence=confidence,
        rationale=rationale,
        rewrite_tactics=(tactic,),
    )


def _resolve_patterns(
    base: tuple[str, ...],
    extra: tuple[str, ...],
    silenced: tuple[str, ...],
) -> tuple[str, ...]:
    """Resolve patterns."""
    silenced_set = {item.strip().lower() for item in silenced}
    combined = tuple(base) + tuple(extra)
    normalized: list[str] = []
    seen: set[str] = set()
    for item in combined:
        value = item.strip().lower()
        if not value or value in silenced_set or value in seen:
            continue
        seen.add(value)
        normalized.append(value)
    return tuple(normalized)


def _matched_opener(text: str, patterns: tuple[str, ...]) -> str | None:
    """Matched opener."""
    probe = _LEADING_PUNCTUATION_RE.sub("", text).lower()
    for pattern in patterns:
        if probe.startswith(pattern) and _token_boundary_after_pattern(probe, pattern):
            return pattern
    return None


def _token_boundary_after_pattern(text: str, pattern: str) -> bool:
    """Token boundary after pattern."""
    end = len(pattern)
    if end >= len(text):
        return True
    next_char = text[end]
    return not next_char.isalpha()


def register(registry) -> None:
    """Register.

    Parameters
    ----------
    registry : object
        Rule registry used to resolve implementations.
    """
    registry.add(VagueRhetoricalOpenerRule)
