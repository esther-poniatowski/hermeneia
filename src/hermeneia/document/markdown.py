"""Markdown-it-backed parser into the Hermeneia document IR.

markdown-it parses the blocks, whereas Merismos locates the regions: the frontmatter, the display
formulas, the callouts, and the code, mathematics and link destinations inside a paragraph, a
heading or a table cell.
"""

from __future__ import annotations

from dataclasses import dataclass
from itertools import count
import re
import string
from markdown_it import MarkdownIt
from markdown_it.token import Token as MarkdownToken
from merismos import Region

from hermeneia.document.indexes import DocumentIndexes, build_document_indexes
from hermeneia.document.math_blocks import (
    DISPLAY_BLOCKS_KEY,
    MATH_BLOCK_TOKEN,
    enable_display_math,
)
from hermeneia.document.model import (
    Block,
    BlockKind,
    Document,
    InlineKind,
    InlineNode,
    Sentence,
    Span,
)
from hermeneia.document.parser import DocumentParser, ParseRequest
from hermeneia.document.projection import ProjectionSettings, build_projection
from hermeneia.document.regions import (
    CODE_KIND,
    DESTINATION_KIND,
    DISPLAY_MATH_KIND,
    INLINE_MATH_KIND,
    LINK_KIND,
    SourceRegions,
    callout_at,
    is_closed,
    paragraph_regions,
    source_regions,
)
from hermeneia.document.source_view import build_source_lines
from hermeneia.language.base import LanguagePack

FOOTNOTE_RE = re.compile(r"^\s*\[\^([^\]]+)\]:\s*")
SENTENCE_SPLIT_RE = re.compile(r"(?<=[.!?])\s+(?=[A-Z(])")
HTML_BREAK_RE = re.compile(r"<br\s*/?>", re.IGNORECASE)


@dataclass(frozen=True)
class VisibleBuffer:
    """Visiblebuffer."""

    text: str
    source_offsets: tuple[int | None, ...]
    special_spans: tuple["InlineSpan", ...]


@dataclass(frozen=True)
class InlineSpan:
    """Inlinespan."""

    kind: InlineKind
    start: int
    end: int
    span: Span
    text: str


