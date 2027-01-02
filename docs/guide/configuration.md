# Configuration

Configuration defines the effective lint policy: which rules run, how overrides resolve, and which report fields are emitted. This page moves from structure to details: YAML shape, section responsibilities, field controls, then merge and validation behavior. For execution workflow, see [Usage](usage.md); for rule behavior examples, see [Rule Registry](rule-registry.md); for command flags, see [CLI Reference](cli-reference.md).

## Configuration File

The configuration of Hermeneia is read from the file `hermeneia.yml`. Without the option `--config`, this file is searched for by the library [Hodegos](https://github.com/esther-poniatowski/hodegos/blob/main/docs/specification.md) at three places of the root:

- the root itself;
- its subfolder `.config/`;
- its subfolder `config/`.

When two of these places hold the file, the run is stopped with an error naming both. Without any configuration file, the built-in defaults apply. The root is found in the order stated under the option `--root` of the [CLI Reference](cli-reference.md). Every path written in the configuration file is relative to the root. Therefore, the file can move between its places without an edit.

A configuration file kept in any other folder must be named by the option `--config`, relative to the current folder, because no other folder is searched. Without the option `--root` and the variable `HERMENEIA_ROOT`, the root is then the current folder, unless the current folder or one of its ancestors holds `hermeneia.yml` at one of its places:

```sh
hermeneia lint --config settings/tools/hermeneia.yml notes.md
```

> [!NOTE]
> The configuration file is strict YAML validated by Pydantic models, so unknown fields, unknown rule ids, and type mismatches fail early.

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
        ignore_acronym_tokens:
          add: [SARIF]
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

The behavior controlled by each section is given in the table below.

| Section | Controlled behavior |
| --- | --- |
| `profile` | Base preset and audience/genre metadata used to resolve rule policy context |
| `language` | Language-pack selection |
| `runtime` | Validation strictness, debug/experimental flags, external modules, embedding backend |
| `rules` | Active/disabled rule sets and per-rule overrides |
| `scoring` | Score aggregation mode and emitted score payload fields |
| `suggestions` | Revision-plan generation and default suggestion mode |
| `reporting` | Render format and report sort preference |
| `inputs` | Files analyzed in a directory target, and frontmatter values analyzed in every Markdown document |
| `term_lists` | Named sets of words and phrases for rule options |
| `terminology` | Terms of the project, exempted from the rules on nominalizations |

## Field Reference

This reference is organized by top-level section in the same order as the YAML template.

### Profile

The base preset is selected in the section `profile`, where its contextual metadata can also be overridden.

| Field | Type | Default | Control |
| --- | --- | --- | --- |
| `name` | `str` | `research` | Selects the profile preset used for active rules and preset overrides |
| `audience` | `str \| null` | preset value | Overrides resolved profile audience metadata |
| `genre` | `str \| null` | preset value | Overrides resolved profile genre metadata |
| `section` | `str \| null` | preset value | Overrides resolved profile section metadata |
| `register` | `str \| null` | preset value | Overrides resolved profile register metadata |

Rules are not selected directly by the keys `audience`, `genre`, `section`, and `register`. Through these keys, contextual metadata are exposed to the rules and to reporting.

Built-in profile names are `research`, `strict`, `pedagogical`, and `math`.

### Language

The language pack that contributes lexicons and defaults is selected in the section `language`.

| Field | Type | Default | Control |
| --- | --- | --- | --- |
| `code` | `str` | `en` | Selects the language pack loaded by the runtime |
| `pack` | `str \| null` | `null` | Reserved for pack variants; parsed but not applied by the current CLI runtime |

### Runtime

Optional runtime capabilities and validation behavior are controlled in the section `runtime`.

| Field | Type | Default | Control |
| --- | --- | --- | --- |
| `strict_validation` | `bool` | `true` | Enables strict config/rule-id validation |
| `experimental_rules` | `bool` | `false` | Enables rules marked experimental |
| `debug` | `bool` | `false` | Propagates debug capability to rule runtime context |
| `external_rule_modules` | `list[str]` | `[]` | Loads external modules exposing `register(registry)` before analysis |
| `embeddings.backend` | `none \| sentence_transformers` | `none` | Selects optional embedding backend |
| `embeddings.model` | `str` | `sentence-transformers/all-MiniLM-L6-v2` | Model identifier used when embeddings backend is enabled |

### Rules

The sets of active and disabled rules, and the overrides of each rule, are controlled in the section `rules`.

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

Global options available for every rule inside the key `overrides.<rule_id>.options`:

| Field | Type | Control |
| --- | --- | --- |
| `apply_block_kinds` | `list[str]` | Keep only violations mapped to these block kinds |
| `exclude_block_kinds` | `list[str]` | Drop violations mapped to these block kinds |

Supported block-kind names are: `heading`, `paragraph`, `list`, `list_item`, `block_quote`, `table`, `table_row`, `table_cell`, `code_block`, `display_math`, `footnote`, `admonition`.

### Selected Rule Options

Frequently tuned options of recently added rules are documented below.

#### Citation Rules

Options of the rule `reference.citation_as_agent`:

| Option | Type | Effect |
| --- | --- | --- |
| `citation_styles` | `list[str]` | Built-in citation style names to match |
| `citation_tag_pattern` | `str` | Regular expression used to match citation tags |
| `citation_tag_patterns` | `list[str]` | Additional citation regex patterns merged with selected styles |
| `agent_verbs` | `list[str]` | Verbs that trigger citation-as-subject detection |
| `object_verbs` | `list[str]` | Verbs that trigger citation-as-object detection |
| `forbidden_prepositions` | `list[str]` | Prepositions that should not introduce citation tags |
| `context_nouns` | `list[str]` | Context nouns used to detect citation-container phrasing |

Options of the rule `reference.citation_tail_parenthetical`:

| Option | Type | Effect |
| --- | --- | --- |
| `citation_styles` | `list[str]` | Built-in citation style names to match |
| `citation_tag_pattern` | `str` | Regular expression used to match citation tags |
| `citation_tag_patterns` | `list[str]` | Additional citation regex patterns merged with selected styles |

The built-in values of the option `citation_styles` are: `key_year_bracket`, `key_bracket`, `numeric_bracket`, `author_year_parenthetical`, `pandoc_citekey`.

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

Options of the rule `reference.structural_metalanguage`:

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

Options of the rule `syntax.multi_action_sentence`:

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

Options of the rule `vocabulary.cardinality_framing`:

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

Options of the rule `vocabulary.filler_noun_scaffolding`:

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

Options of the rule `structure.declarative_heading`:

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

The mode of score computation and the score fields emitted in reports are controlled in the section `scoring`.

| Field | Type | Default | Control |
| --- | --- | --- | --- |
| `aggregation` | `str` | `hierarchical` | Selects scoring aggregation strategy; current runtime accepts `hierarchical` only |
| `output` | `list[str]` | `["layer_scores", "global_score", "violation_list"]` | Selects score payload fields emitted in reports |

If both values `layer_scores` and `global_score` are omitted from the key `output`, score computation is skipped.

### Suggestions

The generation of the revision plan is controlled in the section `suggestions`.

| Field | Type | Default | Control |
| --- | --- | --- | --- |
| `enabled` | `bool` | `true` | Enables revision-plan generation |
| `default_mode` | `str` | `tactic_only` | Default suggestion mode used by the revision planner |

### Reporting

The default rendering of the output is controlled in the section `reporting`.

| Field | Type | Default | Control |
| --- | --- | --- | --- |
| `format` | `text \| json \| compact \| sarif` | `text` | Selects CLI output format when `--format` is not passed |
| `sort_by` | `str` | `severity_desc` | Parsed and validated; not yet applied by current renderer |

### Inputs

The files analyzed in a directory target, and the frontmatter values analyzed in every Markdown document, are selected in the section `inputs`.

| Field | Type | Default | Control |
| --- | --- | --- | --- |
| `kinds` | list of `markdown \| yaml \| python \| commit` | `[markdown]` | Source kinds collected from a directory |
| `exclude_dirs` | list of names | `[]` | Directory names skipped at any depth, such as `_backup` or `_inbox` |
| `frontmatter_keys` | list of keys | `[]` | Keys of the YAML frontmatter of a Markdown document whose values are linted as prose, such as `purpose` |

A structured source is projected to Markdown before analysis, one paragraph per prose string, and each finding is located on its source line. The string values, the comments, the docstrings, and the subject and body of a commit message are located by the library [Merismos](https://github.com/esther-poniatowski/merismos). The key holding each value is also named by this library, and is the key of the sequence for an item. A source that does not parse in its format contributes no string, and is reported by a finding of the rule `target/unparsable-file`. Only strings of at least three words are analyzed. The prose strings depend on the kind of source:

- in a YAML file, the string values and the comments, each block of consecutive comment lines being read as one string;
- in a Python module, the docstrings and the comments, without the section headers, the specification lines of entries and the doctests of the docstrings, and without the comments holding a directive, such as `noqa`;
- in a commit message, the subject and the body paragraphs, without the final block of trailers and the `#` lines.

The values of the keys listed in the field `frontmatter_keys` form a structured source of their own. They are read from the frontmatter located by Merismos between two `---` lines, and their findings are located on their lines of the Markdown document. The body of the document is analysed as usual.

Phrasing and style are checked by Hermeneia in the prose of each structured source, whereas the form of each field is checked by the owner of the format. For example, whether a gloss may end in a question mark is decided by that owner. This boundary is explained in [ADR 0008](../adr/0008-geonexus-boundary.md).

### Term lists

To share terms across rules, a project can declare named lists under the key `term_lists`. Each name must be written in lowercase letters or digits, with hyphens between words. The names must differ from those in the language pack.

Three keys are accepted by a rule option that selects terms.

| Key | Effect |
| --- | --- |
| `lists` | Union of the named lists from the language pack and the project |
| `add` | Terms added to that union |
| `remove` | Terms excluded from the result, including terms supplied by the key `add` |

The default lists remain in use when only the key `add` is supplied by an override. If the key `lists` is supplied, then the defaults are replaced by the lists named there. Each rule selected by the profile must refer to known lists.

In the example below, field terms are added to two rules. The phrases "simple cell" and "best approximation" are exempted from the rule `vocabulary.evaluative_adjective`. The verb "prefer" with "neuron" as its subject is exempted from the rule `vocabulary.anthropomorphic_verb`.

```yaml
term_lists:
  neural-relations: [neuron prefer]

rules:
  overrides:
    vocabulary.evaluative_adjective:
      options:
        exempt_phrases:
          add: [simple cell, best approximation]
    vocabulary.anthropomorphic_verb:
      options:
        exempt_pairs:
          lists: [neural-relations]
```

Each entry of the option `exempt_phrases` must be the written modifier followed by the lemma of the noun. For example, "simple cells" is covered by the entry `simple cell`.

Each entry of the option `exempt_pairs` must be the lemma of the subject followed by the lemma of the verb. For example, "The neuron prefers a feature." is covered by the entry `neuron prefer`, whereas "The neuron wants a reward." is still reported by the rule.

### Terminology

The terms of a project are declared in the section `terminology`. Each declared term is read as a named quantity by the rules `vocabulary.nominalization` and `vocabulary.stacked_nominalization_chain`, and is therefore exempted from them. Both rules compare single words, so a term of several words has no effect.

| Field | Type | Default | Control |
| --- | --- | --- | --- |
| `terms` | list of terms | `[]` | Terms listed in the configuration |

```yaml
terminology:
  terms: [finding, violation]
```

## Merge and Resolution Semantics

After parsing, multiple policy layers are combined into one effective rule policy.

Rule settings are resolved in this order:

1. Rule metadata defaults
2. Language-pack defaults
3. Profile preset overrides
4. User overrides

Field semantics:

- Scalars replace.
- Mappings deep-merge recursively.
- Lists replace.
- The fields `extra_patterns` and `silenced_patterns` are additive (concatenated by layer).

## Strict Validation Rules

These checks prevent silent policy drift and keep rule behavior auditable across runs.

- Unknown rule ids in the keys `active`, `disabled` and `overrides`, in language defaults, or in profile defaults are errors.
- Unknown override fields are errors.
- Options model validation errors are surfaced with rule id context.
- Global block-kind gate options (`apply_block_kinds`, `exclude_block_kinds`) are validated for every rule, including rules with strict options models.
- The field `supported_rules` of a language pack, when declared, is enforced as an allowlist of rules.
- The only options accepted by each of the following rules, besides the global block-kind gate options, are:
  - `reference.generic_link_text`: `reference_labels` and `procedural_terms`;
  - `terminology.acronym_burden`: `min_acronym_mentions_for_overuse`, `max_acronym_to_full_form_ratio`, `ignore_sentence_patterns`, `ignore_annotation_flags`, and `ignore_acronym_tokens`. For the option `ignore_acronym_tokens`, a word set is composed from term lists, with the default list `callout-labels`;
  - `structure.opening_sentence_presence`: `min_opening_words` and `forbidden_block_kinds`;
  - `structure.section_opener_block_kind`: `blocked_block_kinds` and `apply_heading_levels`;
  - `math.display_followup_interpretation`: `min_display_chars`, `placement` and `group_consecutive`. The value of the option `placement` is `after` by default, and can be `before` or `either`. Set the option `group_consecutive: true` to check adjacent displays together;
  - `reference.citation_as_agent`: `citation_styles`, `citation_tag_pattern`, `citation_tag_patterns`, `agent_verbs`, `object_verbs`, `forbidden_prepositions`, and `context_nouns`;
  - `reference.citation_tail_parenthetical`: `citation_styles`, `citation_tag_pattern`, and `citation_tag_patterns`;
  - `reference.structural_metalanguage`: `structural_terms` and `position_terms`;
  - `vocabulary.cardinality_framing`: `target_terms` and `number_words`;
  - `vocabulary.filler_noun_scaffolding`: `filler_terms`;
  - `structure.declarative_heading`: `apply_heading_levels`, `forbid_question_headings`, `forbid_imperative_headings`, and `imperative_verbs`.
- The options read by the rule `math.display_math` are `require_leadin` and `require_leadin_colon`. An unknown option of this rule is not reported.

## Heuristic Sensitivity Tuning

The rule set mixes deterministic constraints and heuristic diagnostics. Direct policy requirements are encoded in the deterministic checks, whereas likely signals of reader friction are reported by the heuristic checks. To tune tolerance without disabling entire quality dimensions, use severities, weights, and profile overrides.
