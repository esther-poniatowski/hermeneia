"""Tests of the projection of structured sources and the scope of their prose checks.

A YAML file, a Python module and a commit message are projected to Markdown before analysis. The
tests check that each string becomes one paragraph located in its source and that the rules
reading paragraphs and sections do not apply to a structured source.
"""

from __future__ import annotations

from hermeneia.document.annotator import SpaCyDocumentAnnotator
from hermeneia.document.indexes import FeatureStore
from hermeneia.document.markdown import MarkdownDocumentParser
from hermeneia.document.model import FieldKind, SourceKind
from hermeneia.document.parser import ParseRequest
from hermeneia.document.structured import project
from hermeneia.rules.base import RuleContext

YAML = """\
# options of the run; one block
# continued on a second line
skip:
  code:
    gloss: inline code and fenced blocks
  math:
    gloss: The masked spans of mathematics.
  # Capitalized comment, closed by a period.
  links:
    gloss: the target of a link, whose text stays scanned
template:
  holds: NAME OF THE ITEM
rationale: "The checker reads the value. It reports a mismatch."
name: the item reader.
"""

PYTHON = '''\
"""Read the declared kinds of a checker.

Parameters
----------
path : Path
    File holding the declarations.

Examples
--------
>>> read(Path("a"))
"""

# the kinds are read once, at import
KINDS = ()  # noqa: E501
'''

COMMIT = """\
Add the checker tests.

The suite runs before each commit that changes a checker.

Co-Authored-By: Someone <someone@example.org>
# Please enter the commit message for your changes.
"""


def test_yaml_projection_keeps_one_paragraph_per_string() -> None:
    projection = project(SourceKind.YAML, YAML)
    kinds = [(item.kind, item.source_line) for item in projection.fields]
    assert (FieldKind.COMMENT, 1) in kinds  # the two comment lines form one string
    assert (FieldKind.COMMENT, 2) not in kinds
    assert (FieldKind.VALUE, 14) in kinds
    assert all(projection.line_map[item.line - 1] == item.source_line for item in projection.fields)


def test_python_projection_keeps_prose_only() -> None:
    texts = [item.text for item in project(SourceKind.PYTHON, PYTHON).fields]
    assert texts == [
        "Read the declared kinds of a checker.",
        "File holding the declarations.",
        "the kinds are read once, at import",
    ]


def test_commit_projection_skips_trailers_and_comments() -> None:
    fields = project(SourceKind.COMMIT, COMMIT).fields
    assert [item.kind for item in fields] == [FieldKind.COMMIT_SUBJECT, FieldKind.COMMIT_BODY]


def test_yaml_keys_do_not_determine_the_form_of_a_value() -> None:
    """Keep the key and source line without assigning a form to the value."""
    keys = ("name", "title", "label", "heading", "alias", "aliases", "description", "gloss")
    source = "".join(f"{key}: inputs, outputs, etc.\n" for key in keys)
    fields = project(SourceKind.YAML, source).fields
    assert [(item.kind, item.key, item.source_line) for item in fields] == [
        (FieldKind.VALUE, key, line) for line, key in enumerate(keys, 1)
    ]


def test_paragraph_rules_leave_structured_sources_alone(
    registry, language_pack, research_profile
) -> None:
    from hermeneia.engine.detector import RuleDetector

    projection = project(SourceKind.YAML, YAML)
    document = MarkdownDocumentParser(language_pack).parse(
        ParseRequest(
            source=projection.markdown,
            source_kind=SourceKind.YAML,
            fields=projection.fields,
            line_map=projection.line_map,
        )
    )
    document = (
        SpaCyDocumentAnnotator(language_pack.parser_model)
        .annotate(document, research_profile)
        .document
    )
    detection = RuleDetector(registry).detect(
        document, research_profile, language_pack, FeatureStore(document, document.indexes)
    )
    layers = {
        registry.instantiate(research_profile.rules[v.rule_id]).metadata.layer.value
        for v in detection.violations
    }
    assert layers <= {"surface_style", "local_discourse"}


NOTE = """\
---
x: 1
summary: "lists the options of a run."
points:
  - the rate falls as the load grows
  - The bound holds for every gain
title: Not projected
---
# Note
"""


def test_frontmatter_projection_keeps_the_selected_keys_on_their_lines() -> None:
    from hermeneia.document.structured import project_frontmatter

    fields = project_frontmatter(NOTE, frozenset({"summary", "points"})).fields
    assert [(item.key, item.source_line) for item in fields] == [
        ("summary", 3),
        ("points", 5),
        ("points", 6),
    ]
