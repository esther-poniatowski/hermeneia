"""Rule asking whether the name of a component stands beside the noun of its kind."""

from __future__ import annotations

import re

from hermeneia.document.model import Block, BlockKind, InlineKind, Sentence, Token
from hermeneia.rules.base import AnnotatedRule, Severity
from hermeneia.rules.clauses import PROSE_BLOCKS, clause_metadata, finding, lemma

#: Blocks scanned: a heading may also name a component.
NAMING_BLOCKS = PROSE_BLOCKS | {BlockKind.HEADING}
#: Parts of speech that leave the kind of the next name unstated: articles, prepositions, verbs,
#: conjunctions, particles, pronouns and adverbs.
BARE_TAGS = frozenset({"DET", "ADP", "VERB", "AUX", "CCONJ", "SCONJ", "PART", "PRON", "ADV"})
#: Parts of speech of a noun naming a kind. The parser may read such a noun as an adjective.
KIND_TAGS = frozenset({"NOUN", "PROPN"})
#: Dependency labels of a name placed before the noun of its kind, as in "the `x` command".
MODIFIERS = frozenset({"compound", "nmod", "amod", "nummod", "poss"})
#: Tokens joining coordinated names, which share the noun of their kind.
JOINERS = frozenset({",", "and", "or", "nor", "/"})
#: Marks after which a name is listed or defined, so that the text before them gives its kind.
INTRODUCERS = frozenset({":", "—", "–"})
#: Marks closing an apposition.
CLOSERS = frozenset({",", ".", ";", ")"})
#: A code span quoting a command line, an expression, a string, a number or a closed value.
QUOTED = re.compile(r".*\s.*|[\"'].*[\"']|[-+]?[\d.]+|true|false|null|none", re.IGNORECASE)


class ComponentKindRule(AnnotatedRule):
    """Report the name of a component that no noun of its kind accompanies.

    In "The environment ``rubric`` replaces ``graderubric``", the reader cannot tell the kind of the
    second name. The noun should stand beside it: "the environment ``graderubric``". A name is a
    code span, or a proper name listed by the option ``names``, such as the name of a tool.

    Three constructions admit the name alone: a container giving the kind, such as a list, a table
    cell holding the name only, or a plural noun; a name repeated in a paragraph that has already
    given its kind; and a code span quoting a command line, an expression or a value. A finding is a
    question, since the scan reads the words around the name and not the object that it denotes.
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
                            f"Name without its kind: check that the reader can tell what {name} is.",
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
            continue  # the name stands alone: its column or its list gives the kind
        for index, name in named.items():
            if _has_kind(tokens, index, named):
                introduced.add(name)
            elif name not in introduced and not QUOTED.fullmatch(name.strip("`")):
                found.append((tokens[index], name))
    return found


def _name(sentence: Sentence, token: Token, names: frozenset[str]) -> str | None:
    """Return the name that a token stands for: a whole code span, or a proper name listed."""
    for node in sentence.inline_nodes:
        if node.kind == InlineKind.INLINE_CODE and node.span.overlaps(token.source_span):
            return node.text
    return token.text if token.text in names else None


def _has_kind(tokens: list[Token], index: int, named: dict[int, str]) -> bool:
    """Whether the words around a name, or around the names coordinated with it, give its kind."""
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
        # an apposition closed by a mark follows the noun that it names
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
