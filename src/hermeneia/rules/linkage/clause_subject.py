"""Rule asking whether the subject of a subordinate clause is known to the reader."""

from __future__ import annotations

from hermeneia.document.model import Token
from hermeneia.rules.base import AnnotatedRule, Layer, Severity, Violation
from hermeneia.rules.clauses import (
    SUBJECTS,
    children,
    clause_metadata,
    finding,
    in_inline_code,
    lemma,
    token_span,
)
from hermeneia.rules.known_objects import (
    NOUNS,
    introduced_subjects,
    noun_lemmas,
    situated_sentences,
)

#: Verbs by which a content is displayed or stated in a text.
STATEMENT_VERBS = frozenset(
    {
        "define",
        "describe",
        "detail",
        "display",
        "explain",
        "give",
        "illustrate",
        "indicate",
        "list",
        "name",
        "report",
        "show",
        "specify",
        "state",
        "summarize",
    }
)


class ClauseSubjectRule(AnnotatedRule):
    """Report an adverbial, comparative or relative clause whose subject may be new to the reader.

    The constructions reported are:

    - an indefinite subject, as in "when a file loads the module";
    - a subject whose noun occurs nowhere earlier;
    - a comparative clause stating its content through an agent, as in "as the following sections
      describe";
    - a "whose" clause whose noun is an object, as in "whose keys the file reads";
    - an object relative missed by the rule ``syntax.object_relative`` because its verb is read as a
      noun by the parser, as in "the keys that the report names".

    A finding is a question: an indefinite subject is correct wherever it names a known kind.
    """

    metadata = clause_metadata(
        "linkage.clause_subject",
        "Check that the subject of a subordinate clause is known",
        severity=Severity.INFO,
        layer=Layer.LOCAL_DISCOURSE,
    )

    def check(self, doc, ctx):
        """Report each subordinate clause whose subject may be new to the reader.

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
        violations: list[Violation] = []
        for situated in situated_sentences(doc):
            sentence = situated.sentence
            tokens = sentence.tokens
            openers = introduced_subjects(tokens) | _possessive_subjects(tokens)
            violations.extend(
                self._finding(tokens, start, end, construction)
                for start, end, construction in _mistagged_clauses(tokens)
            )
            for subject, opener in sorted(openers.items()):
                if tokens[subject].pos not in NOUNS or in_inline_code(sentence, tokens[subject]):
                    continue
                known = situated.known | noun_lemmas(tokens[:opener])
                check = _check(tokens, subject, opener, known)
                if check is None:
                    continue
                violations.append(self._finding(tokens, opener, subject, check))
        return violations

    def _finding(self, tokens, start: int, end: int, check: str):
        """Build the finding of a clause, from its opening word to its subject or its verb."""
        return finding(
            self,
            token_span(tokens, start, end),
            "Subject of a subordinate clause: check that it is already known to the reader.",
            check,
            "Make the known object the subject, with a passive or a participle.",
            confidence=0.4,
        )


def _possessive_subjects(tokens: list[Token]) -> dict[int, int]:
    """Map each subject determined by "whose" to that word."""
    return {
        token.head_idx: index
        for index, token in enumerate(tokens)
        if token.text.lower() == "whose"
        and token.head_idx is not None
        and tokens[token.head_idx].dep in SUBJECTS
    }


def _mistagged_clauses(tokens: list[Token]) -> list[tuple[int, int, str]]:
    """Locate the clauses holding no parsed subject, as (opening word, last word, construction).

    A verb such as "names" or "states" is read as a noun by the parser when it follows a noun, so
    the clause has no subject in the tree. Such a verb is revealed by a relative clause headed by a
    noun without a copula, or by a noun compound ending on a verb of statement after "as".
    """
    found = []
    for index, token in enumerate(tokens[:-2]):
        word, following = token.text.lower(), tokens[index + 1]
        if word == "whose":
            after = tokens[index + 2]
            if after.pos == "DET" or after.dep == "poss":
                found.append((index, index + 2, "whose_object"))
        elif following.pos in {"DET", "PROPN"} or following.dep == "poss":
            if word in {"that", "which"}:
                head = _nominal_head(tokens, index, {"relcl", "ccomp", "advcl"})
                if head is not None:
                    found.append((index, head, "relative_agent"))
            elif word == "as":
                head = _nominal_head(tokens, index, {"pobj"})
                if head is not None and lemma(tokens[head]) in STATEMENT_VERBS:
                    found.append((index, head, "statement_agent"))
    return found


def _nominal_head(tokens: list[Token], opener: int, labels: set[str]) -> int | None:
    """Return the noun compound heading the clause of an opener with one of the labels."""
    head = tokens[opener + 1].head_idx
    if head is None or head <= opener + 1:
        return None
    token = tokens[head]
    if token.pos != "NOUN" or token.dep not in labels or tokens[head - 1].pos not in NOUNS:
        return None
    if any(tokens[i].dep == "cop" or tokens[i].pos == "AUX" for i in children(tokens, head)):
        return None
    return head


def _check(tokens: list[Token], subject: int, opener: int, known: frozenset[str]) -> str | None:
    """Return the name of the construction reported for a subject, or None."""
    verb = tokens[subject].head_idx
    if (
        tokens[opener].text.lower() == "as"
        and tokens[subject].dep == "nsubj"
        and verb is not None
        and lemma(tokens[verb]) in STATEMENT_VERBS
    ):
        return "statement_agent"
    if any(lemma(tokens[i]) in {"a", "an"} for i in children(tokens, subject)):
        return "indefinite_subject"
    if lemma(tokens[subject]) not in known:
        return "unmentioned_subject"
    return None


def register(registry) -> None:
    """Register.

    Parameters
    ----------
    registry : object
        Rule registry used to resolve implementations.
    """
    registry.add(ClauseSubjectRule)
