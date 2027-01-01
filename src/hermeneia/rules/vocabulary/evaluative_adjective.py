"""Rule reporting an adjective or adverb that grades an object against no stated criterion."""

from __future__ import annotations

from dataclasses import replace

from hermeneia.rules.base import AnnotatedRule
from hermeneia.rules.clauses import (
    children,
    clause_metadata,
    finding,
    lemma,
    register_tokens,
    token_span,
)
from hermeneia.rules.common import selected_terms

#: Tags for adjectives and adverbs.
GRADING_TAGS = frozenset({"ADJ", "ADV"})


class EvaluativeAdjectiveRule(AnnotatedRule):
    """Report adjectives and adverbs that grade an object without a criterion.

    A comparative can identify its standard with "than". A verb in the list
    ``comparison-verbs`` can also give the standard as its direct object.
    For example, "matches the data better" specifies the target.

    The rule exempts spatial modifiers such as "upper-right" and "right beside the title".
    The rule also exempts "right" before a time marker, as in "right after the test".

    The option ``exempt_phrases`` selects technical pairs such as "simple eigenvalue".
    Quoted text, marked questionnaire responses and inline code are exempt.

    The option ``terms`` selects words from three lists:

    - ``quality-judgments``;
    - ``ease-judgments``;
    - ``appeal-judgments``.
    """

    term_list_options = ("terms", "exempt_phrases")

    metadata = replace(
        clause_metadata(
            "vocabulary.evaluative_adjective",
            "Replace an evaluative adjective with the criterion or the measured property",
            options={
                "terms": {
                    "lists": ("quality-judgments", "ease-judgments", "appeal-judgments"),
                    "add": (),
                    "remove": (),
                },
                "exempt_phrases": {
                    "lists": ("math-phrases", "software-phrases", "position-phrases"),
                    "add": (),
                    "remove": (),
                },
            },
        ),
        evidence_fields=("check", "term"),
    )

    def check(self, doc, ctx):
        """Report each evaluative word of the prose sentences.

        Parameters
        ----------
        doc : Document
            Document to inspect.
        ctx : RuleContext
            Rule evaluation context.

        Returns
        -------
        list[Violation]
            One finding per evaluative word.
        """
        terms = selected_terms(ctx, self.settings, "terms")
        technical = selected_terms(ctx, self.settings, "exempt_phrases")
        lists = ctx.language_pack.lexicons.term_lists
        comparatives = lists.get("comparative-judgments", frozenset())
        degrees = comparatives | lists.get("superlative-judgments", frozenset())
        relations = lists.get("comparison-verbs", frozenset())
        violations = []
        for tokens, index in register_tokens(doc):
            token = tokens[index]
            if (token.pos or "").upper() not in GRADING_TAGS:
                continue
            term = token.text.lower()
            if term not in terms and lemma(token) not in terms:
                continue
            if term in comparatives and _has_complement(tokens, index):
                continue
            if term in degrees and _has_target(tokens, index, relations):
                continue
            if _position_or_time(tokens, index, lists) or _technical(tokens, index, technical):
                continue
            violations.append(
                finding(
                    self,
                    token_span(tokens, index, index),
                    f"'{token.text}' judges the object against no stated criterion: name the "
                    "criterion, or the property and the value that the object reaches.",
                    "evaluative_term",
                    "State the criterion and the measured value, or remove the judgment.",
                    confidence=0.6,
                    features={"term": term},
                )
            )
        return violations


def _position_or_time(tokens, index: int, lists) -> bool:
    """Recognize a direction or an adverb that locates an event in space or time."""
    if tokens[index].text.lower() not in lists.get("directions", ()):
        return False
    if index >= 2 and tokens[index - 1].text == "-":
        return lemma(tokens[index - 2]) in lists.get("direction-prefixes", ())
    if tokens[index].pos != "ADV" or index + 1 >= len(tokens):
        return False
    marker = lemma(tokens[index + 1])
    if marker in lists.get("spatial-prepositions", ()):
        return True
    return tokens[index].text.lower() == "right" and marker in lists.get("temporal-markers", ())


def _technical(tokens, index: int, phrases: frozenset[str]) -> bool:
    """Match the head lemma or the written compound when the parser misreads its lemma."""
    token = tokens[index]
    term = token.text.lower()
    if index + 2 < len(tokens) and tokens[index + 1].text == "-":
        part = tokens[index + 2]
        return f"{term} {part.text.lower()}" in phrases or f"{term} {lemma(part)}" in phrases
    head = token.head_idx
    return (
        head is not None
        and tokens[head].pos != "VERB"
        and f"{term} {lemma(tokens[head])}" in phrases
    )


def _has_complement(tokens, index: int) -> bool:
    """Find a complement of the grade, including an elliptical clause headed by "did"."""
    for child in children(tokens, index):
        if lemma(tokens[child]) == "than" and children(tokens, child):
            return True
        if tokens[child].dep == "advcl" and any(
            lemma(tokens[i]) == "than" for i in children(tokens, child)
        ):
            return True
    return False


def _has_target(tokens, index: int, relations: frozenset[str]) -> bool:
    """Read the object of a graded relation, including "fits the model best"."""
    grade = tokens[index]
    head = grade.head_idx
    if head is None or grade.dep != "advmod":
        return False
    if tokens[head].dep in {"dobj", "obj"}:
        head = tokens[head].head_idx
    return (
        head is not None
        and tokens[head].pos == "VERB"
        and lemma(tokens[head]) in relations
        and any(tokens[i].dep in {"dobj", "obj"} for i in children(tokens, head))
    )


def register(registry) -> None:
    """Register the rule.

    Parameters
    ----------
    registry : RuleRegistry
        Rule registry used to resolve implementations.
    """
    registry.add(EvaluativeAdjectiveRule)
