"""Rule asking whether the subject of a clause in a table cell is known from its row."""

from __future__ import annotations

from hermeneia.document.model import BlockKind
from hermeneia.rules.base import AnnotatedRule, Layer, Severity
from hermeneia.rules.clauses import (
    SUBJECTS,
    clause_metadata,
    finding,
    in_inline_code,
    lemma,
)
from hermeneia.rules.known_objects import (
    NOUNS,
    introduced_subjects,
    noun_lemmas,
    situated_sentences,
)


class RowSubjectRule(AnnotatedRule):
    """Report a subject absent from the earlier cells of its row and from the text before the table.

    Each row is read alone, so a known object cannot be supplied by another row. The subject of an
    adverbial or a comparative clause is left to the rule ``linkage.clause_subject``.
    """

    metadata = clause_metadata(
        "linkage.row_subject",
        "Check that the subject of a table cell is known from its row",
        severity=Severity.INFO,
        layer=Layer.LOCAL_DISCOURSE,
    )

    def check(self, doc, ctx):
        """Report each subject of a table cell with no earlier mention.

        Parameters
        ----------
        doc : Document
            Document instance to inspect.
        ctx : RuleContext
            Rule evaluation context.

        Returns
        -------
        list[Violation]
            One finding per subject.
        """
        _ = ctx
        violations = []
        for situated in situated_sentences(doc):
            if situated.block.kind != BlockKind.TABLE_CELL:
                continue
            sentence = situated.sentence
            tokens = sentence.tokens
            introduced = introduced_subjects(tokens)
            for index, token in enumerate(tokens):
                if token.dep not in SUBJECTS or token.pos not in NOUNS or index in introduced:
                    continue
                if in_inline_code(sentence, token):
                    continue
                if lemma(token) in situated.known | noun_lemmas(tokens[:index]):
                    continue
                violations.append(
                    finding(
                        self,
                        token.source_span,
                        "Subject of a table cell: check that it is supplied by an earlier column "
                        "of the row, or by the text before the table.",
                        "row_subject",
                        "Make the object of an earlier column of the row the subject.",
                        confidence=0.4,
                    )
                )
        return violations


def register(registry) -> None:
    """Register.

    Parameters
    ----------
    registry : object
        Rule registry used to resolve implementations.
    """
    registry.add(RowSubjectRule)