class MarkdownDocumentParser(DocumentParser):
    """Parse markdown into the shared block/inline document IR.

    Parameters
    ----------
    language_pack : LanguagePack
        Input value for ``language_pack``.
    """

    def __init__(self, language_pack: LanguagePack) -> None:
        """Initialize the instance."""
        self._language_pack = language_pack
        self._projection_settings = ProjectionSettings(
            heavy_math_masking_ratio=language_pack.preprocessing.heavy_math_masking_ratio,
            symbol_dense_threshold=language_pack.preprocessing.symbol_dense_threshold,
            fragment_token_threshold=language_pack.preprocessing.fragment_token_threshold,
            code_dominant_ratio=language_pack.preprocessing.code_dominant_ratio,
        )
        self._markdown = enable_display_math(MarkdownIt("commonmark").enable("table"))

    def parse(self, request: ParseRequest) -> Document:
        """Parse.

        Parameters
        ----------
        request : ParseRequest
            Structured request object for this operation.

        Returns
        -------
        Document
            Resulting value produced by this call.
        """
        source = request.source
        line_starts = _line_starts(source)
        regions = source_regions(source)
        front_matter_lines = regions.frontmatter_lines
        tokens = self._markdown.parse(source, {DISPLAY_BLOCKS_KEY: regions.display_blocks})
        block_counter = count()
        sentence_counter = count()
        row_cursors: dict[int, int] = {}
        cursor = 0
        roots: list[Block] = []
        stack: list[Block] = []

        while cursor < len(tokens):
            token = tokens[cursor]
            if _token_in_line_range(token, front_matter_lines):
                cursor += 1
                continue
            if token.type in {
                "bullet_list_open",
                "ordered_list_open",
                "blockquote_open",
                "table_open",
                "tr_open",
            }:
                block_kind, metadata = _container_kind(token)
                block = Block(
                    id=_block_id(block_counter),
                    kind=block_kind,
                    span=_token_span(token, source, line_starts),
                    metadata=metadata,
                )
                _append_block(roots, stack, block)
                stack.append(block)
                cursor += 1
                continue
            if token.type in {
                "bullet_list_close",
                "ordered_list_close",
                "blockquote_close",
                "table_close",
                "tr_close",
            }:
                if stack:
                    stack.pop()
                cursor += 1
                continue
            if token.type == "list_item_open":
                block = Block(
                    id=_block_id(block_counter),
                    kind=BlockKind.LIST_ITEM,
                    span=_token_span(token, source, line_starts),
                )
                _append_block(roots, stack, block)
                stack.append(block)
                cursor += 1
                continue
            if token.type == "list_item_close":
                if stack:
                    stack.pop()
                cursor += 1
                continue
            if token.type in {"thead_open", "tbody_open"}:
                cursor += 1
                continue
            if token.type in {"thead_close", "tbody_close"}:
                cursor += 1
                continue
            if token.type in {"th_open", "td_open"}:
                block = self._build_table_cell(
                    token=tokens[cursor],
                    inline_token=tokens[cursor + 1],
                    _close_token=tokens[cursor + 2],
                    source=source,
                    line_starts=line_starts,
                    block_counter=block_counter,
                    sentence_counter=sentence_counter,
                    row_cursors=row_cursors,
                )
                _append_block(roots, stack, block)
                cursor += 3
                continue
            if token.type == "heading_open":
                block = self._build_leaf_block(
                    kind=BlockKind.HEADING,
                    open_token=tokens[cursor],
                    inline_token=tokens[cursor + 1],
                    _close_token=tokens[cursor + 2],
                    source=source,
                    line_starts=line_starts,
                    block_counter=block_counter,
                    sentence_counter=sentence_counter,
                    metadata={"level": int(token.tag[1])},
                    container_kinds=tuple(parent.kind for parent in stack),
                    regions=regions,
                )
                _append_block(roots, stack, block)
                cursor += 3
                continue
            if token.type == "paragraph_open":
                block = self._build_leaf_block(
                    kind=BlockKind.PARAGRAPH,
                    open_token=tokens[cursor],
                    inline_token=tokens[cursor + 1],
                    _close_token=tokens[cursor + 2],
                    source=source,
                    line_starts=line_starts,
                    block_counter=block_counter,
                    sentence_counter=sentence_counter,
                    container_kinds=tuple(parent.kind for parent in stack),
                    regions=regions,
                )
                self._normalize_container(block, stack)
                _append_block(roots, stack, block)
                cursor += 3
                continue
            if token.type == MATH_BLOCK_TOKEN:
                block = Block(
                    id=_block_id(block_counter),
                    kind=BlockKind.DISPLAY_MATH,
                    span=_token_span(token, source, line_starts),
                    metadata={"content": token.content.strip()},
                )
                _append_block(roots, stack, block)
                cursor += 1
                continue
            if token.type == "fence":
                block = Block(
                    id=_block_id(block_counter),
                    kind=BlockKind.CODE_BLOCK,
                    span=_token_span(token, source, line_starts),
                    metadata={"info": token.info, "content": token.content},
                )
                _append_block(roots, stack, block)
                cursor += 1
                continue
            cursor += 1

        document = Document(
            blocks=roots,
            source_lines=[],
            indexes=DocumentIndexes(
                sections=[],
                sentences=(),
                math_block_ids=(),
                code_block_ids=(),
                term_first_use={},
                symbol_first_use={},
                support_signals=[],
            ),
            source=source,
            path=request.path,
            source_kind=request.source_kind,
            fields=request.fields,
            line_map=request.line_map,
        )
        document.indexes = build_document_indexes(
            document,
            self._language_pack.lexicons.contrast_markers,
            self._language_pack.lexicons.definitional_markers,
        )
        document.source_lines = build_source_lines(source, roots)
        return document

    def _build_leaf_block(
        self,
        kind: BlockKind,
        open_token: MarkdownToken,
        inline_token: MarkdownToken,
        _close_token: MarkdownToken,
        source: str,
        line_starts: list[int],
        block_counter: count[int],
        sentence_counter: count[int],
        metadata: dict[str, object] | None = None,
        container_kinds: tuple[BlockKind, ...] = (),
        regions: SourceRegions | None = None,
    ) -> Block:
        """Build leaf block."""
        block_span = _token_span(open_token, source, line_starts)
        raw_segment = source[block_span.start : block_span.end]
        inline = paragraph_regions(
            source, _content_line_spans(source, line_starts, open_token, inline_token)
        )
        buffer = _visible_buffer(raw_segment, block_span.start, inline_token, inline, line_starts)
        block_metadata = dict(metadata or {})
        block_kind = kind

        if kind == BlockKind.PARAGRAPH and BlockKind.BLOCK_QUOTE in container_kinds and regions:
            stripped = _strip_callout(buffer, regions, source, block_span.start_line - 1)
            if stripped is not None:
                block_metadata["admonition_label"], buffer = stripped

        raw_stripped = raw_segment.strip()
        if kind == BlockKind.PARAGRAPH and _is_whole_formula(inline, buffer):
            block_kind = BlockKind.DISPLAY_MATH
            block_metadata["content"] = raw_stripped
        elif kind == BlockKind.PARAGRAPH:
            footnote_match = FOOTNOTE_RE.match(buffer.text)
            if footnote_match is not None:
                block_kind = BlockKind.FOOTNOTE
                buffer = _strip_prefix(buffer, footnote_match.end())
                block_metadata["label"] = footnote_match.group(1)

        sentences = (
            []
            if block_kind == BlockKind.DISPLAY_MATH
            else _build_sentences(
                block_kind,
                buffer,
                line_starts,
                sentence_counter,
                self._projection_settings,
                container_kinds=container_kinds,
            )
        )
        inline_nodes = _inline_nodes_from_buffer(buffer, line_starts)
        return Block(
            id=_block_id(block_counter),
            kind=block_kind,
            span=block_span,
            children=[],
            sentences=sentences,
            inline_nodes=inline_nodes,
            metadata=block_metadata,
        )

    def _build_table_cell(
        self,
        token: MarkdownToken,
        inline_token: MarkdownToken,
        _close_token: MarkdownToken,
        source: str,
        line_starts: list[int],
        block_counter: count[int],
        sentence_counter: count[int],
        row_cursors: dict[int, int],
    ) -> Block:
        """Build a table cell, whose code spans, formulas and link destinations come from Merismos.

        The content of the cell is located on its row after the cells before it, and its inline
        regions are read as those of a paragraph of one line.
        """
        row_map = inline_token.map or token.map
        line_index = (row_map or [0, 1])[0]
        row_start = line_starts[line_index]
        row_text = source.splitlines(keepends=True)[line_index]
        start_column, end_column = _cell_columns(
            row_text, inline_token.content, row_cursors.get(line_index, 0)
        )
        row_cursors[line_index] = end_column
        start_offset, end_offset = row_start + start_column, row_start + end_column
        inline = (
            paragraph_regions(source, [(start_offset, end_offset)])
            if end_offset > start_offset
            else ()
        )
        buffer = _visible_buffer(
            source[start_offset:end_offset],
            start_offset,
            inline_token,
            inline,
            line_starts,
            html_breaks=True,
        )
        sentences = _build_sentences(
            BlockKind.TABLE_CELL,
            buffer,
            line_starts,
            sentence_counter,
            self._projection_settings,
        )
        inline_nodes = _inline_nodes_from_buffer(buffer, line_starts)
        return Block(
            id=_block_id(block_counter),
            kind=BlockKind.TABLE_CELL,
            span=_token_span(inline_token, source, line_starts),
            sentences=sentences,
            inline_nodes=inline_nodes,
        )

    def _normalize_container(self, block: Block, stack: list[Block]) -> None:
        """Normalize container."""
        if not stack:
            return
        parent = stack[-1]
        if parent.kind == BlockKind.BLOCK_QUOTE:
            label = block.metadata.get("admonition_label")
            if isinstance(label, str) and label:
                parent.kind = BlockKind.ADMONITION
                parent.metadata = {"label": label}
                block.metadata = {
                    key: value for key, value in block.metadata.items() if key != "admonition_label"
                }


