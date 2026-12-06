# Configuration

Configuration defines the effective lint policy: which rules run, how overrides resolve, and which report fields are emitted.
This page moves from structure to details: YAML shape, section responsibilities, field controls, then merge and validation behavior.
For execution workflow, see [Usage](usage.md); for rule behavior examples, see [Rule Registry](rule-registry.md); for command flags, see [CLI Reference](cli-reference.md).

## Configuration File

Hermeneia reads its configuration from the file `hermeneia.yml`. Without `--config`, [Hodegos](https://github.com/esther-poniatowski/hodegos/blob/main/docs/specification.md) searches three places of the root for this file:

- the root itself;
- its subfolder `.config/`;
- its subfolder `config/`.

Two places holding the file stop the run with an error naming both. Without any configuration file, the built-in defaults apply. Hodegos finds the root in the order stated by the entry `--root` of the [CLI Reference](cli-reference.md). Every path written in the configuration file is relative to the root. Therefore, the file can move between its places without an edit.

A configuration file kept in any other folder is named by `--config`, relative to the current folder. Hodegos searches no other folder. Without `--root` and `HERMENEIA_ROOT`, the root is then the current folder, unless the current folder or one of its ancestors holds `hermeneia.yml` at one of its places:

```sh
hermeneia lint --config settings/tools/hermeneia.yml notes.md
```

> [!NOTE]
> The configuration file is strict YAML validated by Pydantic models, so unknown fields, unknown
> rule ids, and type mismatches fail early.

## Typical Format

Start from this YAML shape, then adjust each section in the field reference below.

```yaml
profile:
  name: research
  audience: specialist
  genre: research_note
  section: body
  register: formal

language:
  code: en

runtime:
  strict_validation: true
  experimental_rules: false
  debug: false
  embeddings:
    backend: none

rules:
  active:
    - syntax.sentence_length
    - syntax.passive_voice
    - paragraph.topic_sentence
  disabled:
    - vocabulary.contraction
  overrides:
    syntax.sentence_length:
      options:
        max_words: 24
        apply_block_kinds: [paragraph, table_cell, admonition]
        exclude_block_kinds: [heading]
      severity: warning
      weight: 1.1
    linkage.banned_transition:
      extra_patterns:
        - as a consequence
      silenced_patterns:
        - note that
    reference.generic_link_text:
      options:
        reference_labels: [lemma, theorem, corollary]
        procedural_terms: [note, analysis, specialization, derivation]
    terminology.acronym_burden:
      options:
        ignore_sentence_patterns:
          - '^\\s*\\[![A-Z][A-Z0-9_-]*\\](?:\\s+.*)?$'
        ignore_acronym_tokens: [TODO]
    structure.opening_sentence_presence:
      options:
        min_opening_words: 10
        forbidden_block_kinds: [list, table, code_block, display_math]
    structure.section_opener_block_kind:
      options:
        blocked_block_kinds: [list, table, code_block, display_math]
        apply_heading_levels: [2, 3]

scoring:
  aggregation: hierarchical
  output: [layer_scores, global_score, violation_list]

suggestions:
  enabled: true
  default_mode: tactic_only

reporting:
  format: text
  sort_by: severity_desc
```

## Section Overview

Use this map to locate the section that controls the behavior to tune.

| Section | What it controls |
| --- | --- |
| `profile` | Base preset and audience/genre metadata used to resolve rule policy context |
| `language` | Language-pack selection |
| `runtime` | Validation strictness, debug/experimental flags, external modules, embedding backend |
| `rules` | Active/disabled rule sets and per-rule overrides |
| `scoring` | Score aggregation mode and emitted score payload fields |
| `suggestions` | Revision-plan generation and default suggestion mode |
| `reporting` | Render format and report sort preference |

## Field Reference

This reference is organized by top-level section in the same order as the YAML template.

### Profile

`profile` selects the base preset and optional contextual metadata overrides.

| Field | Type | Default | Control |
| --- | --- | --- | --- |
| `name` | `str` | `research` | Selects the profile preset used for active rules and preset overrides |
| `audience` | `str \| null` | preset value | Overrides resolved profile audience metadata |
| `genre` | `str \| null` | preset value | Overrides resolved profile genre metadata |
| `section` | `str \| null` | preset value | Overrides resolved profile section metadata |
| `register` | `str \| null` | preset value | Overrides resolved profile register metadata |

`audience`, `genre`, `section`, and `register` do not select rules directly; they expose contextual metadata to rule logic and reporting.

Built-in profile names are `research`, `strict`, `pedagogical`, and `math`.

### Language

`language` controls which language pack contributes lexicons and defaults.

| Field | Type | Default | Control |
| --- | --- | --- | --- |
| `code` | `str` | `en` | Selects the language pack loaded by the runtime |
| `pack` | `str \| null` | `null` | Reserved for pack variants; parsed but not applied by the current CLI runtime |

### Runtime

`runtime` controls optional runtime capabilities and validation behavior.

| Field | Type | Default | Control |
| --- | --- | --- | --- |
| `strict_validation` | `bool` | `true` | Enables strict config/rule-id validation |
| `experimental_rules` | `bool` | `false` | Enables rules marked experimental |
| `debug` | `bool` | `false` | Propagates debug capability to rule runtime context |
| `external_rule_modules` | `list[str]` | `[]` | Loads external modules exposing `register(registry)` before analysis |
| `embeddings.backend` | `none \| sentence_transformers` | `none` | Selects optional embedding backend |
| `embeddings.model` | `str` | `sentence-transformers/all-MiniLM-L6-v2` | Model identifier used when embeddings backend is enabled |

### Rules

`rules` controls activation sets and per-rule policy overrides.

| Field | Type | Default | Control |
| --- | --- | --- | --- |
| `active` | `list[str] \| null` | `null` | Explicit active rule set; when omitted, profile preset active rules are used |
| `disabled` | `list[str]` | `[]` | Rule ids removed after active-set resolution |
| `overrides` | `map[str, override]` | `{}` | Per-rule override objects keyed by rule id |

Override object fields:

| Field | Type | Control |
| --- | --- | --- |
| `enabled` | `bool \| null` | Enables/disables one rule explicitly |
| `severity` | `info \| warning \| error \| null` | Overrides default severity |
| `weight` | `float \| null` | Overrides scoring weight |
| `options` | `map[str, object]` | Rule-specific options validated by each rule options model, plus global block-kind gate keys |
| `extra_patterns` | `list[str]` | Additive pattern extensions for rules that consume pattern lists |
| `silenced_patterns` | `list[str]` | Additive pattern silencing for rules that consume pattern lists |

Global options available for every rule inside `overrides.<rule_id>.options`:

| Field | Type | Control |
| --- | --- | --- |
| `apply_block_kinds` | `list[str]` | Keep only violations mapped to these block kinds |
| `exclude_block_kinds` | `list[str]` | Drop violations mapped to these block kinds |

Supported block-kind names are: `heading`, `paragraph`, `list`, `list_item`, `block_quote`, `table`, `table_row`, `table_cell`, `code_block`, `display_math`, `footnote`, `admonition`.

### Selected Rule Options

This subsection documents frequently tuned options for recently added rules.

#### Citation Rules

`reference.citation_as_agent` options:

| Option | Type | Effect |
| --- | --- | --- |
| `citation_styles` | `list[str]` | Built-in citation style names to match |
| `citation_tag_pattern` | `str` | Regular expression used to match citation tags |
| `citation_tag_patterns` | `list[str]` | Additional citation regex patterns merged with selected styles |
| `agent_verbs` | `list[str]` | Verbs that trigger citation-as-subject detection |
| `object_verbs` | `list[str]` | Verbs that trigger citation-as-object detection |
| `forbidden_prepositions` | `list[str]` | Prepositions that should not introduce citation tags |
| `context_nouns` | `list[str]` | Context nouns used to detect citation-container phrasing |

`reference.citation_tail_parenthetical` options:

| Option | Type | Effect |
| --- | --- | --- |
| `citation_styles` | `list[str]` | Built-in citation style names to match |
| `citation_tag_pattern` | `str` | Regular expression used to match citation tags |
| `citation_tag_patterns` | `list[str]` | Additional citation regex patterns merged with selected styles |

Built-in `citation_styles` values are:
`key_year_bracket`, `key_bracket`, `numeric_bracket`, `author_year_parenthetical`, `pandoc_citekey`.

Minimal example:

```yaml
rules:
  overrides:
    reference.citation_as_agent:
      options:
        citation_styles: [numeric_bracket]
        citation_tag_patterns: ["\\[(?:RFC\\d+)\\]"]
        agent_verbs: [shows, proves]
        forbidden_prepositions: [in, within]
    reference.citation_tail_parenthetical:
      options:
        citation_styles: [author_year_parenthetical]
```

#### Structural Metalanguage

`reference.structural_metalanguage` options:

| Option | Type | Effect |
| --- | --- | --- |
| `structural_terms` | `list[str]` | Terms treated as structural containers (`section`, `paragraph`, ...) |
| `position_terms` | `list[str]` | Positional markers used in container references (`above`, `below`, ...) |

Minimal example:

```yaml
rules:
  overrides:
    reference.structural_metalanguage:
      options:
        structural_terms: [section, subsection, paragraph]
        position_terms: [above, below, earlier, later]
```

#### Multi-Action Sentences

`syntax.multi_action_sentence` options:

| Option | Type | Effect |
| --- | --- | --- |
| `max_load_bearing_verbs` | `int` | Maximum allowed count of load-bearing verbs per sentence |
| `require_coordination_marker` | `bool` | Only flag when a coordination signal is present |
| `coordination_markers` | `list[str]` | Markers counted as coordination signals (`and`, `while`, `;`, ...) |

Minimal example:

```yaml
rules:
  overrides:
    syntax.multi_action_sentence:
      options:
        max_load_bearing_verbs: 2
        require_coordination_marker: true
        coordination_markers: [and, while, whereas, then, ";"]
        apply_block_kinds: [paragraph, table_cell]
```

#### Cardinality Framing

`vocabulary.cardinality_framing` options:

| Option | Type | Effect |
| --- | --- | --- |
| `target_terms` | `list[str]` | Taxonomy target nouns after cardinality terms |
| `number_words` | `list[str]` | Number words recognized in cardinality patterns |

Minimal example:

```yaml
rules:
  overrides:
    vocabulary.cardinality_framing:
      options:
        target_terms: [dimensions, factors, categories]
        number_words: [two, three, four]
```

#### Filler Noun Scaffolding

`vocabulary.filler_noun_scaffolding` options:

| Option | Type | Effect |
| --- | --- | --- |
| `filler_terms` | `list[str]` | Terms treated as low-information scaffolding nouns |

Minimal example:

```yaml
rules:
  overrides:
    vocabulary.filler_noun_scaffolding:
      options:
        filler_terms: [aspect, thing, item]
```

#### Declarative Headings

`structure.declarative_heading` options:

| Option | Type | Effect |
| --- | --- | --- |
| `apply_heading_levels` | `int \| list[int]` | Restricts checks to selected heading levels |
| `forbid_question_headings` | `bool` | Flags headings ending in `?` |
| `forbid_imperative_headings` | `bool` | Flags imperative heading openings |
| `imperative_verbs` | `list[str]` | Verbs treated as imperative heading starts |

Minimal example:

```yaml
rules:
  overrides:
    structure.declarative_heading:
      options:
        apply_heading_levels: [2, 3]
        forbid_question_headings: true
        forbid_imperative_headings: true
        imperative_verbs: [define, assume, prove]
```

### Scoring

`scoring` controls score computation mode and emitted score payload fields.

| Field | Type | Default | Control |
| --- | --- | --- | --- |
| `aggregation` | `str` | `hierarchical` | Selects scoring aggregation strategy; current runtime accepts `hierarchical` only |
| `output` | `list[str]` | `["layer_scores", "global_score", "violation_list"]` | Selects score payload fields emitted in reports |

If `output` omits both `layer_scores` and `global_score`, score computation is skipped.

### Suggestions

`suggestions` controls revision-plan generation behavior.

| Field | Type | Default | Control |
| --- | --- | --- | --- |
| `enabled` | `bool` | `true` | Enables revision-plan generation |
| `default_mode` | `str` | `tactic_only` | Default suggestion mode used by the revision planner |

### Reporting

`reporting` controls output rendering defaults.

| Field | Type | Default | Control |
| --- | --- | --- | --- |
| `format` | `text \| json \| compact` | `text` | Selects CLI output format when `--format` is not passed |
| `sort_by` | `str` | `severity_desc` | Parsed and validated; not yet applied by current renderer |

### Inputs

`inputs` controls which files a directory target yields.

| Field | Type | Default | Control |
| --- | --- | --- | --- |
| `kinds` | list of `markdown \| yaml \| python \| commit` | `[markdown]` | Source kinds collected from a directory |
| `exclude_dirs` | list of names | `[]` | Directory names skipped at any depth, such as `_backup` or `_inbox` |
| `frontmatter_keys` | list of keys | `[]` | Keys of the YAML frontmatter of a Markdown document whose values are linted as prose, such as `purpose` |

A structured source is projected to Markdown before analysis, one paragraph per prose string, and each finding is located on its source line. [Merismos](https://github.com/esther-poniatowski/merismos) locates the string values and the comments, the docstrings, and the subject and body of a commit message. The key holding a value is the last key of its field path, which `anagraphe-read` derives from the JSON Pointer given by Merismos. A source that does not parse in its format contributes no string. The prose strings depend on the kind of source:

- a YAML file contributes its string values of at least three words and its comments, each block of consecutive comment lines being read as one string;
- a Python module contributes its docstrings and its comments, without the section headers, the specification lines of entries and the doctests of its docstrings, and without the comments holding a directive, such as `noqa`;
- a commit message contributes its subject and its body paragraphs, without its final block of trailers and its `#` lines.

The values of the keys listed in `frontmatter_keys` form a structured source of their own, read from the frontmatter that Merismos locates between two `---` lines, located on their lines of the Markdown document, whose body is analysed as usual.

Only the rules of the surface and discourse layers apply to a structured source, since its strings are independent of each other. The rule `structure.field_form` checks each string against the form of its kind. Its option `forms` declares the form of the values of a key: `gloss`, `paragraph` or `label`. A declared form outranks the form read from the construction of the string:

```yaml
rules:
  overrides:
    structure.field_form:
      options:
        forms: {purpose: gloss, contribution: gloss}
```

### Terminology

`terminology` declares the terms of a project. The nominalization rule reads each declared term as a named quantity and exempts it.

| Field | Type | Default | Control |
| --- | --- | --- | --- |
| `terms` | list of terms | `[]` | Terms listed in the configuration |
| `files` | list of `{path, select}` | `[]` | Files declaring terms: `path` is a glob relative to the root, and `select` a [field-path pattern](https://github.com/esther-poniatowski/anagraphe/blob/main/docs/specification/field-paths.md) of Anagraphe, where `*` names every value of a mapping and `[*]` every item of a sequence, such as `terms.*.label`. A sequence named by the pattern yields its items |

```yaml
terminology:
  terms: [finding, violation]
  files:
    - {path: "lexicon/*.glossary.yml", select: "terms.*.label"}
```

## Merge and Resolution Semantics

After parsing, the engine combines multiple policy layers into one effective rule policy.

Rule settings are resolved in this order:

1. Rule metadata defaults
2. Language-pack defaults
3. Profile preset overrides
4. User overrides

Field semantics:

- Scalars replace.
- Mappings deep-merge recursively.
- Lists replace.
- `extra_patterns` and `silenced_patterns` are additive (concatenated by layer).

## Strict Validation Rules

These checks prevent silent policy drift and keep rule behavior auditable across runs.

- Unknown rule ids in `active`, `disabled`, `overrides`, language defaults, or profile defaults are errors.
- Unknown override fields are errors.
- Options model validation errors are surfaced with rule id context.
- Global block-kind gate options (`apply_block_kinds`, `exclude_block_kinds`) are validated for every rule, including rules with strict options models.
- `reference.generic_link_text` options accept only `reference_labels` and `procedural_terms`.
- `terminology.acronym_burden` options accept `min_acronym_mentions_for_overuse`, `max_acronym_to_full_form_ratio`, `ignore_sentence_patterns`, and `ignore_acronym_tokens`.
- `structure.opening_sentence_presence` options accept `min_opening_words` and `forbidden_block_kinds`.
- `structure.section_opener_block_kind` options accept `blocked_block_kinds` and `apply_heading_levels`.
- `math.display_math` options accept `require_leadin` and `require_leadin_colon`.
- `reference.citation_as_agent` options accept `citation_styles`, `citation_tag_pattern`, `citation_tag_patterns`, `agent_verbs`, `object_verbs`, `forbidden_prepositions`, and `context_nouns`.
- `reference.citation_tail_parenthetical` options accept `citation_styles`, `citation_tag_pattern`, and `citation_tag_patterns`.
- `reference.structural_metalanguage` options accept `structural_terms` and `position_terms`.
- `vocabulary.cardinality_framing` options accept `target_terms` and `number_words`.
- `vocabulary.filler_noun_scaffolding` options accept `filler_terms`.
- `structure.declarative_heading` options accept `apply_heading_levels`, `forbid_question_headings`, `forbid_imperative_headings`, and `imperative_verbs`.
- Language-pack `supported_rules` (when declared) is enforced as a rule allowlist.

## Heuristic Sensitivity Tuning

The rule set mixes deterministic constraints and heuristic diagnostics.
Specifically, deterministic checks encode direct policy requirements, whereas heuristic checks surface likely reader-friction signals.
Accordingly, use severities, weights, and profile overrides to tune tolerance without disabling entire quality dimensions.
