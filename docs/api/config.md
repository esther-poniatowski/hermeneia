<a id="configuration"></a>

# Configuration

Strict project configuration, defaults, schema, profile resolution, and loading.

<a id="module-hermeneia.config.defaults"></a>

<a id="defaults"></a>

## Defaults

Built-in profile and runtime defaults.

<a id="hermeneia.config.defaults.ProfilePreset"></a>

### *class* hermeneia.config.defaults.ProfilePreset(name, audience, genre, section, register, active_rules, rule_overrides=<factory>)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Profilepreset.

<a id="hermeneia.config.defaults.ProfilePreset.name"></a>

#### name *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

<a id="hermeneia.config.defaults.ProfilePreset.audience"></a>

#### audience *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

<a id="hermeneia.config.defaults.ProfilePreset.genre"></a>

#### genre *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

<a id="hermeneia.config.defaults.ProfilePreset.section"></a>

#### section *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

<a id="hermeneia.config.defaults.ProfilePreset.register"></a>

#### register *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

<a id="hermeneia.config.defaults.ProfilePreset.active_rules"></a>

#### active_rules *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), ...]*

<a id="hermeneia.config.defaults.ProfilePreset.rule_overrides"></a>

#### rule_overrides *: [dict](https://docs.python.org/3/builtins/stdtypes.html#dict)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), [dict](https://docs.python.org/3/builtins/stdtypes.html#dict)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), [object](https://docs.python.org/3/builtins/functions.html#object)]]*

<a id="module-hermeneia.config.schema"></a>

<a id="schema"></a>

## Schema

Strict configuration parsing and validation.

<a id="hermeneia.config.schema.ConfigError"></a>

### *exception* hermeneia.config.schema.ConfigError

