"""Regions of a Markdown source, taken from Merismos.

Merismos segments a source into typed regions, and markdown-it parses its blocks into the document
model. This module answers the questions that the block parser and the rules ask about the
regions: the lines of the frontmatter, the display formulas and their delimiters, the callout
opening a quotation, the inline regions of one paragraph, the links, and the text of each link.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from functools import lru_cache
from typing import Mapping, Sequence

from merismos import Region, Segmentation, Span as RegionSpan, inline_regions, segment

#: Kinds of the inline regions masked out of the prose of a sentence.
CODE_KIND = "inline-code"
INLINE_MATH_KIND = "inline-math"
DISPLAY_MATH_KIND = "display-math"
LINK_KIND = "link"
DESTINATION_KIND = "link-destination"
LINK_TEXT_KIND = "link-text"


@dataclass(frozen=True)
class SourceRegions:
    """Block regions of one Markdown source, read by the block parser.

    Parameters
    ----------
    frontmatter_lines : tuple[int, int] | None
        First line and line after the last of the frontmatter, counted from 0.
    display_blocks : Mapping[tuple[int, int], int]
        Last line of each closed display formula filling whole lines, keyed by the line and the
        column of its opening delimiter, all counted from 0.
    callouts : tuple[Region, ...]
        Quotations opened by a callout.
    """

    frontmatter_lines: tuple[int, int] | None = None
    display_blocks: Mapping[tuple[int, int], int] = field(default_factory=dict)
    callouts: tuple[Region, ...] = ()


def source_regions(source: str) -> SourceRegions:
    """Return the block regions of a Markdown source.

    A display formula counts as a block when it is closed and when only spaces follow its closing
    delimiter on its last line. An unclosed formula stays in its paragraph, so that the rules on an
    unclosed delimiter read it.

    Examples
    --------
    >>> regions = source_regions("---\\na: 1\\n---\\nText\\n\\n$$\\nx\\n$$\\n")
    >>> regions.frontmatter_lines, dict(regions.display_blocks)
    ((0, 3), {(5, 0): 7})
    """
    segmentation = _segmentation(source)
    frontmatter_lines = None
    display_blocks: dict[tuple[int, int], int] = {}
    for region in segmentation.select(["frontmatter"]):
        frontmatter_lines = (_line(source, region.range.start), _line(source, region.range.end) + 1)
    for region in segmentation.select([DISPLAY_MATH_KIND]):
        if not is_closed(region):
            continue
        line_end = source.find("\n", region.range.end)
        if source[region.range.end : len(source) if line_end < 0 else line_end].strip():
            continue
        line = _line(source, region.range.start)
        column = region.range.start - (source.rfind("\n", 0, region.range.start) + 1)
        display_blocks[(line, column)] = _line(source, region.range.end)
    callouts = tuple(
        region
        for region in segmentation.select(["quotation"])
        if region.attributes.get("callout") is not None
    )
    return SourceRegions(frontmatter_lines, display_blocks, callouts)


def paragraph_regions(source: str, line_spans: Sequence[tuple[int, int]]) -> tuple[Region, ...]:
    """Return the inline regions of one paragraph, given the source range of each of its lines.

    Examples
    --------
    >>> [region.kind for region in paragraph_regions("Let $x$ vary.", [(0, 13)])]
    ['inline-math']
    """
    spans = [RegionSpan(start, end) for start, end in line_spans]
    return inline_regions(source, spans).regions


@lru_cache(maxsize=16)
def _segmentation(source: str) -> Segmentation:
    """Return the segmentation of a Markdown source, kept for the last sources read.

    Several rules read the regions of one document, so the source is segmented once.
    """
    return segment(source, "markdown")


def display_formulas(source: str) -> tuple[Region, ...]:
    """Return the display formulas of a source, closed or not, in source order.

    Merismos reads a display delimiter as Obsidian does. A delimiter that no later delimiter closes
    opens a formula running to the end of its container when it opens a line, and stays literal
    inside a sentence.

    Examples
    --------
    >>> [is_closed(region) for region in display_formulas("$$x$$ and\\n\\n$$\\ny\\n")]
    [True, False]
    """
    return _segmentation(source).select([DISPLAY_MATH_KIND])


def display_delimiters(region: Region) -> tuple[int, ...]:
    """Return the source offset of each delimiter of a display formula, opening first.

    A closed formula has an opening and a closing delimiter, and an unclosed formula its opening
    delimiter only.

    Examples
    --------
    >>> [display_delimiters(region) for region in display_formulas("$$x$$ $$y$$")]
    [(0, 3), (6, 9)]
    """
    if is_closed(region) and region.content is not None:
        return (region.range.start, region.content.end)
    return (region.range.start,)


def source_links(source: str) -> tuple[Region, ...]:
    """Return the links of a source, Markdown links and wikilinks, embeds left out.

    Examples
    --------
    >>> source = "See [the bound](a.md), ![a figure](f.png) and [[note|alias]]."
    >>> [source[r.range.start : r.range.end] for r in source_links(source)]
    ['[the bound](a.md)', '[[note|alias]]']
    """
    return tuple(
        link
        for link in _segmentation(source).select([LINK_KIND])
        if not link.attributes.get("embed")
    )


def markdown_link_texts(source: str) -> tuple[Region, ...]:
    """Return the text regions of the Markdown links of a source, embeds and wikilinks left out.

    Examples
    --------
    >>> source = "See [the bound](a.md), ![a figure](f.png) and [[note|alias]]."
    >>> [source[r.range.start : r.range.end] for r in markdown_link_texts(source)]
    ['the bound']
    """
    segmentation = _segmentation(source)
    links = segmentation.select([LINK_KIND])
    texts = []
    for region in segmentation.select([LINK_TEXT_KIND]):
        holders = [link for link in links if link.range.contains(region.range)]
        if not holders:
            continue
        link = max(holders, key=lambda holder: holder.range.start)
        if link.attributes.get("syntax") == "markdown" and not link.attributes.get("embed"):
            texts.append(region)
    return tuple(texts)


def is_closed(region: Region) -> bool:
    """Whether a formula is closed, its content stopping before the end of its range."""
    return region.content is not None and region.content.end < region.range.end


def callout_at(regions: SourceRegions, offset: int, line: int, source: str) -> Region | None:
    """Return the innermost callout holding a source offset and opening on a given line.

    The line is counted from 0.
    """
    found = None
    for region in regions.callouts:
        if (
            region.range.start <= offset < region.range.end
            and _line(source, region.range.start) == line
        ):
            found = region
    return found


def _line(source: str, offset: int) -> int:
    """Return the line of an offset, counted from 0."""
    return source.count("\n", 0, offset)