def _visible_buffer(
    raw_segment: str,
    segment_start: int,
    inline_token: MarkdownToken,
    regions: tuple[Region, ...],
    line_starts: list[int],
    html_breaks: bool = False,
) -> VisibleBuffer:
    """Build the visible text of a block from its markdown-it children, and locate its regions.

    The text comes from markdown-it, whereas the code spans, the formulas and the link destinations
    come from the inline regions of Merismos, mapped onto the text through the source offsets. An
    HTML break such as ``<br>`` stays in the text when ``html_breaks`` holds, so that a table cell
    splits on it.
    """
    children = inline_token.children or []
    if not children:
        source_offsets = tuple(segment_start + index for index in range(len(inline_token.content)))
        return VisibleBuffer(
            text=inline_token.content, source_offsets=source_offsets, special_spans=()
        )

    output: list[str] = []
    offsets: list[int | None] = []
    cursor = 0
    pending_link_close = False

    for child in children:
        if child.type == "text":
            found = raw_segment.find(child.content, cursor)
            aligned = None if found >= 0 else _align_escaped(raw_segment, child.content, cursor)
            if aligned is not None:
                output.extend(child.content)
                offsets.extend(segment_start + position for position in aligned)
                cursor = aligned[-1] + 1
                continue
            if found < 0:
                found = raw_segment.find(child.content)
            if found < 0:
                found = cursor
            for index, char in enumerate(child.content):
                output.append(char)
                offsets.append(segment_start + found + index)
            cursor = found + len(child.content)
            continue
        if child.type == "softbreak":
            newline = raw_segment.find("\n", cursor)
            output.append(" ")
            offsets.append(None if newline < 0 else segment_start + newline)
            cursor = newline + 1 if newline >= 0 else cursor
            continue
        if child.type == "hardbreak":
            output.append(" ")
            offsets.append(None)
            continue
        if child.type == "html_inline" and html_breaks and HTML_BREAK_RE.fullmatch(child.content):
            found = raw_segment.find(child.content, cursor)
            if found >= 0:
                output.extend(child.content)
                offsets.extend(segment_start + found + index for index in range(len(child.content)))
                cursor = found + len(child.content)
            continue
        if child.type == "code_inline":
            markup = child.markup or "`"
            raw_text = f"{markup}{child.content}{markup}"
            found = raw_segment.find(raw_text, cursor)
            if found < 0:
                found = raw_segment.find(raw_text)
            if found < 0:
                found = cursor
            for index, char in enumerate(raw_text):
                output.append(char)
                offsets.append(segment_start + found + index)
            cursor = found + len(raw_text)
            continue
        if child.type == "link_open":
            pending_link_close = True
            continue
        if child.type == "link_close" and pending_link_close:
            last = next((offset for offset in reversed(offsets) if offset is not None), None)
            link = _markdown_link_at(regions, last)
            if link is not None:
                cursor = link.range.end - segment_start
            pending_link_close = False
            continue

    text = "".join(output)
    return VisibleBuffer(
        text=text,
        source_offsets=tuple(offsets),
        special_spans=_special_spans(
            text, tuple(offsets), regions, (raw_segment, segment_start), line_starts
        ),
    )


