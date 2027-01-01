"""Clause-level helpers shared by the rules reading the dependency tree of a sentence.

The annotator stores, for each token, the index of its head within the same sentence, so a sentence
holds a complete dependency tree. The helpers below locate relative clauses, their relativizers and
their subjects in that tree, for the rules governing relative clauses and subjects.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Iterable, Mapping

from hermeneia.document.model import Block, BlockKind, Document, InlineKind, Sentence, Span, Token
from hermeneia.document.regions import markdown_link_texts
from hermeneia.rules.base import (
    BaseRule,
    Layer,
    RuleEvidence,
    RuleKind,
    RuleMetadata,
    Severity,
    Tractability,
    Violation,
)

#: Words introducing a relative clause.
RELATIVIZERS = frozenset({"that", "which", "who", "whom", "whose"})
#: Dependency labels of a grammatical subject.
SUBJECTS = frozenset({"nsubj", "nsubjpass", "csubj", "csubjpass"})
#: Dependency labels of an object of a verb or a preposition.
OBJECTS = frozenset({"dobj", "pobj", "obj"})
#: Modal auxiliaries stating an obligation, an ability or a possibility.
MODALS = frozenset({"must", "should", "can", "could", "may", "might", "shall", "will", "would"})
#: Blocks holding prose, as opposed to code, mathematics or containers.
PROSE_BLOCKS = frozenset(
    {
        BlockKind.PARAGRAPH,
        BlockKind.LIST_ITEM,
        BlockKind.BLOCK_QUOTE,
        BlockKind.TABLE_CELL,
        BlockKind.FOOTNOTE,
        BlockKind.ADMONITION,
    }
)


@dataclass(frozen=True)
class RelativeClause:
    """A relative clause, located by token indices within its sentence.

    Parameters
    ----------
    head : int
        Noun modified by the clause.
    verb : int
        Verb heading the clause.
    relativizer : int | None
        Word introducing the clause, absent when the clause omits it.
    subject : int | None
        Subject of the clause other than its relativizer, present in an object relative.
    """

    head: int
    verb: int
    relativizer: int | None
    subject: int | None


def prose_sentences(
    doc: Document, *, include_headings: bool = False
) -> Iterable[tuple[Block, int, Sentence]]:
    """Yield each prose sentence with its block and its position in that block."""
    kinds = PROSE_BLOCKS | {BlockKind.HEADING} if include_headings else PROSE_BLOCKS
    for block in doc.iter_blocks():
        if block.kind not in kinds:
            continue
        for position, sentence in enumerate(block.sentences):
            if sentence.tokens:
                yield block, position, sentence


def register_tokens(doc: Document) -> Iterable[tuple[list[Token], int]]:
    """Yield tokens of the author's prose, with their indices in the full dependency tree.

    A binary prompt ends in ``□ yes □ no`` or ``□ no □ yes``.
    The prompt uses a colon or question mark before the choices.

    The three register rules skip binary prompts in questionnaires.
    Outside questionnaires, the rules skip only first-person binary prompts.
    In checklists, the rules check every prompt.

    A sentence can span multiple responses. The source offset locates each token within
    the marked response or the surrounding prose. The same offset identifies titles
    inside bibliographic links of the form "Author (year). Title".
    """
    titles = _cited_titles(doc.source)
    questionnaire_level = None
    checklist_level = None
    question = False
    for block, _, sentence in prose_sentences(doc, include_headings=True):
        if block.kind == BlockKind.HEADING:
            level = int(block.metadata.get("level", 1))
            if questionnaire_level is not None and level <= questionnaire_level:
                questionnaire_level = None
            if checklist_level is not None and level <= checklist_level:
                checklist_level = None
            words = {lemma(token) for token in sentence.tokens}
            if "questionnaire" in words:
                questionnaire_level = level
                checklist_level = None
            elif "checklist" in words:
                checklist_level = level
        if block.kind == BlockKind.HEADING or "□" not in sentence.source_text:
            question = sentence.source_text.rstrip().endswith("?")
        responses = question or (questionnaire_level is not None and checklist_level is None)
        if checklist_level is None and _binary_response(sentence, responses):
            continue
        for index, token in enumerate(sentence.tokens):
            if in_inline_code(sentence, token) or in_quotation(sentence, token):
                continue
            if any(start <= token.source_span.start < end for start, end in titles):
                continue
            if responses and _response_token(doc, block, token):
                continue
            yield sentence.tokens, index


def _binary_response(sentence: Sentence, in_questionnaire: bool) -> bool:
    """Identify a statement that the respondent can affirm or deny on the same line."""
    choices = re.search(
        r"[:?]\s*□\s*(yes|no)\s*□\s*(yes|no)\s*$",
        sentence.source_text,
        re.IGNORECASE,
    )
    if choices is None or choices[1].lower() == choices[2].lower():
        return False
    return in_questionnaire or any(lemma(token) in {"i", "we"} for token in sentence.tokens)


def _cited_titles(source: str) -> list[tuple[int, int]]:
    """Locate titles following an author and a parenthesized year inside a link label."""
    titles = []
    for region in markdown_link_texts(source):
        start, end = region.range.start, region.range.end
        label = source[start:end]
        match = re.match(r"[^\W\d_][^()\n]*\s+\(\d{4}[a-z]?\)\.\s+(?=\S)", label)
        if match:
            titles.append((start + match.end(), end))
    return titles


def _response_token(doc: Document, block: Block, token: Token) -> bool:
    """Locate a response marker on the token's source line within its block."""
    offset = token.source_span.start
    start = max(block.span.start, doc.source.rfind("\n", 0, offset) + 1)
    prefix = doc.source[start:offset]
    if block.kind == BlockKind.TABLE_CELL:
        prefix = prefix.rsplit("|", 1)[-1]
    return bool(re.match(r"\s*(?:[-*+]\s+|#{1,6}\s+)?□", prefix))


