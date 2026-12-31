"""Rule asking whether a known object was displaced behind a new subject."""

from __future__ import annotations

from hermeneia.document.model import Token
from hermeneia.rules.base import AnnotatedRule, Layer, Severity
from hermeneia.rules.clauses import (
    SUBJECTS,
    children,
    clause_metadata,
    finding,
    lemma,
    token_span,
)
from hermeneia.rules.known_objects import NOUNS, noun_lemmas, situated_sentences

#: Dependency labels of the object of a verb.
VERB_OBJECTS = frozenset({"dobj", "obj", "dative"})
#: Determiners of a definite noun phrase, besides a possessive.
DEFINITE = frozenset({"the", "this", "that", "these", "those"})


class DisplacedTopicRule(AnnotatedRule):
    """Report a definite noun phrase repeated as an object behind a new subject.

    In "The archive holds the index. A script reads the index.", the index is known, although it
    returns as an object after a subject that enters there. A finding is a question: the subject is
    correct wherever it is advanced by the paragraph.
    """

    metadata = clause_metadata(
        "linkage.displaced_topic",
        "Check that the topic is not hidden as a repeated object",
        severity=Severity.INFO,
        layer=Layer.LOCAL_DISCOURSE,
    )

    def check(self, doc, ctx):
        """Report each object repeating a definite noun of the previous sentence.

        Parameters
        ----------
        doc : Document
            Document instance to inspect.
        ctx : RuleContext
            Rule evaluation context.

        Returns
        -------
        list[Violation]
            One finding per repeated object.
        """
        _ = ctx
        violations = []
        for situated in situated_sentences(doc):
            if situated.previous is None:
                continue
            given = _definite_nouns(situated.previous.tokens)
            before = noun_lemmas(situated.previous.tokens)
            tokens = situated.sentence.tokens
            for index, token in enumerate(tokens):
                if token.dep not in VERB_OBJECTS or lemma(token) not in given:
                    continue
                subject = _subject(tokens, token.head_idx)
                if subject is None or subject > index or tokens[subject].pos not in NOUNS:
                    continue
                if lemma(tokens[subject]) in before:
                    continue
                violations.append(
                    finding(
                        self,
                        token_span(tokens, subject, index),
                        "A noun phrase of the previous sentence is repeated as the object: check "
                        "that it should not be the subject.",
                        "displaced_topic",
                        "Make the repeated noun phrase the subject, with a passive if it is acted upon.",
                        confidence=0.4,
                    )
                )
        return violations


def _definite_nouns(tokens: list[Token]) -> frozenset[str]:
    """Return the lemmas of the nouns carrying a definite determiner or a possessive."""
    return frozenset(
        lemma(token)
        for index, token in enumerate(tokens)
        if token.pos in NOUNS
        and any(
            tokens[i].text.lower() in DEFINITE or tokens[i].dep == "poss"
            for i in children(tokens, index)
        )
    )


def _subject(tokens: list[Token], verb: int | None) -> int | None:
    """Return the subject of a verb, read from the first verb of its coordination when absent."""
    while verb is not None:
        found = next((i for i in children(tokens, verb) if tokens[i].dep in SUBJECTS), None)
        if found is not None or tokens[verb].dep != "conj":
            return found
        verb = tokens[verb].head_idx
    return None


def register(registry) -> None:
    """Register.

    Parameters
    ----------
    registry : object
        Rule registry used to resolve implementations.
    """
    registry.add(DisplacedTopicRule)