def _cell_columns(row_text: str, content: str, cursor: int) -> tuple[int, int]:
    r"""Return the columns of the first and after the last character of a cell content on its row.

    The search starts at the end of the cells before it. markdown-it drops the backslash of an
    escaped pipe, so a content absent from the row as written is aligned over its escapes.

    Examples
    --------
    >>> _cell_columns("| a | [[n\\|b]] |", "[[n|b]]", 3)
    (6, 14)
    """
    found = row_text.find(content, cursor)
    if found >= 0:
        return found, found + len(content)
    aligned = _align_escaped(row_text, content, cursor)
    if aligned is not None:
        return aligned[0], aligned[-1] + 1
    return cursor, cursor


def _align_escaped(raw_segment: str, content: str, cursor: int) -> list[int] | None:
    r"""Locate each character of a text child written with backslash escapes in the source.

    markdown-it drops the backslash of an escaped punctuation character, so the text of the child
    is absent from the source as written. The alignment starts at the first position after the
    cursor where the child opens, and skips one backslash before each escaped character.

    Examples
    --------
    >>> _align_escaped("a $M_{K}\\{0\\}$ b", "$M_{K}{0}$ b", 0)
    [2, 3, 4, 5, 6, 7, 9, 10, 12, 13, 14, 15]
    """
    if not content:
        return None
    for start in range(cursor, len(raw_segment)):
        positions: list[int] = []
        position = start
        for char in content:
            if char in _ESCAPABLE and raw_segment.startswith("\\" + char, position):
                position += 1
            if position >= len(raw_segment) or raw_segment[position] != char:
                break
            positions.append(position)
            position += 1
        if len(positions) == len(content):
            return positions
    return None


