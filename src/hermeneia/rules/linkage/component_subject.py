"""Rule asking whether a component is named before the function sought by the reader."""

from __future__ import annotations

from hermeneia.document.model import Sentence, Token
from hermeneia.rules.base import AnnotatedRule, Layer, Severity
from hermeneia.rules.clauses import (
    children,
    clause_metadata,
    finding,
    in_inline_code,
    lemma,
    prose_sentences,
    token_span,
)

#: Nouns naming a technical component; the list can be replaced with the option ``components``.
DEFAULT_COMPONENTS = (
    "adapter",
    "builder",
    "checker",
    "class",
    "command",
    "comparator",
    "component",
    "engine",
    "environment",
    "file",
    "function",
    "hook",
    "key",
    "layer",
    "library",
    "linter",
    "macro",
    "method",
    "module",
    "option",
    "package",
    "parameter",
    "parser",
    "plugin",
    "program",
    "registry",
    "script",
    "setting",
    "skin",
    "template",
    "theme",
    "tool",
    "workflow",
)
#: Dependency labels of the object of a verb.
VERB_OBJECTS = frozenset({"dobj", "obj"})
#: Parts of speech given by the parser to the noun before a code span, as in "the key `x`".
KIND_TAGS = frozenset({"NOUN", "PROPN", "ADJ"})


class ComponentSubjectRule(AnnotatedRule):
    """Report an active clause whose subject is a component and whose object is its function.

    In "The script converts the records", the script is met first by a reader who looks for the
    conversion of the records. The function should then lead: "The records are converted by the
    script". A finding is a question. The component may stay the subject only in four cases:

    - the clause announces the organization of a document;
    - the clause defines the component or lists its parts, right after the component is introduced;
    - the clause states a requirement on the component or a property of it, in a paragraph whose
      topic is that component;
    - the inversion of the clause would hide the person who holds a duty, replace the imperative of
      a step, or delay the verb behind a long subject.
    """

    metadata = clause_metadata(
        "linkage.component_subject",
        "Check that the function sought by the reader is not preceded by its component",
        severity=Severity.INFO,
        layer=Layer.LOCAL_DISCOURSE,
        options={"components": DEFAULT_COMPONENTS},
    )

    def check(self, doc, ctx):
        """Report each component acting on an object in an active clause.

        Parameters
        ----------
        doc : Document
            Document instance to inspect.
        ctx : RuleContext
            Rule evaluation context.

        Returns
        -------
        list[Violation]
            One finding per subject.
        """
        _ = ctx
        components = _components(self.settings.options.get("components", DEFAULT_COMPONENTS))
        violations = []
        for _block, _position, sentence in prose_sentences(doc):
            tokens = sentence.tokens
            for subject, token in enumerate(tokens):
                if token.dep != "nsubj" or not _is_component(sentence, subject, components):
                    continue
                verb = token.head_idx
                if verb is None or not _acts_on_object(tokens, verb):
                    continue
                first, last = sorted((subject, verb))
                violations.append(
                    finding(
                        self,
                        token_span(tokens, first, last),
                        "Component as the subject of an active verb: check whether the object "
                        "sought by the reader stands after the verb.",
                        "component_subject",
                        "Make that object the subject and name the component after the verb, "
                        "unless the clause defines the component, lists its parts, or states a "
                        "requirement on it or a property of it in a paragraph on it.",
                        confidence=0.4,
                    )
                )
        return violations


def _is_component(sentence: Sentence, subject: int, components: frozenset[str]) -> bool:
    """Whether a subject names a component, by its noun or by a code span.

    In "The package `x`", the code span is taken as the subject by the parser, so the decision rests
    on the noun before the span. Without such a noun, a component is named by the code span itself.
    """
    tokens = sentence.tokens
    if not in_inline_code(sentence, tokens[subject]):
        return lemma(tokens[subject]) in components
    before = tokens[subject - 1] if subject else None
    if before is None or before.pos not in KIND_TAGS:
        return True
    return lemma(before) in components


def _acts_on_object(tokens: list[Token], verb: int) -> bool:
    """Whether a verb, or a verb coordinated with it, takes an object."""
    if tokens[verb].pos != "VERB":
        return False
    below = children(tokens, verb)
    return any(tokens[i].dep in VERB_OBJECTS for i in below) or any(
        tokens[i].dep == "conj" and _acts_on_object(tokens, i) for i in below
    )


def _components(value: object) -> frozenset[str]:
    """Return the components of the option, which must be a list of nouns.

    Examples
    --------
    >>> _components("module")
    Traceback (most recent call last):
    ...
    ValueError: Rule option 'components' must be a list of nouns
    """
    if not isinstance(value, (list, tuple)) or not all(isinstance(item, str) for item in value):
        raise ValueError("Rule option 'components' must be a list of nouns")
    return frozenset(item.lower() for item in value)


def register(registry) -> None:
    """Register.

    Parameters
    ----------
    registry : object
        Rule registry used to resolve implementations.
    """
    registry.add(ComponentSubjectRule)
