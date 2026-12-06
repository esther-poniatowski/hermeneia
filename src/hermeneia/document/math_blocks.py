"""Block rule consuming the display formulas located by Merismos.

CommonMark knows no display math, so a ``$$`` line written directly after a line of text continues
that paragraph. Instead, Obsidian starts a display block there, and Merismos locates the formula as
Obsidian reads it. This rule gives the block parser the same reading: the lines of a closed formula
filling whole lines form one block, which interrupts a paragraph.
"""

from __future__ import annotations

from markdown_it import MarkdownIt
from markdown_it.rules_block import StateBlock

#: Token type pushed for a closed display-math block.
MATH_BLOCK_TOKEN = "math_block"
#: Key of the parser environment holding the formulas located by Merismos.
DISPLAY_BLOCKS_KEY = "display_blocks"
#: Key of the parser environment caching the line starts of the parsed text.
LINE_STARTS_KEY = "line_starts"


def display_math_rule(state: StateBlock, start_line: int, end_line: int, silent: bool) -> bool:
    """Consume a display-math block whose opening delimiter starts the content of ``start_line``.

    The environment of the parser maps the line and the column of each opening delimiter to the
    last line of its formula. A formula ending past the current container is left to the paragraph
    rule.

    Parameters
    ----------
    state : StateBlock
        Block state of the markdown-it parser.
    start_line : int
        Index of the line where the block may open.
    end_line : int
        Index of the line closing the current container.
    silent : bool
        Whether the parser only probes whether the rule applies.

    Returns
    -------
    bool
        Whether a display-math block opens on ``start_line``.
    """
    blocks = state.env.get(DISPLAY_BLOCKS_KEY)
    if not blocks:
        return False
    position = state.bMarks[start_line] + state.tShift[start_line]
    column = position - _line_starts(state)[start_line]
    closing = blocks.get((start_line, column))
    if closing is None or closing >= end_line:
        return False
    if silent:
        return True
    token = state.push(MATH_BLOCK_TOKEN, "math", 0)
    token.block = True
    token.markup = "$$"
    token.map = [start_line, closing + 1]
    token.content = state.getLines(start_line, closing + 1, state.sCount[start_line], False)
    state.line = closing + 1
    return True


def enable_display_math(markdown: MarkdownIt) -> MarkdownIt:
    """Register the display-math rule before the paragraph rule, so that a formula interrupts a paragraph.

    Parameters
    ----------
    markdown : MarkdownIt
        Parser to extend.

    Returns
    -------
    MarkdownIt
        The same parser, for chaining.
    """
    markdown.block.ruler.before(
        "paragraph",
        "display_math",
        display_math_rule,
        {"alt": ["paragraph", "reference", "blockquote", "list"]},
    )
    return markdown


def _line_starts(state: StateBlock) -> list[int]:
    """Return the offset of each line of the parsed text, computed once per parse."""
    starts = state.env.get(LINE_STARTS_KEY)
    if starts is None:
        starts = [0] + [index + 1 for index, char in enumerate(state.src) if char == "\n"]
        state.env[LINE_STARTS_KEY] = starts
    return starts