#: ASCII punctuation, which a backslash escapes in CommonMark.
_ESCAPABLE = frozenset(string.punctuation)


#: Inline kind of each region of Merismos masked as a whole.
_MASKED_KINDS = {
    CODE_KIND: InlineKind.INLINE_CODE,
    INLINE_MATH_KIND: InlineKind.INLINE_MATH,
    DISPLAY_MATH_KIND: InlineKind.INLINE_MATH,
}


def _special_spans(
    text: str,
    offsets: tuple[int | None, ...],
    regions: tuple[Region, ...],
    segment: tuple[str, int],
    line_starts: list[int],
) -> tuple[InlineSpan, ...]:
    """Map the inline regions onto the visible text, through the source offset of each character.

    A code span or a formula covers the characters whose source offsets fall in its range. The
    destination of a Markdown link, absent from the visible text, becomes an empty span placed
    after the text of its link.
    """
    raw_segment, segment_start = segment
    spans: list[InlineSpan] = []
    for region in regions:
        kind = _MASKED_KINDS.get(region.kind)
        if kind is not None:
            inside = [
                index
                for index, offset in enumerate(offsets)
                if offset is not None and region.range.start <= offset < region.range.end
            ]
            if inside:
                start, end = inside[0], inside[-1] + 1
                spans.append(
                    InlineSpan(
                        kind=kind,
                        start=start,
                        end=end,
                        span=_span_from_offsets(region.range.start, region.range.end, line_starts),
                        text=text[start:end],
                    )
                )
        elif region.kind == DESTINATION_KIND and _is_markdown_link_part(regions, region):
            before = [
                index
                for index, offset in enumerate(offsets)
                if offset is not None and offset < region.range.start
            ]
            position = before[-1] + 1 if before else 0
            spans.append(
                InlineSpan(
                    kind=InlineKind.LINK_TARGET,
                    start=position,
                    end=position,
                    span=_span_from_offsets(region.range.start, region.range.end, line_starts),
                    text=raw_segment[
                        region.range.start - segment_start : region.range.end - segment_start
                    ],
                )
            )
    spans.sort(key=lambda span: span.start)
    return tuple(spans)


def _markdown_link_at(regions: tuple[Region, ...], offset: int | None) -> Region | None:
    """Return the Markdown link, not an embed, whose range holds a source offset."""
    if offset is None:
        return None
    for region in regions:
        if (
            region.kind == LINK_KIND
            and region.attributes.get("syntax") == "markdown"
            and not region.attributes.get("embed")
            and region.range.start <= offset < region.range.end
        ):
            return region
    return None


