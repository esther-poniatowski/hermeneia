"""Check where the prose interprets a display or a sequence of displays."""

from __future__ import annotations

from collections.abc import Iterator
from dataclasses import replace
import re
from typing import Literal

from pydantic import BaseModel, ConfigDict, StrictBool

from hermeneia.document.model import Block, BlockKind, Document, Sentence, Span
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
from hermeneia.rules.common import matched_sentence_markers, sentence_word_count
from hermeneia.rules.patterns import compile_inline_phrase_regex

DISPLAY_OPERATOR_RE = re.compile(r"(?:=|\\frac|\\sum|\\int|\\to|\\Rightarrow|[+\-*/^])")
CONTENT_FREE_FOLLOWUP_RE = re.compile(
    r"^\s*(?:it|this|that)?\s*(?:follows|holds)\.?\s*$",
    re.IGNORECASE,
)
DEMONSTRATIVE_PREDICATE_RE = re.compile(
    r"^\s*(?:this|these)\s+"
    r"(?:is|are|was|were|can|could|may|might|must|should|would|will|"
    r"follows|follow|gives|give|shows|show|implies|imply|yields|yield|"
    r"means|mean|holds|hold|states|state|demonstrates|demonstrate|proves|prove)\b",
    re.IGNORECASE,
)
IT_THEY_OPENING_RE = re.compile(r"^\s*(?:it|they)\b", re.IGNORECASE)


class _DisplayInterpretationOptions(BaseModel):
    """Validate the position of the prose and the unit of the check."""

    model_config = ConfigDict(extra="forbid")

    min_display_chars: int = 12
    placement: Literal["after", "before", "either"] = "after"
    group_consecutive: StrictBool = False


