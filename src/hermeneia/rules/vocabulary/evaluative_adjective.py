"""Rule reporting an adjective or adverb that grades an object against no stated criterion."""

from __future__ import annotations

from dataclasses import replace

from hermeneia.rules.base import AnnotatedRule
from hermeneia.rules.clauses import (
    clause_metadata,
    finding,
    in_inline_code,
    in_quotation,
    lemma,
    prose_sentences,
    token_span,
)
from hermeneia.rules.common import option_terms

#: Part-of-speech tags of a grading word. A noun such as "the common good" keeps the tag NOUN.
GRADING_TAGS = frozenset({"ADJ", "ADV"})


class EvaluativeAdjectiveRule(AnnotatedRule):
    """Report an evaluative adjective or adverb, such as "good", "easy" or "elegant".

    The word judges an object against no stated criterion. The rule leaves out three constructions:

    - a pair of the lexicon ``evaluative_technical_phrases``, such as "simple eigenvalue": the
      pair names a technical property;
    - a word in an inline code span;
    - a quoted word: the text cites the word.

    The option ``extra_terms`` adds words to the lexicon ``evaluative_terms``, and the option
    ``ignored_terms`` removes words from it.
    """

    metadata = replace(
        clause_metadata(
            "vocabulary.evaluative_adjective",
            "Replace an evaluative adjective with the criterion or the measured property",
            options={"extra_terms": (), "ignored_terms": ()},
        ),
        evidence_fields=("check", "term"),
    )

    def check(self, doc, ctx):
        """Report each evaluative word of the prose sentences.

        Parameters
        ----------
        doc : Document
            Document instance to inspect.
        ctx : RuleContext
            Rule evaluation context.

        Returns
        -------
        list[Violation]
            One finding per evaluative word.
        """
        lexicons = ctx.language_pack.lexicons
        terms = (
            frozenset(lexicons.evaluative_terms)
            | option_terms(self.settings.options.get("extra_terms"))
        ) - option_terms(self.settings.options.get("ignored_terms"))
        technical = frozenset(lexicons.evaluative_technical_phrases)
        violations = []
        for _block, _position, sentence in prose_sentences(doc):
            tokens = sentence.tokens
            for index, token in enumerate(tokens):
                if (token.pos or "").upper() not in GRADING_TAGS:
                    continue
                term = token.text.lower()
                if term not in terms and lemma(token) not in terms:
                    continue
                head = token.head_idx
                if head is not None and f"{term} {lemma(tokens[head])}" in technical:
                    continue
                if in_inline_code(sentence, token) or in_quotation(sentence, token):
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


def register(registry) -> None:
    """Register the rule.

    Parameters
    ----------
    registry : RuleRegistry
        Rule registry used to resolve implementations.
    """
    registry.add(EvaluativeAdjectiveRule)
