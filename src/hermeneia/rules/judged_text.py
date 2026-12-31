"""State the text that the rule of a violation judged, as a key that survives edits elsewhere.

A violation has no position that survives edits: its offsets and its sentence identifiers shift
when text is inserted earlier in the file. The judged text holds the words that the rule
evaluated, so that the key changes exactly when those words change:

- a violation on one sentence takes the normalized sentence;
- a violation on part of a sentence takes the matched words in brackets, then the sentence;
- a violation on a pair of sentences, a block, a section or source lines takes a digest of the
  normalized text, since that text may run to several hundred characters.

A rule judging a pair of sentences names the first sentence in the evidence feature
`PREVIOUS_SENTENCE_FEATURE`; otherwise the key covers the second sentence only. The findings log
writes the key as the discriminator of the result.
"""

from __future__ import annotations

import hashlib
import re
import unicodedata

from hermeneia.document.model import Document, Span
from hermeneia.rules.base import Violation

DIGEST_PREFIX = "sha256:"
DIGEST_LENGTH = 16
"""Hexadecimal digits kept from the digest: 64 bits, enough to separate the units of one file."""

#: The evidence feature naming the first sentence of a pair, set by the rules judging pairs.
PREVIOUS_SENTENCE_FEATURE = "previous_sentence_id"

_WHITESPACE = re.compile(r"\s+")


def normalize(text: str) -> str:
    """Return ``text`` in NFC, with each run of whitespace collapsed to one space and trimmed.

    Examples
    --------
    >>> normalize("  a\\n\\t b ")
    'a b'
    """
    return _WHITESPACE.sub(" ", unicodedata.normalize("NFC", text)).strip()


def digest(text: str) -> str:
    """Return the prefixed digest of the normalized ``text``.

    Examples
    --------
    >>> digest("a  b") == digest("a b")
    True
    """
    value = hashlib.sha256(normalize(text).encode("utf-8")).hexdigest()
    return DIGEST_PREFIX + value[:DIGEST_LENGTH]


def _contains(outer: Span, inner: Span) -> bool:
    """Return whether the offsets of ``inner`` lie within those of ``outer``."""
    return outer.start <= inner.start and inner.end <= outer.end


def judged_text(document: Document, violation: Violation) -> str:
    """Return the key of the text that the rule of ``violation`` judged in ``document``.

    The sentence holding the span decides the form. A span equal to that sentence yields the
    sentence, and a shorter span yields the matched words in brackets followed by the sentence. A
    span on the second sentence of a pair, named by the evidence of the violation, yields the
    digest of both sentences. A span that no sentence holds yields the digest of its text, and an
    empty span yields the empty string, so the gate numbers identical occurrences.
    """
    source = document.source
    span = violation.span
    text = normalize(source[span.start : span.end])
    if not text:
        return ""
    sentence = next(
        (
            sentence
            for block in document.iter_blocks()
            for sentence in block.sentences
            if _contains(sentence.span, span)
        ),
        None,
    )
    if sentence is None:
        return digest(text)
    whole = normalize(source[sentence.span.start : sentence.span.end])
    features = violation.evidence.features if violation.evidence is not None else {}
    previous_id = features.get(PREVIOUS_SENTENCE_FEATURE)
    previous = document.sentence_by_id(previous_id) if isinstance(previous_id, str) else None
    if previous is not None:
        first = source[previous.span.start : previous.span.end]
        return digest(f"{first} {whole}")
    if text == whole:
        return whole
    return f"[{text}] {whole}"
