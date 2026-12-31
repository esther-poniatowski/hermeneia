"""Rule asking whether a clause whose subject acts under the design of the text needs a modal."""

from __future__ import annotations

from hermeneia.document.model import Token
from hermeneia.rules.base import AnnotatedRule, Layer, Severity
from hermeneia.rules.clauses import (
    MODALS,
    SUBJECTS,
    children,
    clause_metadata,
    finding,
    lemma,
    prose_sentences,
    token_span,
)
from hermeneia.rules.known_objects import introduced_subjects

#: Subjects acting under the design of a text; the list can be replaced with the option ``actors``.
DEFAULT_ACTORS = (
    "author",
    "consumer",
    "contributor",
    "developer",
    "document",
    "maintainer",
    "preamble",
    "project",
    "reader",
    "user",
    "workspace",
    "writer",
)
#: Openers of a condition or a time, that is, of a clause without a claim of its own.
CONDITION_OPENERS = frozenset({"if", "when"})


class ActorIndicativeRule(AnnotatedRule):
    """Report a clause in the present indicative whose subject acts under the design of the text.

    "The user keeps one copy" reads as a report of fact, although an obligation, a
    recommendation or a possibility may be intended. A clause opened by "if" or "when" is left out,
    because it states a condition. A finding is a question: a fact or a definition takes the
    indicative.
    """

    metadata = clause_metadata(
        "linkage.actor_indicative",
        "Check that the modality is stated for the action of a reader, an author or a document",
        severity=Severity.INFO,
        layer=Layer.LOCAL_DISCOURSE,
        options={"actors": DEFAULT_ACTORS},
    )

    def check(self, doc, ctx):
        """Report each action of an actor stated in the present indicative.

        Parameters
        ----------
        doc : Document
            Document instance to inspect.
        ctx : RuleContext
            Rule evaluation context.

        Returns
        -------
        list[Violation]
            One finding per clause.
        """
        _ = ctx
        actors = _actors(self.settings.options.get("actors", DEFAULT_ACTORS))
        violations = []
        for _block, _position, sentence in prose_sentences(doc):
            tokens = sentence.tokens
            openers = introduced_subjects(tokens)
            for subject, token in enumerate(tokens):
                if token.dep != "nsubj" or not _is_actor(tokens, subject, actors):
                    continue
                opener = openers.get(subject)
                if opener is not None and tokens[opener].text.lower() in CONDITION_OPENERS:
                    continue
                verb = token.head_idx
                if verb is None or not _present_indicative(tokens, verb):
                    continue
                first, last = sorted((subject, verb))
                violations.append(
                    finding(
                        self,
                        token_span(tokens, first, last),
                        "Action in the indicative: write 'must', 'should' or 'can' for a "
                        "requirement, a recommendation or a possibility, unless a fact is stated.",
                        "actor_without_modal",
                        "Ask whether the clause states a fact, an obligation, a recommendation or "
                        "a permission.",
                        confidence=0.4,
                    )
                )
        return violations


def _is_actor(tokens: list[Token], subject: int, actors: frozenset[str]) -> bool:
    """Whether a subject names an actor, directly or by a pronoun after a subject naming one."""
    if tokens[subject].text.lower() in {"it", "they"}:
        earlier = [i for i in range(subject) if tokens[i].dep in SUBJECTS]
        return bool(earlier) and lemma(tokens[earlier[-1]]) in actors
    return lemma(tokens[subject]) in actors


def _actors(value: object) -> frozenset[str]:
    """Return the actors of the option, which must be a list of nouns.

    Examples
    --------
    >>> _actors("reader")
    Traceback (most recent call last):
    ...
    ValueError: Rule option 'actors' must be a list of nouns
    """
    if not isinstance(value, (list, tuple)) or not all(isinstance(item, str) for item in value):
        raise ValueError("Rule option 'actors' must be a list of nouns")
    return frozenset(item.lower() for item in value)


def _present_indicative(tokens: list[Token], verb: int) -> bool:
    """Whether a verb other than the copula is a present form without a modal.

    A fact or a definition is stated by the copula.
    """
    token = tokens[verb]
    if token.pos != "VERB" or any(lemma(tokens[i]) in MODALS for i in children(tokens, verb)):
        return False
    text = token.text.lower()
    return text == lemma(token) or text.endswith("s")


def register(registry) -> None:
    """Register.

    Parameters
    ----------
    registry : object
        Rule registry used to resolve implementations.
    """
    registry.add(ActorIndicativeRule)