Bases: [`ValueError`](https://docs.python.org/3/builtins/exceptions.html#ValueError)

Raised when a configuration file is structurally invalid.

<a id="hermeneia.config.schema.ProfileConfig"></a>

### *class* hermeneia.config.schema.ProfileConfig(\*, name='research', audience=None, genre=None, section=None, register=None)

Bases: `_ConfigModel`

Profileconfig.

<a id="hermeneia.config.schema.ProfileConfig.model_config"></a>

#### model_config *: ClassVar[ConfigDict]* *= {'extra': 'forbid', 'frozen': True, 'populate_by_name': True, 'validate_by_alias': True, 'validate_by_name': True}*

Configuration for the model, should be a dictionary conforming to [ConfigDict][pydantic.config.ConfigDict].

<a id="hermeneia.config.schema.ProfileConfig.name"></a>

#### name *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

Profile name.

<a id="hermeneia.config.schema.ProfileConfig.audience"></a>

#### audience *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)*

Configured audience profile.

<a id="hermeneia.config.schema.ProfileConfig.genre"></a>

#### genre *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)*

Configured writing genre.

<a id="hermeneia.config.schema.ProfileConfig.section"></a>

#### section *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)*

Section-oriented profile policy.

<a id="hermeneia.config.schema.ProfileConfig.register_name"></a>

#### register_name *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)*

Optional register profile name.

<a id="hermeneia.config.schema.ProfileConfig.register"></a>

#### *property* register *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)*

Register.

* **Returns:**
  Resulting value produced by this call.
* **Return type:**
  [str](https://docs.python.org/3/builtins/stdtypes.html#str) | None

<a id="hermeneia.config.schema.LanguageConfig"></a>

### *class* hermeneia.config.schema.LanguageConfig(\*, code='en', pack=None)

Bases: `_ConfigModel`

Languageconfig.

<a id="hermeneia.config.schema.LanguageConfig.code"></a>

#### code *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

Language code for the active language pack.

<a id="hermeneia.config.schema.LanguageConfig.pack"></a>

#### pack *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)*

Language pack implementation identifier.

<a id="hermeneia.config.schema.LanguageConfig.model_config"></a>

#### model_config *: ClassVar[ConfigDict]* *= {'extra': 'forbid', 'frozen': True}*

Configuration for the model, should be a dictionary conforming to [ConfigDict][pydantic.config.ConfigDict].

<a id="hermeneia.config.schema.EmbeddingConfig"></a>

### *class* hermeneia.config.schema.EmbeddingConfig(\*, backend='none', model='sentence-transformers/all-MiniLM-L6-v2')

Bases: `_ConfigModel`

Embeddingconfig.

<a id="hermeneia.config.schema.EmbeddingConfig.backend"></a>

#### backend *: Literal['none', 'sentence_transformers']*

Embedding backend identifier.

<a id="hermeneia.config.schema.EmbeddingConfig.model"></a>

#### model *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

Model name used by the backend.

<a id="hermeneia.config.schema.EmbeddingConfig.model_config"></a>

#### model_config *: ClassVar[ConfigDict]* *= {'extra': 'forbid', 'frozen': True}*

Configuration for the model, should be a dictionary conforming to [ConfigDict][pydantic.config.ConfigDict].

<a id="hermeneia.config.schema.RuntimeConfig"></a>

### *class* hermeneia.config.schema.RuntimeConfig(\*, strict_validation=True, experimental_rules=False, debug=False, external_rule_modules=(), embeddings=<factory>)

Bases: `_ConfigModel`

Runtimeconfig.

<a id="hermeneia.config.schema.RuntimeConfig.strict_validation"></a>

#### strict_validation *: StrictBool*

Enable strict validation behavior.

<a id="hermeneia.config.schema.RuntimeConfig.experimental_rules"></a>

#### experimental_rules *: StrictBool*

Enable experimental rules.

<a id="hermeneia.config.schema.RuntimeConfig.debug"></a>

#### debug *: StrictBool*

Enable debug-mode diagnostics.

<a id="hermeneia.config.schema.RuntimeConfig.external_rule_modules"></a>

#### external_rule_modules *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), ...]*

External modules that contribute rules.

<a id="hermeneia.config.schema.RuntimeConfig.embeddings"></a>

#### embeddings *: [EmbeddingConfig](#hermeneia.config.schema.EmbeddingConfig)*

Enable embedding-backed features.

<a id="hermeneia.config.schema.RuntimeConfig.model_config"></a>

#### model_config *: ClassVar[ConfigDict]* *= {'extra': 'forbid', 'frozen': True}*

Configuration for the model, should be a dictionary conforming to [ConfigDict][pydantic.config.ConfigDict].

<a id="hermeneia.config.schema.RuleOverrideConfig"></a>

### *class* hermeneia.config.schema.RuleOverrideConfig(\*, enabled=None, severity=None, weight=None, options=<factory>, extra_patterns=(), silenced_patterns=())

Bases: `_ConfigModel`

Ruleoverrideconfig.

<a id="hermeneia.config.schema.RuleOverrideConfig.enabled"></a>

#### enabled *: StrictBool | [None](https://docs.python.org/3/builtins/constants.html#None)*

Whether the feature is enabled.

<a id="hermeneia.config.schema.RuleOverrideConfig.severity"></a>

#### severity *: [Severity](rules-base.md#hermeneia.rules.base.Severity) | [None](https://docs.python.org/3/builtins/constants.html#None)*

Severity assigned to the rule.

<a id="hermeneia.config.schema.RuleOverrideConfig.weight"></a>

#### weight *: [float](https://docs.python.org/3/builtins/functions.html#float) | [None](https://docs.python.org/3/builtins/constants.html#None)*

Rule weight used by scoring.

<a id="hermeneia.config.schema.RuleOverrideConfig.options"></a>

#### options *: [dict](https://docs.python.org/3/builtins/stdtypes.html#dict)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), [object](https://docs.python.org/3/builtins/functions.html#object)]*

Rule-specific option mapping.

<a id="hermeneia.config.schema.RuleOverrideConfig.extra_patterns"></a>

#### extra_patterns *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), ...]*

Additional user-defined patterns.

<a id="hermeneia.config.schema.RuleOverrideConfig.silenced_patterns"></a>

#### silenced_patterns *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), ...]*

Patterns excluded from matching.

<a id="hermeneia.config.schema.RuleOverrideConfig.model_config"></a>

#### model_config *: ClassVar[ConfigDict]* *= {'extra': 'forbid', 'frozen': True}*

Configuration for the model, should be a dictionary conforming to [ConfigDict][pydantic.config.ConfigDict].

<a id="hermeneia.config.schema.RulesConfig"></a>

### *class* hermeneia.config.schema.RulesConfig(\*, active=None, disabled=(), overrides=<factory>)

Bases: `_ConfigModel`

Rulesconfig.

<a id="hermeneia.config.schema.RulesConfig.active"></a>

#### active *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), ...] | [None](https://docs.python.org/3/builtins/constants.html#None)*

Explicitly activated rule identifiers.

<a id="hermeneia.config.schema.RulesConfig.disabled"></a>

#### disabled *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), ...]*

Explicitly disabled rule identifiers.

<a id="hermeneia.config.schema.RulesConfig.overrides"></a>

#### overrides *: [dict](https://docs.python.org/3/builtins/stdtypes.html#dict)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), [RuleOverrideConfig](#hermeneia.config.schema.RuleOverrideConfig)]*

Per-rule override configuration.

<a id="hermeneia.config.schema.RulesConfig.model_config"></a>

#### model_config *: ClassVar[ConfigDict]* *= {'extra': 'forbid', 'frozen': True}*

Configuration for the model, should be a dictionary conforming to [ConfigDict][pydantic.config.ConfigDict].

<a id="hermeneia.config.schema.ScoringConfig"></a>

### *class* hermeneia.config.schema.ScoringConfig(\*, aggregation='hierarchical', output=('layer_scores', 'global_score', 'violation_list'))

Bases: `_ConfigModel`

Scoringconfig.

<a id="hermeneia.config.schema.ScoringConfig.aggregation"></a>

#### aggregation *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

Score aggregation strategy.

<a id="hermeneia.config.schema.ScoringConfig.output"></a>

#### output *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), ...]*

Output configuration block.

<a id="hermeneia.config.schema.ScoringConfig.model_config"></a>

#### model_config *: ClassVar[ConfigDict]* *= {'extra': 'forbid', 'frozen': True}*

Configuration for the model, should be a dictionary conforming to [ConfigDict][pydantic.config.ConfigDict].

<a id="hermeneia.config.schema.SuggestionConfig"></a>

### *class* hermeneia.config.schema.SuggestionConfig(\*, enabled=True, default_mode='tactic_only')

Bases: `_ConfigModel`

Suggestionconfig.

<a id="hermeneia.config.schema.SuggestionConfig.enabled"></a>

#### enabled *: StrictBool*

Whether the feature is enabled.

<a id="hermeneia.config.schema.SuggestionConfig.model_config"></a>

#### model_config *: ClassVar[ConfigDict]* *= {'extra': 'forbid', 'frozen': True}*

Configuration for the model, should be a dictionary conforming to [ConfigDict][pydantic.config.ConfigDict].

<a id="hermeneia.config.schema.SuggestionConfig.default_mode"></a>

#### default_mode *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

Default suggestion mode.

<a id="hermeneia.config.schema.ReportingConfig"></a>

### *class* hermeneia.config.schema.ReportingConfig(\*, format='text', sort_by='severity_desc')

Bases: `_ConfigModel`

Reportingconfig.

<a id="hermeneia.config.schema.ReportingConfig.model_config"></a>

#### model_config *: ClassVar[ConfigDict]* *= {'extra': 'forbid', 'frozen': True}*

Configuration for the model, should be a dictionary conforming to [ConfigDict][pydantic.config.ConfigDict].

<a id="hermeneia.config.schema.ReportingConfig.format"></a>

#### format *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

Report output format.

<a id="hermeneia.config.schema.ReportingConfig.sort_by"></a>

#### sort_by *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

Diagnostic sorting strategy.

<a id="hermeneia.config.schema.InputsConfig"></a>

### *class* hermeneia.config.schema.InputsConfig(\*, kinds=('markdown',), exclude_dirs=(), frontmatter_keys=())

Bases: `_ConfigModel`

Sources collected from a directory target.

<a id="hermeneia.config.schema.InputsConfig.model_config"></a>

#### model_config *: ClassVar[ConfigDict]* *= {'extra': 'forbid', 'frozen': True}*

Configuration for the model, should be a dictionary conforming to [ConfigDict][pydantic.config.ConfigDict].

<a id="hermeneia.config.schema.InputsConfig.kinds"></a>

#### kinds *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), ...]*

markdown, yaml, python or commit.

* **Type:**
  Source kinds collected from a directory

<a id="hermeneia.config.schema.InputsConfig.exclude_dirs"></a>

#### exclude_dirs *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), ...]*

Directory names skipped at any depth, such as backups or an inbox.

<a id="hermeneia.config.schema.InputsConfig.frontmatter_keys"></a>

#### frontmatter_keys *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), ...]*

Keys of the YAML frontmatter of a Markdown document whose values are linted as prose.

<a id="hermeneia.config.schema.TerminologyConfig"></a>

### *class* hermeneia.config.schema.TerminologyConfig(\*, terms=())

Bases: `_ConfigModel`

Terms of a project, read as named quantities rather than as process nouns.

<a id="hermeneia.config.schema.TerminologyConfig.model_config"></a>

#### model_config *: ClassVar[ConfigDict]* *= {'extra': 'forbid', 'frozen': True}*

Configuration for the model, should be a dictionary conforming to [ConfigDict][pydantic.config.ConfigDict].

<a id="hermeneia.config.schema.TerminologyConfig.terms"></a>

#### terms *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), ...]*

The terms, one word each, since the rules compare single words.

<a id="hermeneia.config.schema.ProjectConfig"></a>

### *class* hermeneia.config.schema.ProjectConfig(\*, term_lists=<factory>, profile=<factory>, language=<factory>, runtime=<factory>, rules=<factory>, scoring=<factory>, suggestions=<factory>, reporting=<factory>, inputs=<factory>, terminology=<factory>)

Bases: `_ConfigModel`

Projectconfig.

<a id="hermeneia.config.schema.ProjectConfig.model_config"></a>

#### model_config *: ClassVar[ConfigDict]* *= {'extra': 'forbid', 'frozen': True}*

Configuration for the model, should be a dictionary conforming to [ConfigDict][pydantic.config.ConfigDict].

<a id="hermeneia.config.schema.ProjectConfig.term_lists"></a>

#### term_lists *: [dict](https://docs.python.org/3/builtins/stdtypes.html#dict)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), ...]]*

Term lists of the project, by name, which the rules select beside the lists of the pack.

<a id="hermeneia.config.schema.ProjectConfig.profile"></a>

#### profile *: [ProfileConfig](#hermeneia.config.schema.ProfileConfig)*

Configured value for `profile`.

<a id="hermeneia.config.schema.ProjectConfig.language"></a>

#### language *: [LanguageConfig](#hermeneia.config.schema.LanguageConfig)*

Language configuration block.

<a id="hermeneia.config.schema.ProjectConfig.runtime"></a>

#### runtime *: [RuntimeConfig](#hermeneia.config.schema.RuntimeConfig)*

Runtime configuration block.

<a id="hermeneia.config.schema.ProjectConfig.rules"></a>

#### rules *: [RulesConfig](#hermeneia.config.schema.RulesConfig)*

Rule-selection configuration block.

<a id="hermeneia.config.schema.ProjectConfig.scoring"></a>

#### scoring *: [ScoringConfig](#hermeneia.config.schema.ScoringConfig)*

Scoring configuration block.

<a id="hermeneia.config.schema.ProjectConfig.suggestions"></a>

#### suggestions *: [SuggestionConfig](#hermeneia.config.schema.SuggestionConfig)*

Suggestion configuration block.

<a id="hermeneia.config.schema.ProjectConfig.reporting"></a>

#### reporting *: [ReportingConfig](#hermeneia.config.schema.ReportingConfig)*

Reporting configuration block.

<a id="hermeneia.config.schema.ProjectConfig.inputs"></a>

#### inputs *: [InputsConfig](#hermeneia.config.schema.InputsConfig)*

Input-collection configuration block.

<a id="hermeneia.config.schema.ProjectConfig.terminology"></a>

#### terminology *: [TerminologyConfig](#hermeneia.config.schema.TerminologyConfig)*

Terminology configuration block.

<a id="hermeneia.config.schema.parse_project_config"></a>

### hermeneia.config.schema.parse_project_config(raw)

Validate a raw mapping and return the typed config object.

* **Parameters:**
  **raw** (*Mapping* *[*[*str*](https://docs.python.org/3/builtins/stdtypes.html#str) *,* [*object*](https://docs.python.org/3/builtins/functions.html#object) *]*  *|* *None*) – Raw value before validation.
* **Returns:**
  Resulting value produced by this call.
* **Return type:**
  [ProjectConfig](#hermeneia.config.schema.ProjectConfig)

<a id="module-hermeneia.config.profile"></a>

<a id="profile-resolution"></a>

## Profile resolution

Resolved profile construction with strict merge semantics.

<a id="hermeneia.config.profile.CliOverrides"></a>

### *class* hermeneia.config.profile.CliOverrides(profile_name=None, rule_ids=(), disabled_rule_ids=(), reporting_format=None, enable_experimental=None)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Clioverrides.

<a id="hermeneia.config.profile.CliOverrides.profile_name"></a>

#### profile_name *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

<a id="hermeneia.config.profile.CliOverrides.rule_ids"></a>

#### rule_ids *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), ...]* *= ()*

<a id="hermeneia.config.profile.CliOverrides.disabled_rule_ids"></a>

#### disabled_rule_ids *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), ...]* *= ()*

<a id="hermeneia.config.profile.CliOverrides.reporting_format"></a>

#### reporting_format *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

<a id="hermeneia.config.profile.CliOverrides.enable_experimental"></a>

#### enable_experimental *: [bool](https://docs.python.org/3/builtins/functions.html#bool) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

<a id="hermeneia.config.profile.ProfileResolver"></a>

### *class* hermeneia.config.profile.ProfileResolver(registry)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Merge rule defaults, language defaults, profile defaults, and overrides.

* **Parameters:**
  **registry** ([*RuleRegistry*](engine.md#hermeneia.engine.registry.RuleRegistry)) – Rule registry used to resolve implementations.

<a id="hermeneia.config.profile.ProfileResolver.__init__"></a>

#### \_\_init_\_(registry)

Initialize the instance.

<a id="hermeneia.config.profile.ProfileResolver.resolve"></a>

#### resolve(config, language_pack, cli=None)

Resolve.

* **Parameters:**
  * **config** ([*ProjectConfig*](#hermeneia.config.schema.ProjectConfig)) – Resolved configuration used by this operation.
  * **language_pack** ([*LanguagePack*](language.md#hermeneia.language.base.LanguagePack)) – Input value for `language_pack`.
  * **cli** ([*CliOverrides*](#hermeneia.config.profile.CliOverrides) *|* *None*) – Input value for `cli`.
* **Returns:**
  Resulting value produced by this call.
* **Return type:**
  [ResolvedProfile](rules-base.md#hermeneia.rules.base.ResolvedProfile)

<a id="module-hermeneia.config.loader"></a>

<a id="loader"></a>

## Loader

YAML configuration loading, and the location of the root and of the configuration file.

The root of a run is the folder from which Hermeneia finds its configuration file. The paths
written in that file and the paths of a SARIF log resolve against the root. Hodegos locates the
root and the file, as its specification states:
[https://github.com/esther-poniatowski/hodegos/blob/main/docs/specification.md](https://github.com/esther-poniatowski/hodegos/blob/main/docs/specification.md)

The root is the first folder of this order:

- the option `--root`;
- the folder named by the environment variable `HERMENEIA_ROOT`;
- the nearest ancestor of the current folder holding the configuration file at one of its places;
- the current folder.

The configuration file `hermeneia.yml` lies at one of three places of the root: the root itself,
its subfolder `.config/`, or its subfolder `config/`. Two places holding the file are an error,
unless `--config` names another file. A file kept in any other folder is named by `--config`.

<a id="hermeneia.config.loader.TOOL"></a>

### hermeneia.config.loader.TOOL *= Tool(name='hermeneia', extensions=('yml',), pyproject=False, stacked=False)*

the file `hermeneia.yml` and the variable
`HERMENEIA_ROOT`.

* **Type:**
  Convention of Hermeneia for Hodegos

<a id="hermeneia.config.loader.discover_configuration"></a>

### hermeneia.config.loader.discover_configuration(root=None, config=None, cwd=None, environ=None)

Return the root of a run and its configuration file, located through Hodegos.

* **Parameters:**
  * **root** (*Path* *|* *None*) – Value of the option `--root`, relative to the current folder. When None, Hodegos takes
    the root from `HERMENEIA_ROOT` or searches for it.
  * **config** (*Path* *|* *None*) – Value of the option `--config`, relative to the current folder.
  * **cwd** (*Path* *|* *None*) – Current folder; the working directory of the process when absent.
  * **environ** (*Mapping* *[*[*str*](https://docs.python.org/3/builtins/stdtypes.html#str) *,* [*str*](https://docs.python.org/3/builtins/stdtypes.html#str) *]*  *|* *None*) – Environment variables; those of the process when absent.
* **Returns:**
  The resolved root, and the configuration file. The file is `config` when named, else the
  single place of the root holding `hermeneia.yml`. A root without the file at any place
  gives None, and the built-in defaults apply.
* **Return type:**
  [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[Path, Path | None]
* **Raises:**
  [**ConfigError**](#hermeneia.config.schema.ConfigError) – If Hodegos rejects the request, or if the root names no folder. Hodegos rejects a named
      file that does not exist, and two places holding the file.

<a id="hermeneia.config.loader.load_project_config"></a>

### hermeneia.config.loader.load_project_config(path)

Load project config.

* **Parameters:**
  **path** (*Path* *|* *None*) – Path of the configuration file; the built-in defaults apply when absent.
* **Returns:**
  Resulting value produced by this call.
* **Return type:**
  [ProjectConfig](#hermeneia.config.schema.ProjectConfig)