class DisplayFollowupInterpretationRule(HeuristicSemanticRule):
    """Check the prose adjacent to a nontrivial display.

    By default, the rule reads the first sentence after the display.
    The option ``placement`` takes the value ``after``, ``before`` or ``either``.
    The value ``before`` selects the last sentence before the display.
    The value ``either`` accepts either sentence.

    By default, the rule checks each display separately.
    The rule checks adjacent displays together with ``group_consecutive: true``.
    """

    options_model = _DisplayInterpretationOptions

    metadata = RuleMetadata(
        rule_id="math.display_followup_interpretation",
        label="Check interpretive prose beside displays",
        layer=Layer.LOCAL_DISCOURSE,
        tractability=Tractability.CLASS_H,
        kind=RuleKind.RHETORICAL_EXPECTATION,
        default_severity=Severity.INFO,
        supported_languages=frozenset({"en"}),
        default_options=_DisplayInterpretationOptions().model_dump(),
        evidence_fields=("issue", "placement"),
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
        min_display_chars = self.settings.int_option("min_display_chars", 12)
        placement = str(self.settings.options.get("placement", "after"))
        grouped = self.settings.bool_option("group_consecutive", False)
        interpretation_markers = tuple(ctx.language_pack.lexicons.formula_interpretation_markers)
        weak_transition_markers = frozenset(
            marker.lower() for marker in ctx.language_pack.lexicons.transition_connectors
        )
        interpretive_noun_pattern = compile_inline_phrase_regex(
            tuple(ctx.language_pack.lexicons.display_interpretive_nouns)
        )
        blocks = list(doc.iter_blocks())
        violations: list[Violation] = []
        for start, end in _display_groups(blocks, grouped):
            if not any(
                _is_nontrivial_display(_display_text(doc, blocks[i]), min_display_chars)
                for i in range(start, end + 1)
            ):
                continue
            before = (
                _adjacent_sentence(blocks, start - 1, before=True) if placement != "after" else None
            )
            after = (
                _adjacent_sentence(blocks, end + 1, before=False) if placement != "before" else None
            )
            candidates = [sentence for sentence in (before, after) if sentence is not None]
            if any(
                _is_interpretive_sentence(
                    sentence,
                    interpretation_markers,
                    weak_transition_markers,
                    interpretive_noun_pattern,
                )
                for sentence in candidates
            ):
                continue
            if after is not None and _is_bare_pronoun_followup(after):
                # reference.bare_pronoun_opening handles this case explicitly.
                continue
            span = (
                candidates[0].span
                if len(candidates) == 1
                else _group_span(blocks[start], blocks[end])
            )
            violations.append(_build_violation(self, span, placement, bool(candidates)))
        return violations


def _display_groups(blocks: list[Block], grouped: bool) -> Iterator[tuple[int, int]]:
    """Yield inclusive display ranges without crossing a prose or structural boundary."""
    index = 0
    while index < len(blocks):
        if blocks[index].kind == BlockKind.DISPLAY_MATH:
            start = index
            while (
                grouped
                and index + 1 < len(blocks)
                and blocks[index + 1].kind == BlockKind.DISPLAY_MATH
            ):
                index += 1
            yield start, index
        index += 1


def _group_span(first: Block, last: Block) -> Span:
    """Locate the full display range when a single sentence cannot identify the issue."""
    return replace(
        first.span,
        end=last.span.end,
        end_line=last.span.end_line,
        end_column=last.span.end_column,
    )


def _build_violation(
    rule: DisplayFollowupInterpretationRule, span: Span, placement: str, has_sentence: bool
) -> Violation:
    """Describe the required position and retain the original follow-up issue names."""
    position = {
        "after": "after the display",
        "before": "before the display",
        "either": "on either side of the display",
    }[placement]
    target = {"after": "followup", "before": "lead_in", "either": "adjacent"}[placement]
    issue = f"missing_interpretive_{target}" if has_sentence else f"missing_{target}_sentence"
    return Violation(
        rule_id=rule.rule_id,
        message=f"Explain the formula's role or consequence {position}.",
        span=span,
        severity=rule.settings.severity,
        layer=rule.metadata.layer,
        evidence=RuleEvidence(
            features={"issue": issue, "placement": placement},
            score=0.0 if has_sentence else None,
            threshold=1.0 if has_sentence else None,
        ),
        confidence=0.64,
        rationale="Local lexical cues can miss an implicit interpretation.",
        rewrite_tactics=(f"Place the sentence {position}. Name the consequence for the argument.",),
    )


def _display_text(doc: Document, block: Block) -> str:
    """Read the formula without its display delimiters."""
    lines = doc.source_lines[block.span.start_line - 1 : block.span.end_line]
    inner = [line.text.strip() for line in lines if line.text.strip() and line.text.strip() != "$$"]
    return " ".join(inner)


def _is_nontrivial_display(text: str, min_chars: int) -> bool:
    """Apply the length and operator tests to one display."""
    compact = text.strip()
    if len(compact) < min_chars:
        return False
    return DISPLAY_OPERATOR_RE.search(compact) is not None


def _adjacent_sentence(blocks: list[Block], index: int, *, before: bool) -> Sentence | None:
    """Read the nearest sentence of the adjacent prose block, if present."""
    if not 0 <= index < len(blocks):
        return None
    block = blocks[index]
    if block.kind not in {BlockKind.PARAGRAPH, BlockKind.BLOCK_QUOTE, BlockKind.LIST_ITEM}:
        return None
    if not block.sentences:
        return None
    return block.sentences[-1 if before else 0]


def _is_interpretive_sentence(
    sentence: Sentence,
    interpretation_markers: tuple[str, ...],
    weak_transition_markers: frozenset[str],
    interpretive_noun_pattern: re.Pattern[str],
) -> bool:
    """Require a substantive cue on either side of the display."""
    lowered = sentence.projection.text.lower().strip()
    if not lowered or CONTENT_FREE_FOLLOWUP_RE.fullmatch(lowered):
        return False
    matched = tuple(
        marker.lower() for marker in matched_sentence_markers(sentence, interpretation_markers)
    )
    if not matched:
        return False
    if all(marker in weak_transition_markers for marker in matched):
        if sentence_word_count(sentence) <= 6:
            return False
        if interpretive_noun_pattern.search(lowered) is None:
            return False
    return True


def _is_bare_pronoun_followup(sentence: Sentence) -> bool:
    """Leave a bare pronoun after the display to the reference rule."""
    lowered = sentence.projection.text.lower().strip()
    return bool(
        lowered and (IT_THEY_OPENING_RE.match(lowered) or DEMONSTRATIVE_PREDICATE_RE.match(lowered))
    )


def register(registry) -> None:
    """Register.

    Parameters
    ----------
    registry : object
        Rule registry used to resolve implementations.
    """
    registry.add(DisplayFollowupInterpretationRule)
