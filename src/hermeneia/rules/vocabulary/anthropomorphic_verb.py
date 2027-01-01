"""Rule reporting a personified subject of a verb of thought or speech."""

from __future__ import annotations

from dataclasses import replace

from hermeneia.rules.base import AnnotatedRule
from hermeneia.rules.clauses import (
    children,
    clause_metadata,
    finding,
    in_inline_code,
    in_quotation,
    lemma,
    prose_sentences,
    token_span,
)
from hermeneia.rules.common import option_terms

#: Dependency of an active nominal subject. A passive, such as "is known", names no agent.
ACTIVE_SUBJECT = "nsubj"


class AnthropomorphicVerbRule(AnnotatedRule):
    """Report a personified subject, such as "the rule says" or "the parser wants a string".

    The verb gives an object a thought, a wish or a voice. The lexicon ``human_subject_terms`` lists
    the subjects that count as persons: the personal pronouns and nouns such as "reader" or
    "participant". A proper name counts as an object, because tools
    bear names. The option ``extra_human_subjects`` adds the names of persons. The rule leaves out
    three constructions:

    - a clause without a nominal subject, such as an imperative;
    - a verb in an inline code span;
    - a quoted verb: the text cites the verb.

    The options ``extra_terms`` and ``ignored_terms`` add and remove verb lemmas.
    """

    metadata = replace(
        clause_metadata(
            "vocabulary.anthropomorphic_verb",
            "Replace a personified verb with the relation that the object bears",
            options={"extra_terms": (), "ignored_terms": (), "extra_human_subjects": ()},
        ),
        evidence_fields=("check", "term", "subject"),
    )

    def check(self, doc, ctx):
        """Report each verb of mental state or speech borne by a subject other than a person.

        Parameters
        ----------
        doc : Document
            Document instance to inspect.
        ctx : RuleContext
            Rule evaluation context.

        Returns
        -------
        list[Violation]
            One finding per personified verb.
        """
        lexicons = ctx.language_pack.lexicons
        options = self.settings.options
        verbs = (
            frozenset(lexicons.mental_state_verb_lemmas) | option_terms(options.get("extra_terms"))
        ) - option_terms(options.get("ignored_terms"))
        persons = frozenset(lexicons.human_subject_terms) | option_terms(
            options.get("extra_human_subjects")
        )
        violations = []
        for _block, _position, sentence in prose_sentences(doc):
            tokens = sentence.tokens
            for index, token in enumerate(tokens):
                if (token.pos or "").upper() != "VERB" or lemma(token) not in verbs:
                    continue
                subject = next(
                    (c for c in children(tokens, index) if tokens[c].dep == ACTIVE_SUBJECT), None
                )
                if (
                    subject is None
                    or in_inline_code(sentence, token)
                    or in_quotation(sentence, token)
                ):
                    continue
                name = tokens[subject].text.lower()
                if name in persons or lemma(tokens[subject]) in persons:
                    continue
                first, last = sorted((subject, index))
                violations.append(
                    finding(
                        self,
                        token_span(tokens, first, last),
                        f"'{token.text}' attributes a mental state or speech to "
                        f"'{tokens[subject].text}', which is not a person: state the relation "
                        "that the object bears.",
                        "personified_subject",
                        "Use the relation that the object bears, such as 'requires', 'predicts', "
                        "'determines', 'reports' or 'accepts'.",
                        confidence=0.6,
                        features={"term": lemma(token), "subject": tokens[subject].text},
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
    registry.add(AnthropomorphicVerbRule)