def in_inline_code(sentence: Sentence, token: Token) -> bool:
    """Whether a token lies inside an inline code span.

    A code span quotes material and states no claim. A paragraph masks its code spans as inline
    nodes, whereas a table cell keeps their backticks in its text, so a token preceded by an odd
    number of backticks lies inside a span.
    """
    if any(
        node.kind == InlineKind.INLINE_CODE and node.span.overlaps(token.source_span)
        for node in sentence.inline_nodes
    ):
        return True
    return sentence.projection.text[: token.projection_start].count("`") % 2 == 1


#: Straight and typographic double quotes. Each mark opens or closes a quoted passage.
QUOTATION_MARKS = ('"', "\u201c", "\u201d")


def in_quotation(sentence: Sentence, token: Token) -> bool:
    """Whether a token lies between double quotes.

    A quoted word is cited, not used, as in the example 'avoid "good"' of a rule. An odd number of
    quotes before the token places the token inside a quoted passage.
    """
    before = sentence.projection.text[: token.projection_start]
    return sum(before.count(mark) for mark in QUOTATION_MARKS) % 2 == 1


def children(tokens: list[Token], index: int) -> list[int]:
    """Return the indices of the tokens whose head is the token at ``index``."""
    return [
        position
        for position, token in enumerate(tokens)
        if token.head_idx == index and position != index
    ]


def root(tokens: list[Token]) -> int | None:
    """Return the index of the root of a sentence.

    The annotator may record the root as its own head instead of leaving its head empty, so both
    forms are read as the root.
    """
    return next(
        (
            i
            for i, token in enumerate(tokens)
            if token.dep == "ROOT" or token.head_idx is None or token.head_idx == i
        ),
        None,
    )


def first_word(tokens: list[Token]) -> int | None:
    """Return the index of the first alphabetic token of a sentence."""
    return next((i for i, token in enumerate(tokens) if token.text[:1].isalpha()), None)


def lemma(token: Token) -> str:
    """Return the lowercase lemma of a token, or its text when no lemma is known."""
    return (token.lemma or token.text).lower()


def relative_clauses(tokens: list[Token]) -> list[RelativeClause]:
    """Locate the relative clauses of a sentence.

    A clause is a verb labelled ``relcl`` whose head precedes it. Its relativizer is a relative
    word standing between the head and the verb, and its subject is a subject of the verb other than
    that relativizer.
    """
    clauses: list[RelativeClause] = []
    for verb, token in enumerate(tokens):
        if token.dep != "relcl" or token.head_idx is None or token.head_idx >= verb:
            continue
        head = token.head_idx
        between = range(head + 1, verb)
        relativizer = next(
            (
                i
                for i in between
                if lemma(tokens[i]) in RELATIVIZERS or tokens[i].text.lower() in RELATIVIZERS
            ),
            None,
        )
        subject = next(
            (
                i
                for i in children(tokens, verb)
                if tokens[i].dep in SUBJECTS and i != relativizer and head < i < verb
            ),
            None,
        )
        clauses.append(RelativeClause(head, verb, relativizer, subject))
    return clauses


def token_span(tokens: list[Token], start: int, end: int) -> Span:
    """Return the source span running from the token at ``start`` to the token at ``end``."""
    first, last = tokens[start].source_span, tokens[end].source_span
    return Span(
        start=first.start,
        end=last.end,
        start_line=first.start_line,
        start_column=first.start_column,
        end_line=last.end_line,
        end_column=last.end_column,
    )


def finding(
    rule: BaseRule,
    span: Span,
    message: str,
    check: str,
    tactic: str,
    confidence: float = 0.75,
    features: Mapping[str, object] | None = None,
) -> Violation:
    """Build a violation of a rule, with the check that fired and one rewrite tactic.

    ``features`` adds evidence, such as the matched term, to the name of the check.
    """
    return Violation(
        rule_id=rule.rule_id,
        message=message,
        span=span,
        severity=rule.settings.severity,
        layer=rule.metadata.layer,
        evidence=RuleEvidence(features={"check": check, **(features or {})}),
        confidence=confidence,
        rewrite_tactics=(tactic,),
    )


def clause_metadata(
    rule_id: str,
    label: str,
    severity: Severity = Severity.WARNING,
    layer: Layer = Layer.SURFACE_STYLE,
    options: Mapping[str, object] | None = None,
) -> RuleMetadata:
    """Return the metadata of a clause-level rule, a soft heuristic reading the dependency tree."""
    return RuleMetadata(
        rule_id=rule_id,
        label=label,
        layer=layer,
        tractability=Tractability.CLASS_B,
        kind=RuleKind.SOFT_HEURISTIC,
        default_severity=severity,
        supported_languages=frozenset({"en"}),
        default_options=options or {},
        evidence_fields=("check",),
    )
