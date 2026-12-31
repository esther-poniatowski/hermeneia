"""Objects known to the reader at each sentence, for the rules reading the subject of a clause.

An object counts as known at a sentence when its noun occurs earlier in the document. A table row is
read alone: the nouns known in its cells are those met before the table and those of the earlier
cells of the same row, never those of another row. Only lemmas are compared, so the knowledge of the
reader is approximated, and a finding built on this comparison is a question.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable, Iterator

from hermeneia.document.model import Block, BlockKind, Document, Sentence, Token
from hermeneia.rules.clauses import PROSE_BLOCKS, SUBJECTS, children, lemma

#: Parts of speech of a noun naming an object.
NOUNS = frozenset({"NOUN", "PROPN"})
#: Words opening an adverbial or a comparative clause.
CLAUSE_OPENERS = frozenset({"when", "if", "because", "so", "since", "while", "as"})


@dataclass(frozen=True)
class SituatedSentence:
    """A prose sentence with the objects known where it starts.

    Parameters
    ----------
    block : Block
        Block holding the sentence.
    sentence : Sentence
        The sentence.
    previous : Sentence | None
        Preceding sentence of the same block, absent for the first one.
    known : frozenset[str]
        Lemmas of the nouns met before the sentence.
    """

    block: Block
    sentence: Sentence
    previous: Sentence | None
    known: frozenset[str]


def noun_lemmas(tokens: Iterable[Token]) -> frozenset[str]:
    """Return the lemmas of the nouns among tokens."""
    return frozenset(lemma(token) for token in tokens if token.pos in NOUNS)


def situated_sentences(doc: Document) -> Iterator[SituatedSentence]:
    """Yield each prose sentence of a document with the objects known where it starts."""
    known: set[str] = set()
    for block in doc.blocks:
        yield from _visit(block, known)


def _visit(block: Block, known: set[str]) -> Iterator[SituatedSentence]:
    """Yield the sentences of a block and of its children, and add their nouns to ``known``."""
    if block.kind == BlockKind.TABLE:
        rows = [child for child in block.iter_blocks() if child.kind == BlockKind.TABLE_ROW]
        met: set[str] = set()
        for row in rows:
            row_known = set(known)
            for cell in row.children:
                yield from _visit(cell, row_known)
            met |= row_known
        known |= met
        return
    previous = None
    for sentence in block.sentences:
        if not sentence.tokens:
            continue
        if block.kind in PROSE_BLOCKS:
            yield SituatedSentence(block, sentence, previous, frozenset(known))
        known |= noun_lemmas(sentence.tokens)
        previous = sentence
    for child in block.children:
        yield from _visit(child, known)


def left_edge(tokens: list[Token], index: int) -> int:
    """Return the index of the first token of the phrase headed by the token at ``index``."""
    edge = index
    pending = [index]
    while pending:
        for child in children(tokens, pending.pop()):
            edge = min(edge, child)
            pending.append(child)
    return edge


def introduced_subjects(tokens: list[Token]) -> dict[int, int]:
    """Map the subject of each clause opened by a clause opener to that opener.

    The subject phrase must follow the opener directly, or follow "so that". The word "so",
    labeled in several ways by the parser, is kept by reading the position of the opener rather than
    its dependency label.
    """
    found: dict[int, int] = {}
    for subject, token in enumerate(tokens):
        if token.dep not in SUBJECTS:
            continue
        # the parser may place the opener inside the subject phrase, which then starts on it
        opener = next(
            (i for i in range(subject - 1, -1, -1) if tokens[i].text.lower() in CLAUSE_OPENERS),
            None,
        )
        if opener is None:
            continue
        start = opener + 1
        if tokens[opener].text.lower() == "so" and tokens[start].text.lower() == "that":
            start += 1
        if left_edge(tokens, subject) in {opener, start}:
            found[subject] = opener
    return found
