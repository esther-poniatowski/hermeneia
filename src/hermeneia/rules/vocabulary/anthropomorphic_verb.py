"""Rule reporting a personified subject of a verb of thought or speech."""

from __future__ import annotations

from dataclasses import replace

from hermeneia.rules.base import AnnotatedRule
from hermeneia.rules.clauses import (
    children,
    clause_metadata,
    finding,
    first_word,
    lemma,
    register_tokens,
    token_span,
)
from hermeneia.rules.common import selected_terms

#: Dependency of an active nominal subject. A passive, such as "is known", names no agent.
ACTIVE_SUBJECT = "nsubj"


class AnthropomorphicVerbRule(AnnotatedRule):
    """Report verbs that attribute thought or speech to an object.

    The subject of "the parser wants a string" denotes a tool.
    The option ``human_subjects`` selects persons from the lists ``person-nouns``,
    ``animal-nouns`` and ``personal-pronouns``. Proper names can denote tools.
    To identify a person by name, use the key ``add`` of this option.

    The option ``exempt_pairs`` takes a subject lemma followed by a verb lemma.
    A space separates the two lemmas. The default set is empty.

    The option ``terms`` selects verbs from four lists:

    - ``cognition-verbs``;
    - ``speech-verbs``;
    - ``volition-verbs``;
    - ``emotion-verbs``.

    Imperatives lack an explicit subject. Quoted text, marked questionnaire responses
    and inline code are exempt.
    """

    term_list_options = ("terms", "human_subjects", "exempt_pairs")

    metadata = replace(
        clause_metadata(
            "vocabulary.anthropomorphic_verb",
            "Replace a personified verb with the relation that the object bears",
            options={
                "terms": {
                    "lists": ("cognition-verbs", "speech-verbs", "volition-verbs", "emotion-verbs"),
                    "add": (),
                    "remove": (),
                },
                "exempt_pairs": {"lists": (), "add": (), "remove": ()},
                "human_subjects": {
                    "lists": ("person-nouns", "animal-nouns", "personal-pronouns"),
                    "add": (),
                    "remove": (),
                },
            },
        ),
        evidence_fields=("check", "term", "subject"),
    )

    def check(self, doc, ctx):
        """Report each verb of mental state or speech borne by a subject other than a person.

        Parameters
        ----------
        doc : Document
            Document to inspect.
        ctx : RuleContext
            Rule evaluation context.

        Returns
        -------
        list[Violation]
            One finding per personified verb.
        """
        verbs = selected_terms(ctx, self.settings, "terms")
        persons = selected_terms(ctx, self.settings, "human_subjects")
        pairs = selected_terms(ctx, self.settings, "exempt_pairs")
        violations = []
        for tokens, index in register_tokens(doc):
            token = tokens[index]
            if (token.pos or "").upper() != "VERB" or lemma(token) not in verbs:
                continue
            subject = next(
                (c for c in children(tokens, index) if tokens[c].dep == ACTIVE_SUBJECT), None
            )
            if subject is None or _introductory_subject(tokens, subject, index):
                continue
            name = tokens[subject].text.lower()
            if name in persons or lemma(tokens[subject]) in persons:
                continue
            if f"{lemma(tokens[subject])} {lemma(token)}" in pairs:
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


def _introductory_subject(tokens, subject: int, index: int) -> bool:
    """Reject a subject inside a prepositional introduction to an imperative.

    In "For A, B and C, see the guide", the parser can assign B as the subject of "see".
    A subject after the comma belongs to the main clause, as in "For A, the model sees B".
    """
    start = first_word(tokens)
    return (
        start is not None
        and tokens[start].pos == "ADP"
        and tokens[index].dep == "ROOT"
        and tokens[index].text.lower() == lemma(tokens[index])
        and subject < index - 1
        and tokens[index - 1].text == ","
    )


def register(registry) -> None:
    """Register the rule.

    Parameters
    ----------
    registry : RuleRegistry
        Rule registry used to resolve implementations.
    """
    registry.add(AnthropomorphicVerbRule)
