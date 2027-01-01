"""Files that Hermeneia could not analyze, each reported as a target of the findings profile.

The findings profile of Elenchos reserves the namespace ``target/`` of the rules for a target left
unanalyzed, and keeps the run complete when the repair lies in the target. A file is unanalyzed for
one of two reasons, each with its own repair:

- ``unreadable-file``: the file cannot be read as UTF-8 text;
- ``unparsable-file``: a structured source, such as a YAML file, a YAML frontmatter or a Python
  module, does not parse, so its strings cannot be projected.

A failure whose repair lies in Hermeneia, such as a rule that raises, stays an operational
diagnostic, which makes the run incomplete.

Examples
--------
>>> from pathlib import Path
>>> UnanalyzedTarget(Path("notes/a.yml"), UNPARSABLE_FILE, "yaml: line 2").rule_id
'target/unparsable-file'
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from pathlib import Path

TARGET_NAMESPACE = "target"
"""The leading component that the findings profile reserves for the rules of a target."""

UNREADABLE_FILE = "unreadable-file"
"""The reason of a file that cannot be read as UTF-8 text."""

UNPARSABLE_FILE = "unparsable-file"
"""The reason of a structured source that does not parse."""

REASONS: Mapping[str, str] = {
    UNREADABLE_FILE: "The file can be read as UTF-8 text.",
    UNPARSABLE_FILE: (
        "The structured source parses, so that the strings of a YAML file, a YAML frontmatter or "
        "a Python module can be projected."
    ),
}
"""The requirement that each reason states of a file, as the description of its rule."""


@dataclass(frozen=True)
class UnanalyzedTarget:
    """A file that Hermeneia could not analyze, with the reason and the error that stopped it.

    Parameters
    ----------
    path : Path
        The file.
    reason : str
        One key of :data:`REASONS`.
    message : str
        The error of the reader or of the parser.
    """

    path: Path
    reason: str
    message: str

    def __post_init__(self) -> None:
        if self.reason not in REASONS:
            raise ValueError(f"unknown reason of an unanalyzed target: {self.reason}")

    @property
    def rule_id(self) -> str:
        """Return the rule of the target, ``target/<reason>``."""
        return f"{TARGET_NAMESPACE}/{self.reason}"
