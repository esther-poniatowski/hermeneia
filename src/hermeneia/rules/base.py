"""Rule-domain types and base classes."""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from enum import StrEnum
from typing import Any, ClassVar, Mapping

from hermeneia.document.indexes import FeatureStore
from hermeneia.document.model import Document, SourceKind, SourceLine, Span
from hermeneia.document.regions import source_regions
from hermeneia.language.base import LanguagePack


class Layer(StrEnum):
    """Layer."""

    SURFACE_STYLE = "surface_style"
    LOCAL_DISCOURSE = "local_discourse"
    PARAGRAPH_RHETORIC = "paragraph_rhetoric"
    DOCUMENT_STRUCTURE = "document_structure"
    AUDIENCE_FIT = "audience_fit"


class Tractability(StrEnum):
    """Tractability."""

    CLASS_A = "class_a"
    CLASS_B = "class_b"
    CLASS_H = "class_h"
    CLASS_C = "class_c"


class Severity(StrEnum):
    """Severity."""

    INFO = "info"
    WARNING = "warning"
    ERROR = "error"


class RuleKind(StrEnum):
    """Execution contracts available for rules."""

    HARD_CONSTRAINT = "hard_constraint"
    SOFT_HEURISTIC = "soft_heuristic"
    DIAGNOSTIC_METRIC = "diagnostic_metric"
    RHETORICAL_EXPECTATION = "rhetorical_expectation"
    REWRITE_TACTIC = "rewrite_tactic"


class SuggestionMode(StrEnum):
    """Suggestionmode."""

    TEMPLATE = "template"
    TACTIC_ONLY = "tactic_only"
    NONE = "none"


@dataclass(frozen=True)
class RuleMetadata:
    """Rulemetadata."""

    rule_id: str
    label: str
    layer: Layer
    tractability: Tractability
    kind: RuleKind
    default_severity: Severity
    supported_languages: frozenset[str]
    default_weight: float = 1.0
    default_options: Mapping[str, object] = field(default_factory=dict)
    profiles_active: frozenset[str] = frozenset()
    abstain_when_flags: frozenset[str] = frozenset()
    evidence_fields: tuple[str, ...] = ()
    suggestion_mode: SuggestionMode = SuggestionMode.TACTIC_ONLY
    experimental: bool = False


@dataclass(frozen=True)
class RuleEvidence:
    """Ruleevidence."""

    features: Mapping[str, Any]
    score: float | None = None
    threshold: float | None = None
    upstream_limits: tuple[str, ...] = ()


@dataclass(frozen=True)
class Violation:
    """Violation."""

    rule_id: str
    message: str
    span: Span
    severity: Severity
    layer: Layer
    evidence: RuleEvidence | None = None
    confidence: float | None = None
    rationale: str | None = None
    rewrite_tactics: tuple[str, ...] = ()


@dataclass(frozen=True)
class ResolvedRuleSettings:
    """Resolvedrulesettings."""

    metadata: RuleMetadata
    enabled: bool
    severity: Severity
    weight: float
    options: Mapping[str, object] = field(default_factory=dict)
    extra_patterns: tuple[str, ...] = ()
    silenced_patterns: tuple[str, ...] = ()

    def int_option(self, key: str, default: int) -> int:
        """Int option.

        Parameters
        ----------
        key : str
            Input value for ``key``.
        default : int
            Input value for ``default``.

        Returns
        -------
        int
            Resulting value produced by this call.
        """
        value = self.options.get(key, default)
        if isinstance(value, bool) or not isinstance(value, (int, float, str)):
            raise ValueError(f"Rule option '{key}' must be convertible to int")
        return int(value)

    def float_option(self, key: str, default: float) -> float:
        """Float option.

        Parameters
        ----------
        key : str
            Input value for ``key``.
        default : float
            Input value for ``default``.

        Returns
        -------
        float
            Resulting value produced by this call.
        """
        value = self.options.get(key, default)
        if isinstance(value, bool) or not isinstance(value, (int, float, str)):
            raise ValueError(f"Rule option '{key}' must be convertible to float")
        return float(value)

    def bool_option(self, key: str, default: bool) -> bool:
        """Bool option.

        Parameters
        ----------
        key : str
            Input value for ``key``.
        default : bool
            Input value for ``default``.

        Returns
        -------
        bool
            Resulting value produced by this call.

        Raises
        ------
        ValueError
            Raised under documented error conditions.
        """
        value = self.options.get(key, default)
        if isinstance(value, bool):
            return value
        if isinstance(value, str):
            lowered = value.strip().lower()
            if lowered in {"true", "1", "yes", "on"}:
                return True
            if lowered in {"false", "0", "no", "off"}:
                return False
        raise ValueError(f"Rule option '{key}' must be convertible to bool")


