"""Projection of the prose strings of a structured source to a Markdown document.

A YAML file, a Python module or a commit message holds prose in its values, comments, docstrings
and message body. Merismos locates the comments, the docstrings, the subject and the body of a
commit message, and the frontmatter of a Markdown document, each with its map to the source.

Each string is written as one paragraph of a Markdown projection, separated from the next by a
blank line, so that two strings on consecutive source lines never merge into one sentence. The
projection records the source line of each of its lines and the kind of each string. The kind of a
string fixes the form required of it.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Sequence

import yaml
from anagraphe_read import PointerError, from_pointer
from merismos import DecodedString, MerismosError, Region, Segmentation, segment

from hermeneia.document.model import FieldKind, FieldString, SourceKind

#: Suffixes of the structured sources, by kind.
SUFFIXES = {
    ".yml": SourceKind.YAML,
    ".yaml": SourceKind.YAML,
    ".py": SourceKind.PYTHON,
    ".md": SourceKind.MARKDOWN,
    ".markdown": SourceKind.MARKDOWN,
}
#: File names of a commit message, as git and editors write it.
COMMIT_NAMES = frozenset({"COMMIT_EDITMSG", "MERGE_MSG", "TAG_EDITMSG"})
#: Keys of a YAML value read as a label: a short noun phrase without a final period.
LABEL_KEYS = frozenset({"name", "title", "label", "heading", "alias", "aliases"})
#: Numpydoc sections holding no prose, skipped whole.
SKIPPED_SECTIONS = frozenset({"examples", "see also", "references"})
#: Numpydoc sections whose entries open on a specification line followed by a description.
ENTRY_SECTIONS = frozenset(
    {
        "parameters",
        "other parameters",
        "returns",
        "yields",
        "receives",
        "raises",
        "warns",
        "attributes",
    }
)
#: A comment holding commented-out code or data rather than prose.
CODE_COMMENT_RE = re.compile(
    r"^(?:[\w.\[\]\"'-]+\s*[:=(]|[-*]\s+\w+:|[{\[(<]|!|noqa|type:|pragma|pylint:|fmt:)"
)
#: A string holding prose: at least three words, one of them alphabetic and longer than two letters.
WORDS_RE = re.compile(r"[A-Za-z]{3,}")


@dataclass
class Projection:
    """A structured source projected to Markdown.

    Parameters
    ----------
    markdown : str
        The projection, one paragraph per string.
    line_map : tuple[int, ...]
        Source line of each line of the projection.
    fields : tuple[FieldString, ...]
        The strings, with their kind and their lines.
    """

    markdown: str = ""
    line_map: tuple[int, ...] = ()
    fields: tuple[FieldString, ...] = ()


@dataclass
class _Builder:
    """Accumulate the paragraphs of a projection."""

    lines: list[str] = field(default_factory=list)
    line_map: list[int] = field(default_factory=list)
    fields: list[FieldString] = field(default_factory=list)

    def add(
        self,
        kind: FieldKind,
        key: str | None,
        text_lines: list[str],
        source_line: int | Sequence[int],
    ) -> None:
        """Append one string as a paragraph, after a blank separating line.

        The source line of each line of the string is given, or the first one for a string whose
        lines follow each other in the source.
        """
        cleaned = [line.strip() for line in text_lines]
        while cleaned and not cleaned[-1]:
            cleaned.pop()
        if not cleaned or not _is_prose(" ".join(cleaned)):
            return
        lines = (
            [source_line + offset for offset in range(len(cleaned))]
            if isinstance(source_line, int)
            else list(source_line)
        )
        if self.lines:
            self.lines.append("")
            self.line_map.append(lines[0])
        start = len(self.lines) + 1
        for offset, text in enumerate(cleaned):
            self.lines.append(text)
            self.line_map.append(lines[offset])
        self.fields.append(FieldString(kind, key, " ".join(cleaned), start, lines[0]))

    def build(self) -> Projection:
        """Return the projection."""
        markdown = "\n".join(self.lines) + ("\n" if self.lines else "")
        return Projection(markdown, tuple(self.line_map), tuple(self.fields))


def source_kind(path: Path) -> SourceKind | None:
    """Return the kind of a source file, or None for a file holding no analyzable prose.

    Examples
    --------
    >>> source_kind(Path("config/checks.yaml")).value
    'yaml'
    >>> source_kind(Path(".git/COMMIT_EDITMSG")).value
    'commit'
    >>> source_kind(Path("figure.png")) is None
    True
    """
    if path.name in COMMIT_NAMES or path.suffix == ".commit":
        return SourceKind.COMMIT
    return SUFFIXES.get(path.suffix.lower())


def project(kind: SourceKind, source: str) -> Projection:
    """Project the prose strings of a structured source to Markdown.

    Parameters
    ----------
    kind : SourceKind
        Kind of the source; a Markdown source is returned unchanged.
    source : str
        Text of the source.

    Returns
    -------
    Projection
        The projection, its line map and its strings.
    """
    if kind == SourceKind.MARKDOWN:
        return Projection(markdown=source)
    builder = _Builder()
    if kind == SourceKind.YAML:
        _project_yaml(source, builder)
    elif kind == SourceKind.PYTHON:
        _project_python(source, builder)
    else:
        _project_commit(source, builder)
    return builder.build()


def project_frontmatter(source: str, keys: frozenset[str]) -> Projection:
    """Project the values of selected keys of the YAML frontmatter of a Markdown document.

    The body of the document is analysed as Markdown. Its frontmatter holds data, except for the
    keys whose values a project writes as prose, such as a purpose. Those values are projected like
    the values of a YAML source, located on their lines of the document.

    Parameters
    ----------
    source : str
        Text of the Markdown document.
    keys : frozenset[str]
        Keys of the frontmatter holding prose.

    Returns
    -------
    Projection
        The projection of the selected values, empty when the document has no frontmatter.

    Examples
    --------
    >>> text = '---\\nrole: note\\npurpose: "fixes the settings read by the checkers"\\n---\\n# Note\\n'
    >>> [(f.key, f.source_line) for f in project_frontmatter(text, frozenset({"purpose"})).fields]
    [('purpose', 3)]
    """
    if not keys:
        return Projection()
    frontmatter = segment(source, "markdown").select(["frontmatter"])
    content = frontmatter[0].content if frontmatter else None
    if content is None:
        return Projection()
    builder = _Builder()
    offset = source.count("\n", 0, content.start)
    _project_yaml(source[content.start : content.end], builder, keys=keys, offset=offset)
    return builder.build()


def _is_prose(text: str) -> bool:
    """Whether a string reads as prose rather than as an identifier, a path or a number.

    Examples
    --------
    >>> _is_prose("the terms of a project")
    True
    >>> _is_prose("utils/schemas/index-types")
    False
    """
    if len(text.split()) < 3 or not WORDS_RE.search(text):
        return False
    return not re.fullmatch(r"\[[^\]]*\]\([^)]*\)", text.strip("\"' "))


def _project_yaml(
    source: str, builder: _Builder, keys: frozenset[str] | None = None, offset: int = 0
) -> None:
    """Project the comments and the string values of a YAML source, in source order.

    Merismos locates the comments and the string values, each value with the JSON Pointer of its
    node. When ``keys`` is given, only the values held by those keys are projected, without
    comments. The ``offset`` shifts every line, for a YAML block embedded in a longer file. A source
    that does not parse as YAML holds no string.
    """
    try:
        segmentation = segment(source, "yaml")
    except MerismosError:
        return
    entries: list[tuple[int, FieldKind, str | None, list[str], list[int]]] = []
    comments = _yaml_comments(source, segmentation) if keys is None else {}
    block: list[str] = []
    block_start = 0
    for number in range(1, source.count("\n") + 2 if comments else 1):
        full_line, comment = comments.get(number, (False, None))
        if block and (not full_line or not comment):
            entries.append(_entry(block_start, FieldKind.COMMENT, None, block))
            block = []
        if comment is None or not comment or CODE_COMMENT_RE.match(comment):
            continue
        if full_line:
            if not block:
                block_start = number
            block.append(comment)
        else:
            entries.append(_entry(number, FieldKind.COMMENT, None, [comment]))
    if block:
        entries.append(_entry(block_start, FieldKind.COMMENT, None, block))
    documents = _documents(source)
    for region in segmentation.select(["yaml-value"]):
        decoded = region.string
        key = _holding_key(region, documents)
        if decoded is None or not decoded.pieces or (keys is not None and key not in keys):
            continue
        kind = FieldKind.LABEL if key in LABEL_KEYS else FieldKind.VALUE
        if region.attributes.get("style") in {"literal", "folded"}:
            text_lines, lines = decoded.value.split("\n"), _value_lines(decoded, source)
        else:
            text_lines = [decoded.value.replace("\n", " ")]
            lines = [_line_number(source, region.range.start)]
        entries.append((lines[0], kind, key, text_lines, lines))
    for _, kind, key, text_lines, lines in sorted(entries, key=lambda entry: entry[0]):
        builder.add(kind, key, text_lines, [line + offset for line in lines])


def _entry(
    line: int, kind: FieldKind, key: str | None, text_lines: list[str]
) -> tuple[int, FieldKind, str | None, list[str], list[int]]:
    """Return an entry whose lines follow each other in the source from a first line."""
    return line, kind, key, text_lines, list(range(line, line + len(text_lines)))


def _documents(source: str) -> list[Any]:
    """Return the documents of a YAML source, or none when PyYAML cannot construct them."""
    try:
        return list(yaml.safe_load_all(source))
    except yaml.YAMLError:
        return []


def _holding_key(region: Region, documents: list[Any]) -> str | None:
    """Return the key holding a value: the last key of its field path, as Anagraphe reads its pointer.

    The value of a sequence is held by the key of the sequence. A value whose document is not
    constructed, or whose pointer crosses a key of another type than a string, has no key.

    Examples
    --------
    >>> from merismos import Span
    >>> region = Region("yaml-value", Span(9, 12), attributes={"pointer": "/aliases/0"})
    >>> _holding_key(region, [{"aliases": ["the gain"]}])
    'aliases'
    """
    index = region.attributes.get("document", 0)
    if not isinstance(index, int) or not 0 <= index < len(documents):
        return None
    try:
        path = from_pointer(str(region.attributes.get("pointer", "")), documents[index])
    except PointerError:
        return None
    return next((segment for segment in reversed(path) if isinstance(segment, str)), None)


def _yaml_comments(source: str, segmentation: Segmentation) -> dict[int, tuple[bool, str]]:
    """Return the comments of a YAML source by line: whether each fills its line, and its text.

    Merismos locates the comments, so that a ``#`` inside a quoted or block scalar opens none.

    Examples
    --------
    >>> text = "key: 'a # b'  # optional\\n# Settings of the checkers.\\n"
    >>> _yaml_comments(text, segment(text, "yaml"))
    {1: (False, 'optional'), 2: (True, 'Settings of the checkers.')}
    """
    comments: dict[int, tuple[bool, str]] = {}
    for region in segmentation.select(["yaml-comment"]):
        line_start = source.rfind("\n", 0, region.range.start) + 1
        full_line = not source[line_start : region.range.start].strip()
        comments[_line_number(source, region.range.start)] = (full_line, _value(region).strip())
    return comments


def _project_python(source: str, builder: _Builder) -> None:
    """Project the docstrings and the comments of a Python module, in source order.

    Merismos extracts each docstring, dedented as ``inspect.cleandoc`` does, and each comment that
    holds no directive. A module that does not parse holds no string.
    """
    try:
        segmentation = segment(source, "python")
    except MerismosError:
        return
    entries: list[tuple[int, FieldKind, list[str], list[int]]] = []
    for region in segmentation.select(["python-docstring"]):
        decoded = region.string
        if decoded is None or not decoded.pieces:
            continue
        for lines, text_lines in _docstring_paragraphs(
            decoded.value, _value_lines(decoded, source)
        ):
            entries.append((lines[0], FieldKind.DOCSTRING, text_lines, lines))
    block: list[str] = []
    block_lines: list[int] = []
    for region in segmentation.select(["python-comment"]):
        text = _value(region).lstrip("#:").strip()
        line = _line_number(source, region.range.start)
        if CODE_COMMENT_RE.match(text):
            continue
        if block and line != block_lines[-1] + 1:
            entries.append((block_lines[0], FieldKind.CODE_COMMENT, block, block_lines))
            block, block_lines = [], []
        block.append(text)
        block_lines.append(line)
    if block:
        entries.append((block_lines[0], FieldKind.CODE_COMMENT, block, block_lines))
    for _, kind, text_lines, lines in sorted(entries, key=lambda entry: entry[0]):
        builder.add(kind, None, text_lines, lines)


def _docstring_paragraphs(
    docstring: str, source_lines: Sequence[int]
) -> list[tuple[list[int], list[str]]]:
    """Return the prose paragraphs of a numpydoc docstring, each with the source line of each line.

    Section headers, specification lines of entries, doctest lines and the skipped sections are
    left out, whereas the description of each entry is kept.

    Examples
    --------
    >>> text = "Read a file.\\n\\nParameters\\n----------\\npath : Path\\n    File to read.\\n"
    >>> [lines for _, lines in _docstring_paragraphs(text, range(1, 7))]
    [['Read a file.'], ['File to read.']]
    """
    lines = docstring.splitlines()
    paragraphs: list[tuple[list[int], list[str]]] = []
    current: list[str] = []
    current_lines: list[int] = []
    section: str | None = None
    index = 0

    def flush() -> None:
        nonlocal current, current_lines
        if current:
            paragraphs.append((current_lines, current))
        current, current_lines = [], []

    while index < len(lines):
        raw = lines[index]
        text = raw.strip()
        following = lines[index + 1].strip() if index + 1 < len(lines) else ""
        if following and set(following) == {"-"} and text:
            flush()
            section = text.lower()
            index += 2
            continue
        skip = (
            not text
            or text.startswith((">>>", "..."))
            or section in SKIPPED_SECTIONS
            or (section in ENTRY_SECTIONS and not raw.startswith((" ", "\t")))
        )
        if skip:
            flush()
        else:
            current.append(text)
            current_lines.append(source_lines[index])
        index += 1
    flush()
    return paragraphs


def _project_commit(source: str, builder: _Builder) -> None:
    """Project the subject and the body paragraphs of a commit message.

    Merismos reads the subject and the body as git cleans the message: without its comment lines,
    before the scissors line, and without its final block of trailers.
    """
    segmentation = segment(source, "commit")
    for kind, region_kind in (
        (FieldKind.COMMIT_SUBJECT, "commit-subject"),
        (FieldKind.COMMIT_BODY, "commit-body"),
    ):
        for region in segmentation.select([region_kind]):
            decoded = region.string
            if decoded is None or not decoded.pieces:
                continue
            paragraph: list[str] = []
            paragraph_lines: list[int] = []
            value_lines = _value_lines(decoded, source)
            for text, line in zip(decoded.value.split("\n"), value_lines):
                if text.strip():
                    paragraph.append(text)
                    paragraph_lines.append(line)
                    continue
                if paragraph:
                    builder.add(kind, None, paragraph, paragraph_lines)
                paragraph, paragraph_lines = [], []
            if paragraph:
                builder.add(kind, None, paragraph, paragraph_lines)


def _value(region: Region) -> str:
    """Return the decoded string of a region of a structured source."""
    return "" if region.string is None else region.string.value


def _value_lines(decoded: DecodedString, source: str) -> list[int]:
    """Return the source line of each line of a decoded string.

    Examples
    --------
    >>> from merismos import Piece
    >>> decoded = DecodedString("a\\nb", (Piece(0, 6, 1), Piece(2, 12, 1)))
    >>> _value_lines(decoded, "x\\ny\\n  a\\n    b")
    [3, 4]
    """
    lines: list[int] = []
    offset = 0
    for text in decoded.value.split("\n"):
        lines.append(_line_number(source, decoded.to_source(offset)))
        offset += len(text) + 1
    return lines


def _line_number(source: str, offset: int) -> int:
    """Return the line of a source offset, counted from 1."""
    return source.count("\n", 0, offset) + 1
