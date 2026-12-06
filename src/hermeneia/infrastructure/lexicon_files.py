"""Terms of a project, read from the files declaring them.

A project names its own quantities and objects with nouns shaped like process nouns, such as
"finding" or "violation", and the nominalization rule exempts the declared terms. Reading the terms
from the files declaring them, such as glossaries, keeps a single list of terms.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any, Iterable

import yaml
from anagraphe_read import match_nodes, parse_field_path_pattern

from hermeneia.config.schema import TerminologyConfig


def load_terms(config: TerminologyConfig, base: Path) -> frozenset[str]:
    """Return the lowercase terms listed in a configuration and in its files.

    The field-path pattern of each file names its terms, as Anagraphe matches it.

    Parameters
    ----------
    config : TerminologyConfig
        Terminology block of the project configuration.
    base : Path
        Directory against which the globs of the files resolve.

    Returns
    -------
    frozenset[str]
        The terms, lowercased.
    """
    terms = {term.lower() for term in config.terms}
    for entry in config.files:
        pattern = parse_field_path_pattern(entry.select)
        for path in sorted(base.glob(entry.path)):
            data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
            for _, node in match_nodes(pattern, data):
                terms.update(str(value).lower() for value in _values(node))
    return frozenset(term for term in terms if term)


def _values(node: Any) -> Iterable[Any]:
    """Yield the terms held by a node: its items for a sequence, the node itself otherwise.

    Examples
    --------
    >>> list(_values(["finding", "violation"])), list(_values("gain"))
    (['finding', 'violation'], ['gain'])
    """
    return node if isinstance(node, list) else (node,)