def _is_markdown_link_part(regions: tuple[Region, ...], part: Region) -> bool:
    """Whether a region belongs to a Markdown link that is not an embed."""
    link = _markdown_link_at(regions, part.range.start)
    return link is not None and link.range.contains(part.range)


def _inline_nodes_from_buffer(buffer: VisibleBuffer, line_starts: list[int]) -> list[InlineNode]:
    """Inline nodes from buffer."""
    return _inline_nodes_for_range(buffer, 0, len(buffer.text), line_starts)


def _inline_nodes_for_range(
    buffer: VisibleBuffer,
    start: int,
    end: int,
    line_starts: list[int],
) -> list[InlineNode]:
    """Inline nodes for range."""
    nodes: list[InlineNode] = []
    cursor = start
    for span in buffer.special_spans:
        if span.start == span.end:
            if span.start < start or span.start > end:
                continue
        elif span.end <= start or span.start >= end:
            continue
        if cursor < span.start:
            nodes.append(_text_node(buffer, cursor, span.start, line_starts))
        nodes.append(InlineNode(kind=span.kind, text=span.text, span=span.span))
        cursor = span.end
    if cursor < end:
        nodes.append(_text_node(buffer, cursor, end, line_starts))
    return [node for node in nodes if node.text]


def _text_node(buffer: VisibleBuffer, start: int, end: int, line_starts: list[int]) -> InlineNode:
    """Text node."""
    source_start = next(
        (offset for offset in buffer.source_offsets[start:end] if offset is not None),
        None,
    )
    source_end = next(
        (offset for offset in reversed(buffer.source_offsets[start:end]) if offset is not None),
        None,
    )
    if source_start is None or source_end is None:
        span = Span(0, 0, 1, 1, 1, 1)
    else:
        span = _span_from_offsets(source_start, source_end + 1, line_starts)
    return InlineNode(kind=InlineKind.TEXT, text=buffer.text[start:end], span=span)


def _build_sentences(
    block_kind: BlockKind,
    buffer: VisibleBuffer,
    line_starts: list[int],
    sentence_counter: count[int],
    projection_settings: ProjectionSettings,
    container_kinds: tuple[BlockKind, ...] = (),
) -> list[Sentence]:
    """Build sentences."""
    segments = _segment_ranges(block_kind, buffer.text)
    sentences: list[Sentence] = []
    for start, end, extra_flags in segments:
        segment_text = buffer.text[start:end].strip()
        if not segment_text:
            continue
        trimmed_start = start + len(buffer.text[start:end]) - len(buffer.text[start:end].lstrip())
        trimmed_end = end - len(buffer.text[start:end]) + len(buffer.text[start:end].rstrip())
        source_start = next(
            (
                offset
                for offset in buffer.source_offsets[trimmed_start:trimmed_end]
                if offset is not None
            ),
            None,
        )
        source_end = next(
            (
                offset
                for offset in reversed(buffer.source_offsets[trimmed_start:trimmed_end])
                if offset is not None
            ),
            None,
        )
        if source_start is None or source_end is None:
            continue
        span = _span_from_offsets(source_start, source_end + 1, line_starts)
        inline_nodes = _inline_nodes_for_range(buffer, trimmed_start, trimmed_end, line_starts)
        projection_result = build_projection(
            text=buffer.text[trimmed_start:trimmed_end],
            source_offsets=buffer.source_offsets[trimmed_start:trimmed_end],
            inline_nodes=inline_nodes,
            settings=projection_settings,
        )
        flags = set(projection_result.flags)
        flags.update(extra_flags)
        if BlockKind.LIST_ITEM in container_kinds and "fragment_sentence" in flags:
            flags.add("list_item_fragment")
        if BlockKind.LIST_ITEM in container_kinds:
            flags.add("list_item_context")
        if BlockKind.BLOCK_QUOTE in container_kinds:
            flags.add("blockquote_context")
        if block_kind == BlockKind.HEADING:
            flags.add("heading_context")
        if block_kind == BlockKind.TABLE_CELL:
            flags.add("table_cell_context")
        sentences.append(
            Sentence(
                id=_sentence_id(sentence_counter),
                source_text=buffer.text[trimmed_start:trimmed_end],
                span=span,
                inline_nodes=inline_nodes,
                projection=projection_result.projection,
                annotation_flags=frozenset(flags),
            )
        )
    return sentences


