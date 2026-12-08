"""Tests of the regions taken from Merismos.

Merismos locates the code spans, the formulas, the link destinations, the callouts and the
frontmatter of a Markdown source, and the prose strings of a structured source. Each test states
one reading of Merismos that the parser and the projection must keep.
"""

from __future__ import annotations

from hermeneia.document.markdown import MarkdownDocumentParser
from hermeneia.document.model import BlockKind, FieldKind, InlineKind, SourceKind
from hermeneia.document.parser import ParseRequest
from hermeneia.document.structured import project


def _parse(language_pack, source: str):
    return MarkdownDocumentParser(language_pack).parse(ParseRequest(source=source))


def _nodes(document, kind: InlineKind):
    return [
        node
        for block in document.iter_blocks()
        for sentence in block.sentences
        for node in sentence.inline_nodes
        if node.kind == kind
    ]


def test_a_dollar_before_a_space_opens_no_formula(language_pack) -> None:
    document = _parse(language_pack, "The sign $ x$ stays literal, whereas $y$ varies.\n")
    assert [node.text for node in _nodes(document, InlineKind.INLINE_MATH)] == ["$y$"]


def test_a_formula_after_escapes_keeps_its_source_offsets(language_pack) -> None:
    source = "Tables of $M_{K}\\{0,1\\}$ cells hold $x$ values.\n"
    document = _parse(language_pack, source)
    nodes = _nodes(document, InlineKind.INLINE_MATH)
    last = source.index("$x$")
    assert [(node.span.start, node.span.end) for node in nodes] == [(10, 24), (last, last + 3)]
    assert [node.text for node in nodes] == ["$M_{K}{0,1}$", "$x$"]


def test_a_link_destination_is_located_without_its_title(language_pack) -> None:
    source = 'See [the guide](docs/guide.md "Guide") for details.\n'
    document = _parse(language_pack, source)
    (target,) = _nodes(document, InlineKind.LINK_TARGET)
    assert target.text == "docs/guide.md"
    assert source[target.span.start : target.span.end] == "docs/guide.md"


def test_a_lowercase_callout_with_a_fold_sign_opens_an_admonition(language_pack) -> None:
    document = _parse(language_pack, "> [!note]- Title of the note.\n")
    admonition = next(document.iter_blocks())
    assert admonition.kind == BlockKind.ADMONITION
    assert admonition.metadata == {"label": "note"}
    (sentence,) = [s for block in document.iter_blocks() for s in block.sentences]
    assert sentence.source_text == "Title of the note."


def test_a_closed_formula_in_a_list_item_forms_a_block(language_pack) -> None:
    document = _parse(language_pack, "- item\n\n  $$\n  x = 1\n  $$\n")
    kinds = [block.kind for block in document.iter_blocks()]
    assert BlockKind.DISPLAY_MATH in kinds


def test_an_unclosed_formula_stays_in_its_paragraph(language_pack) -> None:
    document = _parse(language_pack, "Text.\n\n$$\nx = 1\n")
    kinds = [block.kind for block in document.iter_blocks()]
    assert BlockKind.DISPLAY_MATH not in kinds
    assert kinds.count(BlockKind.PARAGRAPH) == 2


def test_a_table_cell_masks_its_formulas_and_link_destinations(language_pack) -> None:
    source = "| a | b |\n| --- | --- |\n| a | Let $I$ follow [the bound](note.md#^bound). |\n"
    document = _parse(language_pack, source)
    cell = [block for block in document.iter_blocks() if block.kind == BlockKind.TABLE_CELL][-1]
    assert [s.source_text for s in cell.sentences] == ["Let $I$ follow the bound."]
    masked = [source[span.start : span.end] for span in document.source_lines[2].excluded_spans]
    assert masked == ["$I$", "note.md#^bound"]


def test_a_table_cell_is_located_after_the_cells_before_it(language_pack) -> None:
    source = "| a | b | c |\n| --- | --- | --- |\n| $x$ | [[n\\|x]] | x |\n"
    document = _parse(language_pack, source)
    cells = [block for block in document.iter_blocks() if block.kind == BlockKind.TABLE_CELL]
    starts = [node.span.start for cell in cells[3:] for node in cell.inline_nodes]
    row = source.index("| $x$")
    assert starts == [row + 2, row + 8, row + 19]


def test_a_hash_inside_a_block_scalar_opens_no_comment() -> None:
    projection = project(SourceKind.YAML, "note: |\n  a value holding # inside of its text\n")
    assert [(field.kind, field.text) for field in projection.fields] == [
        (FieldKind.VALUE, "a value holding # inside of its text")
    ]


def test_an_indented_docstring_leaves_out_its_entry_lines() -> None:
    source = '''\
def read(path):
    """Read a file from the disk.

    Parameters
    ----------
    path : Path
        File to read from the disk.
    """
'''
    projection = project(SourceKind.PYTHON, source)
    assert [(field.text, field.source_line) for field in projection.fields] == [
        ("Read a file from the disk.", 2),
        ("File to read from the disk.", 7),
    ]


def test_a_commit_body_keeps_a_line_shaped_like_a_trailer() -> None:
    source = (
        "Read the regions of the parser\n\n"
        "Note: the body keeps this line of prose.\n\n"
        "Signed-off-by: A Person <a@example.org>\n"
    )
    projection = project(SourceKind.COMMIT, source)
    assert [(field.kind, field.text, field.source_line) for field in projection.fields] == [
        (FieldKind.COMMIT_SUBJECT, "Read the regions of the parser", 1),
        (FieldKind.COMMIT_BODY, "Note: the body keeps this line of prose.", 3),
    ]


def test_a_yaml_value_is_held_by_the_last_key_of_its_field_path() -> None:
    source = "aliases: [the gain of the loop]\nterms:\n  - {gloss: the drive of a unit}\n"
    projection = project(SourceKind.YAML, source)
    assert [(field.kind, field.key, field.source_line) for field in projection.fields] == [
        (FieldKind.LABEL, "aliases", 1),
        (FieldKind.VALUE, "gloss", 3),
    ]


def test_the_lines_of_a_folded_value_map_to_their_source_lines() -> None:
    source = "note: >\n  a folded value of the note\n\n  holding a second paragraph\n"
    projection = project(SourceKind.YAML, source)
    assert projection.line_map == (2, 4)
