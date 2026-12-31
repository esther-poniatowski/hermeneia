"""Rule asking whether the name of a component stands beside the noun of its kind."""

from __future__ import annotations

import re

from hermeneia.document.model import Block, BlockKind, InlineKind, Sentence, Token
from hermeneia.rules.base import AnnotatedRule, Severity
from hermeneia.rules.clauses import PROSE_BLOCKS, clause_metadata, finding, lemma

#: Blocks scanned: a component may also be named in a heading.
NAMING_BLOCKS = PROSE_BLOCKS | {BlockKind.HEADING}
#: Parts of speech that leave the kind of the next name unstated: articles, prepositions, verbs,
#: conjunctions, particles, pronouns and adverbs.
BARE_TAGS = frozenset({"DET", "ADP", "VERB", "AUX", "CCONJ", "SCONJ", "PART", "PRON", "ADV"})
#: Parts of speech of a noun naming a kind. Such a noun may be read as an adjective by the parser.
KIND_TAGS = frozenset({"NOUN", "PROPN"})
#: Dependency labels of a name placed before the noun of its kind, as in "the `x` command".
MODIFIERS = frozenset({"compound", "nmod", "amod", "nummod", "poss"})
#: Tokens joining coordinated names, which share the noun of their kind.
JOINERS = frozenset({",", "and", "or", "nor", "/"})
#: Marks after which a name is listed or defined, so that its kind is given by the text before them.
INTRODUCERS = frozenset({":", "—", "–"})
#: Marks closing an apposition.
CLOSERS = frozenset({",", ".", ";", ")"})
#: A code span quoting a command line, an expression, a string, a number or a closed value.
QUOTED = re.compile(r".*\s.*|[\"'].*[\"']|[-+]?[\d.]+|true|false|null|none", re.IGNORECASE)


class ComponentKindRule(AnnotatedRule):
    """Report each name of a component that stands without a noun of its kind.

    In "The environment ``rubric`` replaces ``graderubric``", the kind of the second name remains
    unknown to the reader. The noun should stand beside it: "the environment ``graderubric``". A
    name is a code span, or a proper name listed in the option ``names``, such as the name of a
    tool.

    The name is admitted alone in three constructions: a container giving the kind, such as a list,
    a table cell holding the name only, or a plural noun; a name repeated in a paragraph where its
    kind has already been given; and a code span quoting a command line, an expression or a value. A
    finding is a question, since only the words around the name are scanned, not the object denoted
    by the name.
    """

    metadata = clause_metadata(
        "vocabulary.component_kind",
        "Check that the name of a component stands beside the noun of its kind",
        severity=Severity.INFO,
        options={"names": ()},
    )

    def check(self, doc, ctx):
        """Report each name of a component without its kind.

        Parameters
        ----------
        doc : Document
            Document instance to inspect.
        ctx : RuleContext
            Rule evaluation context.

        Returns
        -------
        list[Violation]
            One finding per name.
        """
        _ = ctx
        names = _names(self.settings.options.get("names", ()))
        violations = []
        for block in doc.iter_blocks():
            if block.kind in NAMING_BLOCKS:
                for token, name in _bare_names(block, names):
                    violations.append(
                        finding(
                            self,
                            token.source_span,
                            f"Name without its kind: check that the kind of {name} is clear to the "
                            "reader.",
                            "component_kind",
                            "Write the noun of its kind beside the name, such as 'the command' or "
                            "'the key'.",
                            confidence=0.4,
                        )
                    )
        return violations


def _bare_names(block: Block, names: frozenset[str]) -> list[tuple[Token, str]]:
    """Return the names of a block without a kind, each with its token.

    A name whose kind was given earlier in the block is admitted alone.
    """
    found: list[tuple[Token, str]] = []
    introduced: set[str] = set()
    for sentence in block.sentences:
        tokens = sentence.tokens
        named = {i: name for i, t in enumerate(tokens) if (name := _name(sentence, t, names))}
        if all(i in named or not t.text[:1].isalnum() for i, t in enumerate(tokens)):
            continue  # the name stands alone: its kind is given by its column or its list
        for index, name in named.items():
            if _has_kind(tokens, index, named):
                introduced.add(name)
            elif name not in introduced and not QUOTED.fullmatch(name.strip("`")):
                found.append((tokens[index], name))
    return found


def _name(sentence: Sentence, token: Token, names: frozenset[str]) -> str | None:
    """Return the name represented by a token: a whole code span, or a proper name listed."""
    for node in sentence.inline_nodes:
        if node.kind == InlineKind.INLINE_CODE and node.span.overlaps(token.source_span):
            return node.text
    return token.text if token.text in names else None


def _has_kind(tokens: list[Token], index: int, named: dict[int, str]) -> bool:
    """Whether the kind of a name is given around it, or around the names coordinated with it."""
    first = _end_of_series(tokens, index, named, -1)
    last = _end_of_series(tokens, index, named, 1)
    after = last + 1
    if after < len(tokens):
        if tokens[after].text in INTRODUCERS:
            return True
        if tokens[after].pos in KIND_TAGS and tokens[last].dep in MODIFIERS:
            return True
    before = first - 1
    if before >= 0 and tokens[before].text == "(":
        before -= 1
    if before < 0:
        return False
    if tokens[before].text in INTRODUCERS or lemma(tokens[before]) == "be":
        return True  # listed after its kind, or stated as the value of the subject
    if tokens[before].text.lower() == "including":
        return True
    if tokens[before].text.lower() == "as" and before and tokens[before - 1].text.lower() == "such":
        return True
    if tokens[before].text == "," and before:
        # an apposition closed by a mark follows the noun named by it
        closed = after == len(tokens) or tokens[after].text in CLOSERS
        return closed and tokens[before - 1].pos in KIND_TAGS
    return tokens[before].pos not in BARE_TAGS and tokens[before].text[:1].isalnum()


def _end_of_series(tokens: list[Token], index: int, named: dict[int, str], step: int) -> int:
    """Return the farthest name coordinated with the name at ``index``, in one direction."""
    end = index
    position = index + step
    while 0 <= position < len(tokens):
        if position in named:
            end = position
        elif tokens[position].text.lower() not in JOINERS:
            break
        position += step
    return end


def _names(value: object) -> frozenset[str]:
    """Return the proper names of the option, which must be a list of words.

    Examples
    --------
    >>> _names("Chromata")
    Traceback (most recent call last):
    ...
    ValueError: Rule option 'names' must be a list of words
    """
    if not isinstance(value, (list, tuple)) or not all(isinstance(item, str) for item in value):
        raise ValueError("Rule option 'names' must be a list of words")
    return frozenset(value)


def register(registry) -> None:
    """Register.

    Parameters
    ----------
    registry : object
        Rule registry used to resolve implementations.
    """
    registry.add(ComponentKindRule)