def _segment_ranges(block_kind: BlockKind, text: str) -> list[tuple[int, int, set[str]]]:
    """Segment ranges."""
    stripped = text.strip()
    if not stripped:
        return []
    if block_kind == BlockKind.HEADING:
        return [(0, len(text), set())]
    segments: list[tuple[int, int, set[str]]] = []
    segment_ranges = (
        _split_on_html_breaks(text) if block_kind == BlockKind.TABLE_CELL else [(0, len(text))]
    )
    for segment_start, segment_end in segment_ranges:
        unit = text[segment_start:segment_end]
        unit_stripped = unit.strip()
        if not unit_stripped:
            continue
        if block_kind in {BlockKind.LIST_ITEM, BlockKind.TABLE_CELL} and not re.search(
            r"[.!?]\s*$", unit_stripped
        ):
            extra = (
                {"list_item_fragment"}
                if block_kind == BlockKind.LIST_ITEM
                else {"table_cell_fragment"}
            )
            segments.append((segment_start, segment_end, extra))
            continue
        cursor = segment_start
        for match in SENTENCE_SPLIT_RE.finditer(text, segment_start, segment_end):
            segments.append((cursor, match.start(), set()))
            cursor = match.end()
        segments.append((cursor, segment_end, set()))
    return segments


def _split_on_html_breaks(text: str) -> list[tuple[int, int]]:
    """Split text ranges on inline HTML break tags."""
    segments: list[tuple[int, int]] = []
    cursor = 0
    for match in HTML_BREAK_RE.finditer(text):
        segments.append((cursor, match.start()))
        cursor = match.end()
    segments.append((cursor, len(text)))
    return segments


def _append_block(roots: list[Block], stack: list[Block], block: Block) -> None:
    """Append block."""
    if stack:
        stack[-1].children.append(block)
    else:
        roots.append(block)


def _container_kind(token: MarkdownToken) -> tuple[BlockKind, dict[str, object]]:
    """Container kind."""
    if token.type in {"bullet_list_open", "ordered_list_open"}:
        return BlockKind.LIST, {"ordered": token.type == "ordered_list_open"}
    if token.type == "blockquote_open":
        return BlockKind.BLOCK_QUOTE, {}
    if token.type == "table_open":
        return BlockKind.TABLE, {}
    if token.type == "tr_open":
        return BlockKind.TABLE_ROW, {}
    raise ValueError(f"Unsupported container token {token.type}")


def _is_whole_formula(regions: tuple[Region, ...], buffer: VisibleBuffer) -> bool:
    """Whether the visible text of a paragraph lies inside one closed display formula."""
    formulas = [
        region for region in regions if region.kind == DISPLAY_MATH_KIND and is_closed(region)
    ]
    if len(formulas) != 1:
        return False
    formula = formulas[0].range
    return any(not char.isspace() for char in buffer.text) and all(
        offset is None or char.isspace() or formula.start <= offset < formula.end
        for char, offset in zip(buffer.text, buffer.source_offsets)
    )


def _content_line_spans(
    source: str,
    line_starts: list[int],
    open_token: MarkdownToken,
    inline_token: MarkdownToken,
) -> list[tuple[int, int]]:
    """Return the source range of each line of the content of a block, without its prefixes.

    markdown-it gives the content of a block without the prefixes of its containers, one content
    line per source line, so each content line is located at the end of its source line, or after
    the markers of a heading.
    """
    first = (open_token.map or [0, 1])[0]
    spans: list[tuple[int, int]] = []
    for index, content in enumerate(inline_token.content.split("\n")):
        line_index = first + index
        stripped = content.strip()
        if line_index >= len(line_starts) or not stripped:
            continue
        start = line_starts[line_index]
        end = line_starts[line_index + 1] if line_index + 1 < len(line_starts) else len(source)
        text = source[start:end].rstrip()
        position = len(text) - len(stripped) if text.endswith(stripped) else text.find(stripped)
        if position >= 0:
            spans.append((start + position, start + position + len(stripped)))
    return spans


