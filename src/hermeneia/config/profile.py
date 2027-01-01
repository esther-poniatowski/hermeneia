"""Resolved profile construction with strict merge semantics."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable, Mapping

from hermeneia.config.defaults import PROFILE_PRESETS, ProfilePreset
from hermeneia.config.schema import ProjectConfig, RuleOverrideConfig
from hermeneia.document.model import BlockKind
from hermeneia.engine.registry import RuleRegistry
from hermeneia.language.base import LanguagePack
from hermeneia.language.term_lists import TermListError, parse_selection, project_catalog
from hermeneia.rules.base import ResolvedProfile, ResolvedRuleSettings, Severity

COMMA_SEPARATOR = ", "
APPLY_BLOCK_KINDS_OPTION = "apply_block_kinds"
EXCLUDE_BLOCK_KINDS_OPTION = "exclude_block_kinds"
GLOBAL_RULE_OPTION_KEYS = frozenset(
    {APPLY_BLOCK_KINDS_OPTION, EXCLUDE_BLOCK_KINDS_OPTION}
)


@dataclass(frozen=True)
class CliOverrides:
    """Clioverrides."""

    profile_name: str | None = None
    rule_ids: tuple[str, ...] = ()
    disabled_rule_ids: tuple[str, ...] = ()
    reporting_format: str | None = None
    enable_experimental: bool | None = None


class ProfileResolver:
    """Merge rule defaults, language defaults, profile defaults, and overrides.

    Parameters
    ----------
    registry : RuleRegistry
        Rule registry used to resolve implementations.
    """

    def __init__(self, registry: RuleRegistry) -> None:
        """Initialize the instance."""
        self._registry = registry

    def resolve(
        self,
        config: ProjectConfig,
        language_pack: LanguagePack,
        cli: CliOverrides | None = None,
    ) -> ResolvedProfile:
        """Resolve.

        Parameters
        ----------
        config : ProjectConfig
            Resolved configuration used by this operation.
        language_pack : LanguagePack
            Input value for ``language_pack``.
        cli : CliOverrides | None
            Input value for ``cli``.

        Returns
        -------
        ResolvedProfile
            Resulting value produced by this call.
        """
        cli = cli or CliOverrides()
        preset = self._resolve_preset(cli.profile_name or config.profile.name)
        self._validate_rule_id_references(config, cli, preset, language_pack)
        explicit_rule_ids = self._explicit_rule_ids(config, cli)

        active_rule_ids = self._resolve_active_rules(config, preset, cli)
        try:
            term_lists = project_catalog(
                language_pack.lexicons.term_lists,
                config.term_lists,
                frozenset(config.terminology.terms),
            )
        except TermListError as exc:
            raise ValueError(str(exc)) from exc
        catalog = {**language_pack.lexicons.term_lists, **term_lists}
        resolved_rules: dict[str, ResolvedRuleSettings] = {}
        for rule_id in active_rule_ids:
            registration = self._registry.get(rule_id)
            if (
                registration.metadata.profiles_active
                and preset.name not in registration.metadata.profiles_active
                and rule_id not in explicit_rule_ids
            ):
                continue
            if not self._language_pack_supports_rule(language_pack, rule_id):
                raise ValueError(
                    f"Rule '{rule_id}' is not supported by language pack "
                    f"'{language_pack.code}'"
                )
            if language_pack.code not in registration.metadata.supported_languages:
                raise ValueError(
                    f"Rule '{rule_id}' does not support language '{language_pack.code}'"
                )
            if registration.metadata.experimental and not self._experimental_enabled(
                config, cli
            ):
                continue
            merged = self._merge_rule_settings(
                rule_id,
                preset,
                config.rules.overrides.get(rule_id),
                language_pack,
            )
            merged_options = _merge_options(
                registration.metadata.default_options,
                merged.options,
            )
            options = _validate_options_model(
                rule_id, registration.rule_cls, merged_options
            )
            _validate_term_selections(rule_id, registration.rule_cls, options, catalog)
            resolved_rules[rule_id] = ResolvedRuleSettings(
                metadata=registration.metadata,
                enabled=merged.enabled if merged.enabled is not None else True,
                severity=merged.severity or registration.metadata.default_severity,
                weight=(
                    merged.weight
                    if merged.weight is not None
                    else registration.metadata.default_weight
                ),
                options=options,
                extra_patterns=merged.extra_patterns,
                silenced_patterns=merged.silenced_patterns,
            )

        profile = config.profile
        return ResolvedProfile(
            profile_name=preset.name,
            audience=profile.audience or preset.audience,
            genre=profile.genre or preset.genre,
            section=profile.section or preset.section,
            register=profile.register or preset.register,
            language=language_pack.code,
            strict_validation=config.runtime.strict_validation,
            enable_experimental=self._experimental_enabled(config, cli),
            rules=resolved_rules,
            term_lists=term_lists,
        )

    def _resolve_preset(self, profile_name: str) -> ProfilePreset:
        """Resolve preset."""
        try:
            return PROFILE_PRESETS[profile_name]
        except KeyError as exc:
            raise ValueError(
                "Unknown profile "
                f"'{profile_name}'. Expected one of: "
                f"{COMMA_SEPARATOR.join(sorted(PROFILE_PRESETS))}"
            ) from exc

    def _resolve_active_rules(
        self,
        config: ProjectConfig,
        preset: ProfilePreset,
        cli: CliOverrides,
    ) -> tuple[str, ...]:
        """Resolve active rules.

        An override with ``enabled: true`` adds its rule to the configured set, so a rule outside
        the preset can be enabled without restating the preset. A selection given on the command
        line replaces both.
        """
        if cli.rule_ids:
            active = set(cli.rule_ids)
        else:
            if config.rules.active is not None:
                active = set(config.rules.active)
            else:
                active = set(preset.active_rules)
            active |= _enabled_override_ids(config)
        active -= set(config.rules.disabled)
        active -= set(cli.disabled_rule_ids)
        return tuple(sorted(active))

    def _merge_rule_settings(
        self,
        rule_id: str,
        preset: ProfilePreset,
        user_override: RuleOverrideConfig | None,
        language_pack: LanguagePack,
    ) -> RuleOverrideConfig:
        """Merge rule settings."""
        merged = RuleOverrideConfig()
        merged = _merge_override(
            merged,
            _mapping_to_override(
                rule_id=rule_id,
                raw=language_pack.rule_defaults.get(rule_id, {}),
                source="language pack defaults",
            ),
        )
        merged = _merge_override(
            merged,
            _mapping_to_override(
                rule_id=rule_id,
                raw=preset.rule_overrides.get(rule_id, {}),
                source=f"profile preset '{preset.name}'",
            ),
        )
        if user_override is not None:
            merged = _merge_override(merged, user_override)
        return merged

    def _experimental_enabled(self, config: ProjectConfig, cli: CliOverrides) -> bool:
        """Experimental enabled."""
        if cli.enable_experimental is not None:
            return cli.enable_experimental
        return config.runtime.experimental_rules

    def _validate_rule_id_references(
        self,
        config: ProjectConfig,
        cli: CliOverrides,
        preset: ProfilePreset,
        language_pack: LanguagePack,
    ) -> None:
        """Validate rule id references."""
        self._raise_unknown_rule_ids("rules.active", config.rules.active or ())
        self._raise_unknown_rule_ids("rules.disabled", config.rules.disabled)
        self._raise_unknown_rule_ids("rules.overrides", config.rules.overrides)
        self._raise_unknown_rule_ids("cli --rule", cli.rule_ids)
        self._raise_unknown_rule_ids("cli --disable-rule", cli.disabled_rule_ids)
        self._raise_unknown_rule_ids(
            f"profile preset '{preset.name}' active_rules",
            preset.active_rules,
        )
        self._raise_unknown_rule_ids(
            f"profile preset '{preset.name}' rule_overrides",
            preset.rule_overrides,
        )
        self._raise_unknown_rule_ids(
            f"language pack '{language_pack.code}' rule_defaults",
            language_pack.rule_defaults,
        )
        self._raise_unknown_rule_ids(
            f"language pack '{language_pack.code}' supported_rules",
            language_pack.supported_rules,
        )
        supported = language_pack.supported_rules
        if supported:
            defaults_outside_support = sorted(
                rule_id
                for rule_id in language_pack.rule_defaults
                if rule_id not in supported
            )
            if defaults_outside_support:
                raise ValueError(
                    f"language pack '{language_pack.code}' rule_defaults declare unsupported "
                    "rule ids: " + ", ".join(defaults_outside_support)
                )

    def _raise_unknown_rule_ids(self, source: str, rule_ids: Iterable[str]) -> None:
        """Raise unknown rule ids."""
        unknown = sorted(
            rule_id for rule_id in rule_ids if rule_id not in self._registry
        )
        if unknown:
            raise ValueError(
                f"Unknown rule ids in {source}: {COMMA_SEPARATOR.join(unknown)}"
            )

    def _language_pack_supports_rule(
        self, language_pack: LanguagePack, rule_id: str
    ) -> bool:
        """Language pack supports rule."""
        supported_rules = language_pack.supported_rules
        if not supported_rules:
            return True
        return rule_id in supported_rules

    def _explicit_rule_ids(
        self,
        config: ProjectConfig,
        cli: CliOverrides,
    ) -> frozenset[str]:
        """Explicit rule ids."""
        explicit: set[str] = set()
        explicit.update(cli.rule_ids)
        if config.rules.active is not None:
            explicit.update(config.rules.active)
        explicit.update(_enabled_override_ids(config))
        return frozenset(explicit)


def _enabled_override_ids(config: ProjectConfig) -> frozenset[str]:
    """Return the rule ids whose override sets ``enabled`` to true."""
    return frozenset(
        rule_id for rule_id, override in config.rules.overrides.items() if override.enabled is True
    )


def _merge_override(
    base: RuleOverrideConfig, incoming: RuleOverrideConfig
) -> RuleOverrideConfig:
    """Merge override."""
    return RuleOverrideConfig(
        enabled=incoming.enabled if incoming.enabled is not None else base.enabled,
        severity=incoming.severity or base.severity,
        weight=incoming.weight if incoming.weight is not None else base.weight,
        options=_merge_options(base.options, incoming.options),
        extra_patterns=base.extra_patterns + incoming.extra_patterns,
        silenced_patterns=base.silenced_patterns + incoming.silenced_patterns,
    )


def _merge_options(*mappings: object) -> dict[str, object]:
    """Merge options."""
    merged: dict[str, object] = {}
    for mapping in mappings:
        if isinstance(mapping, Mapping):
            merged = _deep_merge_mapping(merged, mapping)
    return merged


def _deep_merge_mapping(
    base: Mapping[str, object],
    incoming: Mapping[str, object],
) -> dict[str, object]:
    """Deep merge mapping."""
    merged: dict[str, object] = {
        key: _clone_option_value(value) for key, value in base.items()
    }
    for key, value in incoming.items():
        current = merged.get(key)
        merged[key] = _merge_option_values(current, value)
    return merged


def _merge_option_values(current: object, incoming: object) -> object:
    """Merge option values."""
    if isinstance(current, Mapping) and isinstance(incoming, Mapping):
        return _deep_merge_mapping(current, incoming)
    return _clone_option_value(incoming)


def _clone_option_value(value: object) -> object:
    """Clone option value."""
    if isinstance(value, Mapping):
        return {key: _clone_option_value(item) for key, item in value.items()}
    if isinstance(value, list):
        return [_clone_option_value(item) for item in value]
    if isinstance(value, tuple):
        return tuple(_clone_option_value(item) for item in value)
    return value


def _mapping_to_override(
    rule_id: str,
    raw: object,
    source: str,
) -> RuleOverrideConfig:
    """Mapping to override."""
    if not raw:
        return RuleOverrideConfig()
    if not isinstance(raw, Mapping):
        raise ValueError(f"{source} override for rule '{rule_id}' must be a mapping")
    allowed_fields = frozenset(
        {
            "enabled",
            "severity",
            "weight",
            "options",
            "extra_patterns",
            "silenced_patterns",
        }
    )
    unknown = sorted(key for key in raw if key not in allowed_fields)
    if unknown:
        raise ValueError(
            f"{source} override for rule '{rule_id}' has unknown fields: "
            f"{COMMA_SEPARATOR.join(unknown)}"
        )
    enabled = raw.get("enabled")
    if enabled is not None and not isinstance(enabled, bool):
        raise ValueError(
            f"{source} override for rule '{rule_id}' field 'enabled' must be a boolean"
        )
    severity = raw.get("severity")
    options_raw = raw.get("options", {})
    if options_raw is None:
        options_raw = {}
    if not isinstance(options_raw, Mapping):
        raise ValueError(
            f"{source} override for rule '{rule_id}' field 'options' must be a mapping"
        )
    options = {}
    for key, value in options_raw.items():
        if not isinstance(key, str):
            raise ValueError(
                f"{source} override for rule '{rule_id}' field 'options' keys must be strings"
            )
        options[key] = value
    weight_raw = raw.get("weight")
    if weight_raw is not None and (
        isinstance(weight_raw, bool) or not isinstance(weight_raw, (int, float))
    ):
        raise ValueError(
            f"{source} override for rule '{rule_id}' field 'weight' must be numeric"
        )
    weight = float(weight_raw) if weight_raw is not None else None
    extra_patterns = _string_tuple(
        raw.get("extra_patterns", ()),
        f"{source} override for rule '{rule_id}' field 'extra_patterns'",
    )
    silenced_patterns = _string_tuple(
        raw.get("silenced_patterns", ()),
        f"{source} override for rule '{rule_id}' field 'silenced_patterns'",
    )
    return RuleOverrideConfig(
        enabled=enabled,
        severity=Severity(severity) if severity is not None else None,
        weight=weight,
        options=options,
        extra_patterns=extra_patterns,
        silenced_patterns=silenced_patterns,
    )


def _string_tuple(raw: object, field_label: str) -> tuple[str, ...]:
    """String tuple."""
    if raw is None:
        return ()
    if not isinstance(raw, (list, tuple)):
        raise ValueError(f"{field_label} must be a sequence of strings")
    if not all(isinstance(item, str) for item in raw):
        raise ValueError(f"{field_label} must be a sequence of strings")
    return tuple(raw)


def _validate_term_selections(
    rule_id: str,
    rule_cls: type[object],
    options: Mapping[str, object],
    catalog: Mapping[str, frozenset[str]],
) -> None:
    """Raise when a term-list option of a rule names a list outside the catalog."""
    for option in getattr(rule_cls, "term_list_options", ()):
        try:
            selection = parse_selection(options.get(option), option=option)
            selection.resolve(catalog)
        except TermListError as exc:
            raise ValueError(f"Invalid options for rule '{rule_id}': {exc}") from exc


def _validate_options_model(
    rule_id: str,
    rule_cls: type[object],
    options: dict[str, object],
) -> dict[str, object]:
    """Validate options model."""
    global_options, rule_specific_options = _split_global_rule_options(rule_id, options)
    options_model = getattr(rule_cls, "options_model", None)
    if options_model is None:
        return {**rule_specific_options, **global_options}
    validator = getattr(options_model, "model_validate", None)
    if not callable(validator):
        raise ValueError(
            f"Rule '{rule_id}' declares options_model without model_validate(...)"
        )
    try:
        model = validator(rule_specific_options)
    except Exception as exc:
        raise ValueError(f"Invalid options for rule '{rule_id}': {exc}") from exc
    dumper = getattr(model, "model_dump", None)
    if not callable(dumper):
        raise ValueError(
            f"Rule '{rule_id}' options_model must return a model with model_dump(...)"
        )
    dumped = dumper()
    if not isinstance(dumped, dict):
        raise ValueError(
            f"Rule '{rule_id}' options_model.model_dump() must return dict"
        )
    return {**dumped, **global_options}


def _split_global_rule_options(
    rule_id: str,
    options: Mapping[str, object],
) -> tuple[dict[str, object], dict[str, object]]:
    """Split global and rule-specific options."""
    global_options: dict[str, object] = {}
    rule_specific_options: dict[str, object] = {}
    for key, value in options.items():
        if key in GLOBAL_RULE_OPTION_KEYS:
            global_options[key] = _normalize_global_block_kind_option(
                rule_id=rule_id,
                field_name=key,
                raw=value,
            )
            continue
        rule_specific_options[key] = value
    return global_options, rule_specific_options


def _normalize_global_block_kind_option(
    rule_id: str,
    field_name: str,
    raw: object,
) -> tuple[str, ...]:
    """Normalize global block-kind gating options."""
    if raw is None:
        return ()
    if not isinstance(raw, (list, tuple)):
        raise ValueError(
            f"Invalid options for rule '{rule_id}': "
            f"{field_name} must be a sequence of block kind names"
        )
    normalized: list[str] = []
    seen: set[str] = set()
    for item in raw:
        if not isinstance(item, str):
            raise ValueError(
                f"Invalid options for rule '{rule_id}': "
                f"{field_name} must contain only strings"
            )
        candidate = item.strip().lower()
        try:
            block_kind = BlockKind(candidate)
        except ValueError as exc:
            expected = ", ".join(sorted(kind.value for kind in BlockKind))
            raise ValueError(
                f"Invalid options for rule '{rule_id}': "
                f"{field_name} includes unknown block kind '{item}'. "
                f"Expected one of: {expected}"
            ) from exc
        if block_kind.value in seen:
            continue
        seen.add(block_kind.value)
        normalized.append(block_kind.value)
    return tuple(normalized)
