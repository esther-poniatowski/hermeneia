"""Named term lists, and the word sets that rule options compose from them.

A language pack holds a catalog of term lists. Each list gathers words that share one property,
such as the nouns without a verb of the same sense, or the verbs of speech. A project adds its
own lists to the catalog. An option of a rule composes a word set under three keys:

- ``lists`` names the joined lists;
- ``add`` adds words;
- ``remove`` removes words.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Mapping

#: Form of the name of a term list, such as ``baseless-nouns``.
LIST_NAME_PATTERN = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")

#: Name of the pack list that receives the terms of ``terminology.terms``.
DECLARED_TERMS = "declared-terms"

#: Keys of an option value that composes a word set.
SELECTION_KEYS = ("lists", "add", "remove")


class TermListError(ValueError):
    """Raised on a malformed option value or a malformed catalog of term lists."""


@dataclass(frozen=True)
class TermSelection:
    """The word set of a rule option: named lists, added words and removed words.

    Parameters
    ----------
    lists : tuple[str, ...]
        Names of the joined lists, in the catalog of the language pack or of the project.
    add : frozenset[str]
        Words added to the union of the lists.
    remove : frozenset[str]
        Words removed from the result, added words included.

    Examples
    --------
    >>> catalog = {"speech-verbs": frozenset({"say", "tell"})}
    >>> selection = TermSelection(("speech-verbs",), frozenset({"claim"}), frozenset({"tell"}))
    >>> sorted(selection.resolve(catalog))
    ['claim', 'say']
    """

    lists: tuple[str, ...] = ()
    add: frozenset[str] = frozenset()
    remove: frozenset[str] = frozenset()

    def unknown_lists(self, catalog: Mapping[str, frozenset[str]]) -> tuple[str, ...]:
        """Return the joined lists that the catalog lacks.

        Parameters
        ----------
        catalog : Mapping[str, frozenset[str]]
            Term lists by name.

        Returns
        -------
        tuple[str, ...]
            Unknown names, in the order of ``lists``.
        """
        return tuple(name for name in self.lists if name not in catalog)

    def resolve(self, catalog: Mapping[str, frozenset[str]]) -> frozenset[str]:
        """Return the composed words.

        Parameters
        ----------
        catalog : Mapping[str, frozenset[str]]
            Term lists by name.

        Returns
        -------
        frozenset[str]
            The words of the joined lists and of ``add``, without the words of ``remove``.

        Raises
        ------
        TermListError
            If ``lists`` names a list outside the catalog.
        """
        unknown = self.unknown_lists(catalog)
        if unknown:
            raise TermListError(_unknown_message(unknown, catalog))
        words: frozenset[str] = frozenset().union(*(catalog[name] for name in self.lists))
        return (words | self.add) - self.remove


def parse_selection(raw: object, *, option: str) -> TermSelection:
    """Read the word set that the value of a rule option composes.

    Parameters
    ----------
    raw : object
        A dict whose optional keys ``lists``, ``add`` and ``remove`` hold strings, or None for
        an empty word set.
    option : str
        Name of the option, quoted in the messages.

    Returns
    -------
    TermSelection
        The word set, with lowercase words under ``add`` and ``remove``.

    Raises
    ------
    TermListError
        If the value is not such a dict.

    Examples
    --------
    >>> parse_selection({"lists": ["speech-verbs"], "add": ["Claim"]}, option="terms").add
    frozenset({'claim'})
    """
    if raw is None:
        return TermSelection()
    if not isinstance(raw, Mapping):
        raise TermListError(f"option '{option}' must be a mapping with keys {_keys()}")
    unknown = sorted(str(key) for key in raw if key not in SELECTION_KEYS)
    if unknown:
        raise TermListError(f"option '{option}' takes the keys {_keys()}, not {unknown}")
    return TermSelection(
        lists=tuple(_strings(raw.get("lists"), option=option, key="lists", lower=False)),
        add=frozenset(_strings(raw.get("add"), option=option, key="add", lower=True)),
        remove=frozenset(_strings(raw.get("remove"), option=option, key="remove", lower=True)),
    )


def project_catalog(
    pack_catalog: Mapping[str, frozenset[str]],
    project_lists: Mapping[str, tuple[str, ...]],
    declared_terms: frozenset[str],
) -> dict[str, frozenset[str]]:
    """Return the term lists of a project, beside the catalog of its language pack.

    Parameters
    ----------
    pack_catalog : Mapping[str, frozenset[str]]
        Term lists of the language pack.
    project_lists : Mapping[str, tuple[str, ...]]
        Lists of the key ``term_lists`` of the project configuration.
    declared_terms : frozenset[str]
        Terms of the key ``terminology.terms``, joined to the pack list ``declared-terms``.

    Returns
    -------
    dict[str, frozenset[str]]
        The project lists, with lowercase words, and the list ``declared-terms``.

    Raises
    ------
    TermListError
        If a project list takes the name of a pack list.
    """
    taken = sorted(name for name in project_lists if name in pack_catalog)
    if taken:
        raise TermListError(f"term_lists redefines the lists {taken} of the language pack")
    lists = {
        name: frozenset(term.lower() for term in terms) for name, terms in project_lists.items()
    }
    declared = pack_catalog.get(DECLARED_TERMS, frozenset())
    lists[DECLARED_TERMS] = declared | frozenset(term.lower() for term in declared_terms)
    return lists


def _strings(raw: object, *, option: str, key: str, lower: bool) -> list[str]:
    """Return the strings under one key of an option value."""
    if raw is None:
        return []
    if isinstance(raw, str) or not isinstance(raw, (list, tuple)):
        raise TermListError(f"option '{option}' key '{key}' must be a list of strings")
    if not all(isinstance(item, str) for item in raw):
        raise TermListError(f"option '{option}' key '{key}' must be a list of strings")
    return [item.strip().lower() if lower else item.strip() for item in raw]


def _keys() -> str:
    """Return the three keys of an option value, quoted for a message."""
    return ", ".join(f"'{key}'" for key in SELECTION_KEYS)


def _unknown_message(unknown: tuple[str, ...], catalog: Mapping[str, frozenset[str]]) -> str:
    """Return the message that names the unknown lists."""
    return f"unknown term lists {list(unknown)}; the catalog holds {sorted(catalog)}"