def _strip_callout(
    buffer: VisibleBuffer, regions: SourceRegions, source: str, line: int
) -> tuple[str, VisibleBuffer] | None:
    """Return the label of the callout opening a paragraph, and the paragraph without its marker.

    Merismos locates the callout and reads its type and its fold sign, so that the marker
    ``[!type]`` followed by the fold sign is removed from the visible text, with the spaces after it.
    """
    first = next((offset for offset in buffer.source_offsets if offset is not None), None)
    callout = None if first is None else callout_at(regions, first, line, source)
    if callout is None:
        return None
    label = str(callout.attributes["callout"])
    fold = callout.attributes.get("fold") or ""
    marker = f"[!{label}]{fold}"
    lead = len(buffer.text) - len(buffer.text.lstrip())
    if not buffer.text.startswith(marker, lead):
        return None
    end = lead + len(marker)
    end += len(buffer.text[end:]) - len(buffer.text[end:].lstrip())
    return label.lower(), _strip_prefix(buffer, end)


def _strip_prefix(buffer: VisibleBuffer, character_count: int) -> VisibleBuffer:
    """Strip prefix."""
    return VisibleBuffer(
        text=buffer.text[character_count:],
        source_offsets=buffer.source_offsets[character_count:],
        special_spans=tuple(
            InlineSpan(
                kind=span.kind,
                start=span.start - character_count,
                end=span.end - character_count,
                span=span.span,
                text=span.text,
            )
            for span in buffer.special_spans
            if span.end > character_count
        ),
    )


def _block_id(counter: count[int]) -> str:
    """Block id."""
    return f"b{next(counter):03d}"


def _sentence_id(counter: count[int]) -> str:
    """Sentence id."""
    return f"s{next(counter):03d}"


def _token_span(token: MarkdownToken, source: str, line_starts: list[int]) -> Span:
    """Token span."""
    line_map = token.map or [0, 1]
    start_line = line_map[0]
    end_line = max(start_line + 1, line_map[1])
    start = line_starts[start_line]
    end = line_starts[end_line] if end_line < len(line_starts) else len(source)
    end_line_number = source.count("\n", 0, end) + 1 if source else 1
    end_column = (
        end
        - (line_starts[end_line_number - 1] if end_line_number - 1 < len(line_starts) else 0)
        + 1
    )
    return Span(
        start=start,
        end=end,
        start_line=start_line + 1,
        start_column=1,
        end_line=end_line_number,
        end_column=end_column,
    )


def _span_from_offsets(start: int, end: int, line_starts: list[int]) -> Span:
    """Span from offsets."""
    start_line, start_column = _line_col(start, line_starts)
    end_line, end_column = _line_col(end, line_starts)
    return Span(
        start=start,
        end=end,
        start_line=start_line,
        start_column=start_column,
        end_line=end_line,
        end_column=end_column,
    )


def _line_col(offset: int, line_starts: list[int]) -> tuple[int, int]:
    """Line col."""
    line_index = 0
    for index, start in enumerate(line_starts):
        if start > offset:
            break
        line_index = index
    return line_index + 1, offset - line_starts[line_index] + 1


def _line_starts(source: str) -> list[int]:
    """Line starts."""
    starts = [0]
    for index, char in enumerate(source):
        if char == "\n":
            starts.append(index + 1)
    return starts


def _token_in_line_range(token: MarkdownToken, line_range: tuple[int, int] | None) -> bool:
    """Token in line range."""
    if line_range is None:
        return False
    token_map = token.map
    if token_map is None:
        return False
    start, end = line_range
    return start <= token_map[0] and token_map[1] <= end
