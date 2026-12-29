"""Rule asking whether an edit that removes a modal keeps the claim of its clause."""

from __future__ import annotations

import re
from collections import Counter

from hermeneia.document.model import BlockKind
from hermeneia.rules.base import AnnotatedRule, Layer, Severity
from hermeneia.rules.clauses import MODALS, clause_metadata, finding

#: A modal, with "cannot" read as "can".
MODAL_RE = re.compile(rf"\b(cannot|{'|'.join(sorted(MODALS))})\b", re.IGNORECASE)
#: An inline code span, which quotes material and states no claim.
CODE_SPAN_RE = re.compile(r"`[^`]*`")


class RemovedModalRule(AnnotatedRule):
    """Report a line that lost a modal since the base revision of the run.

    The removal of "can" from "the module can be loaded by its name" turns a possibility into a
    report of fact. The former text of each line comes from ``Document.base_lines``, filled under
    ``--changed`` only, so the rule reports nothing in another run. A finding is a question: the
    removal is correct when the clause states a fact or a definition.
    """

    metadata = clause_metadata(
        "linkage.removed_modal",
        "Check that an edit keeps the modality of its clause",
        severity=Severity.INFO,
        layer=Layer.LOCAL_DISCOURSE,
    )

    def check(self, doc, ctx):
        """Report each changed line holding fewer occurrences of a modal than its former text.

        Parameters
        ----------
        doc : Document
            Document instance to inspect.
        ctx : RuleContext
            Rule evaluation context.

        Returns
        -------
        list[Violation]
            One finding per line.
        """
        _ = ctx
        violations = []
        for number, line in enumerate(doc.source_lines, start=1):
            former = doc.base_lines.get(doc.source_line(number))
            if former is None or line.block_id is None:
                continue
            if BlockKind.CODE_BLOCK in line.container_kinds:
                continue
            removed = _modals(former) - _modals(line.text)
            if not removed:
                continue
            names = ", ".join(f"'{modal}'" for modal in sorted(removed))
            violations.append(
                finding(
                    self,
                    line.span,
                    f"Modal removed by the change: {names}. Check that the clause states a fact or "
                    "a definition, or that another modal states its claim.",
                    "removed_modal",
                    "Restore the modal required by the claim of the clause.",
                    confidence=0.4,
                )
            )
        return violations


def _modals(text: str) -> Counter[str]:
    """Count the modals of a text outside its code spans.

    Examples
    --------
    >>> sorted(_modals("It cannot run, and `may` is a key.").items())
    [('can', 1)]
    """
    found = (match.lower() for match in MODAL_RE.findall(CODE_SPAN_RE.sub(" ", text)))
    return Counter("can" if modal == "cannot" else modal for modal in found)


def register(registry) -> None:
    """Register.

    Parameters
    ----------
    registry : object
        Rule registry used to resolve implementations.
    """
    registry.add(RemovedModalRule)