@dataclass(frozen=True)
class ResolvedProfile:
    """Resolvedprofile."""

    profile_name: str
    audience: str
    genre: str
    section: str
    register: str
    language: str
    strict_validation: bool
    enable_experimental: bool
    rules: Mapping[str, ResolvedRuleSettings]
    term_lists: Mapping[str, frozenset[str]] = field(default_factory=dict)
    """Term lists that the project adds to the catalog of its language pack."""

    def term_catalog(self, language_pack: LanguagePack) -> dict[str, frozenset[str]]:
        """Return the term lists of the language pack with the lists of the project.

        Parameters
        ----------
        language_pack : LanguagePack
            Language pack whose catalog the project lists extend.

        Returns
        -------
        dict[str, frozenset[str]]
            Term lists by name. A project list replaces no pack list. The project fills the pack
            list ``declared-terms``.
        """
        return {**language_pack.lexicons.term_lists, **self.term_lists}

    def active_rules(self) -> tuple[ResolvedRuleSettings, ...]:
        """Active rules.

        Returns
        -------
        tuple[ResolvedRuleSettings, ...]
            Resulting value produced by this call.
        """
        return tuple(settings for settings in self.rules.values() if settings.enabled)


@dataclass(frozen=True)
class RuntimeCapabilities:
    """Runtime capability flags available during rule execution."""

    embeddings_available: bool
    debug_mode: bool
    experimental_rules_enabled: bool

    @classmethod
    def defaults(cls) -> "RuntimeCapabilities":
        """Defaults.

        Returns
        -------
        RuntimeCapabilities
            Resulting value produced by this call.
        """
        return cls(
            embeddings_available=False,
            debug_mode=False,
            experimental_rules_enabled=False,
        )


@dataclass(frozen=True)
class RuleContext:
    """Shared runtime context passed to rule evaluations."""

    profile: ResolvedProfile
    language_pack: LanguagePack
    features: FeatureStore
    capabilities: RuntimeCapabilities = field(default_factory=RuntimeCapabilities.defaults)

    @property
    def embeddings_available(self) -> bool:
        """Embeddings available.

        Returns
        -------
        bool
            Resulting value produced by this call.
        """
        return self.capabilities.embeddings_available

    @property
    def debug_mode(self) -> bool:
        """Debug mode.

        Returns
        -------
        bool
            Resulting value produced by this call.
        """
        return self.capabilities.debug_mode

    @property
    def enable_experimental(self) -> bool:
        """Enable experimental.

        Returns
        -------
        bool
            Resulting value produced by this call.
        """
        return self.capabilities.experimental_rules_enabled


class BaseRule(ABC):
    """Abstract base class for all Hermeneia rules.

    Parameters
    ----------
    settings : ResolvedRuleSettings
        Input value for ``settings``.
    """

    metadata: ClassVar[RuleMetadata]
    """Configured value for ``metadata``."""
    options_model: ClassVar[type[object] | None] = None
    """Configured value for ``options_model``."""
    term_list_options: ClassVar[tuple[str, ...]] = ()
    """Options whose value selects term lists, checked against the catalog when the profile
    resolves."""

    def __init__(self, settings: ResolvedRuleSettings) -> None:
        """Initialize the instance."""
        self.settings = settings

    @property
    def rule_id(self) -> str:
        """Rule id.

        Returns
        -------
        str
            Resulting value produced by this call.
        """
        return self.metadata.rule_id

    def should_abstain(self, annotation_flags: frozenset[str]) -> bool:
        """Should abstain.

        Parameters
        ----------
        annotation_flags : frozenset[str]
            Input value for ``annotation_flags``.

        Returns
        -------
        bool
            Resulting value produced by this call.
        """
        if not self.metadata.abstain_when_flags:
            return False
        return bool(annotation_flags & self.metadata.abstain_when_flags)

    @abstractmethod
    def check(self, doc: Document, ctx: RuleContext) -> list[Violation]:
        """Check.

        Parameters
        ----------
        doc : Document
            Document instance to inspect.
        ctx : RuleContext
            Rule evaluation context.
        """
        raise NotImplementedError


class SourcePatternRule(BaseRule):
    """Rule base class for source-line and source-span checks."""

    @abstractmethod
    def check_source(
        self,
        lines: list[SourceLine],
        doc: Document,
        ctx: RuleContext,
    ) -> list[Violation]:
        """Check source.

        Parameters
        ----------
        lines : list[SourceLine]
            Source lines involved in this computation.
        doc : Document
            Document instance to inspect.
        ctx : RuleContext
            Rule evaluation context.
        """
        raise NotImplementedError

    def check(self, doc: Document, ctx: RuleContext) -> list[Violation]:
        """Check.

        Parameters
        ----------
        doc : Document
            Document instance to inspect.
        ctx : RuleContext
            Rule evaluation context.

        Returns
        -------
        list[Violation]
            Resulting value produced by this call.
        """
        lines = doc.source_lines
        if doc.source_kind == SourceKind.MARKDOWN:
            # The CLI projects selected frontmatter values separately, with their own line map.
            frontmatter = source_regions(doc.source).frontmatter_lines
            if frontmatter is not None:
                lines = lines[frontmatter[1] :]
        return self.check_source(lines, doc, ctx)


class AnnotatedRule(BaseRule, ABC):
    """Abstract base of the rules that read the linguistic annotation of sentences."""


class HeuristicSemanticRule(BaseRule, ABC):
    """Abstract base of the rules that approximate a semantic criterion by a heuristic."""
