# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/), and this project adheres to [Semantic Versioning](https://semver.org/).

## [Unreleased]

### Removed

- **Breaking:** the rule `structure.field_form` is retired. Remove it from active and disabled rule lists and from overrides. Hermeneia still checks prose in YAML values.
  If `rules.active` listed only this rule, omit `rules.active` to restore the preset. On the command line, remove the corresponding `--rule` or `--disable-rule` option.
- **Breaking:** Hermeneia now assigns the kind `FieldKind.VALUE` to each YAML prose value. The enum member `FieldKind.LABEL` and the constant `LABEL_KEYS` are retired. The attribute `FieldString.key` gives the original key when the value has one.

### Fixed (prose scope)

- Source rules check only the Markdown body. Hermeneia checks each selected frontmatter value once, on its original line.
- The rule `terminology.acronym_burden` counts acronyms and their full forms in prose outside inline code and formulas.

### Changed (displays and openers)

- The rule `math.display_followup_interpretation` now accepts the option `placement`. With `group_consecutive: true`, one sentence can interpret adjacent displays.
- The rule `paragraph.vague_rhetorical_opener` now checks the sentence before "In this context" or "In this regard" for words such as "assume" or "if".

### Fixed (familiar register)

The three register rules now cover blocks of kind `heading`. Responses marked with the symbol `□` are exempt after a question or within a questionnaire. A nested checklist restores the checks for its section.

The three rules skip questionnaire prompts ending in `: □ yes □ no` or `? □ yes □ no` in either order. Outside questionnaires, the rules skip only first-person prompts with these choices. In checklists, the rules check every prompt.

The three rules skip cited titles in Markdown link labels that follow the pattern `Author (year). Title`.

- The rule `vocabulary.evaluative_adjective` exempts spatial modifiers, temporal uses of "right", configured compounds and comparatives with an explicit criterion.
- The rule `vocabulary.vague_verb` exempts "stay" with an explicit property or bound, literal landings and literal loss of data, information or completed work. The rule still reports "lost in a flood of detail". Compound adjectives such as "short-lived" are exempt.
- The rule `vocabulary.anthropomorphic_verb` exempts imperatives. Projects can add subject and verb pairs under the option `exempt_pairs`. The default set is empty.

### Changed (unanalyzed files)

- When a file cannot be read as UTF-8 text, the report gives the file one result of the rule `target/unreadable-file`, at level `error`. The other files keep their results. Formerly, the command stopped with exit code 2 and wrote no report.
- When a YAML file, a YAML frontmatter or a Python module does not parse, the report gives the file one result of the rule `target/unparsable-file`, at level `error`. Formerly, the command skipped the source without a report. When only the frontmatter of a Markdown file fails to parse, the body of the file keeps its results.
- When the report has the format `sarif`, the run counts as complete despite these results, since the findings profile of Elenchos assigns their repair to the target. The `json` report lists the unanalyzed files under the key `unanalyzed`.

### Changed (term lists)

- **Breaking:** six rules compose their word sets from named term lists. Each option that composes a word set takes three keys: `lists` names the joined lists, `add` adds words and `remove` removes words. An override with the key `add` alone keeps the default lists. These options replace the former options of the lexicons:
  - `vocabulary.nominalization`: `exempt` replaces `allow_lexicalized_noun_exception` and `extra_lexicalized_nouns`;
  - `vocabulary.stacked_nominalization_chain`: `exempt`, with the default lists of `vocabulary.nominalization`;
  - `vocabulary.evaluative_adjective`: `terms` and `exempt_phrases`;
  - `vocabulary.vague_verb`: `terms`;
  - `vocabulary.anthropomorphic_verb`: `terms` and `human_subjects`;
  - `terminology.acronym_burden`: `ignore_acronym_tokens`, with the default list `callout-labels`, in place of a sequence of tokens. Formerly, when an override named its own tokens, the six default tokens were dropped. An override that adds a token under the key `add` keeps them.
- The English pack holds the term lists by category, such as `baseless-nouns` or `speech-verbs`. Each list gathers words that share one property.
- The key `term_lists` of the configuration adds the lists of a project. An option joins a project list by its name, as it joins the lists of the pack. Before any document is read, the profile refuses an unknown list, and a project list that takes the name of a pack list.
- The terms of `terminology.terms` fill the list `declared-terms`. Both rules of process nouns join this list by default.

### Added (familiar register)

The profiles `research`, `strict`, `pedagogical` and `math` enable all three register rules. Projects can add field terms through the options `exempt_phrases` and `exempt_pairs`.

All three rules use the severity `warning`. Each rule reads the words from its option `terms` and skips quoted words.

- `vocabulary.evaluative_adjective`: an adjective or an adverb that judges an object against no stated criterion, such as "good", "easy" or "elegant". A technical pair, such as "simple eigenvalue", is left out.
- `vocabulary.vague_verb`: an everyday verb in place of a precise verb, such as "go", "stay" or "end up". The verb "do" is reported only with a subject before it and a direct object, as in "the vault does the same".
- `vocabulary.anthropomorphic_verb`: a verb that attributes a mind or a voice to a subject other than a person, such as "the rule says" or "the parser wants". The option `human_subjects` selects the subjects that count as persons, and its key `add` takes the names of persons.

### Changed (process nouns)

- `vocabulary.nominalization` skips the nouns that no verb of the same meaning forms, such as "session", "version" or "environment", through the term list `baseless-nouns`.
- `vocabulary.nominalization` skips the indefinite pronouns, because `vocabulary.indefinite_reference` reports them.
- The nouns "documentation", "implementation" and "configuration" move to the term list `software-artifacts`. The rule joins this list by default.

### Fixed (rule activation)

- **Breaking:** an override with `enabled: true` adds its rule to the active set. The field formerly set a flag on a rule outside the preset, and that rule never ran. The list `disabled` still removes the rule, and the option `--rule` of `hermeneia lint` still replaces the active set.

### Added (kind of a component)

- The rule `vocabulary.component_kind` joins the four profiles, at severity `info`. The name of a component, such as a command, a key or a package, is reported when it stands without a noun of its kind. Proper names, such as those of tools, can be added to the code spans with the option `names`. Each finding is a question.

### Added (known subjects and modality)

Six rules join the four profiles, at severity `info`. Each finding is a question, to be decided by reading the clause. The text reported by each rule is:

- `linkage.clause_subject`: an adverbial, comparative or relative clause whose subject may be new to the reader.
- `linkage.displaced_topic`: a definite noun phrase of the previous sentence repeated as an object behind a new subject.
- `linkage.row_subject`: a subject, in a table cell, absent from the earlier cells of the row and from the text before the table.
- `linkage.component_subject`: a technical component, such as a script or a package, as the subject of an active verb with an object. The list of these components can be replaced with the option `components`.
- `linkage.actor_indicative`: an action of a reader, an author or a document stated in the present indicative. The list of these subjects can be replaced with the option `actors`.
- `linkage.removed_modal`: each line that lost a modal since the base revision, under the option `--changed`.

### Fixed (options and configuration)

- **Breaking:** without `--profile`, `hermeneia lint` applies the key `profile.name` of the configuration. The default `research` of the option formerly took precedence over the key, so the key had no effect. A configuration naming another profile now changes the active rules and their settings. The option still takes precedence when it is given.
- **Breaking:** without `--experimental`, `hermeneia lint` applies the key `runtime.experimental_rules` of the configuration. The absent option formerly disabled the experimental rules, whatever the key. A configuration setting the key to `true` now runs the experimental rules that it activates.

### Removed (link targets)

- **Breaking:** the rule `reference.raw_anchor` is deleted, and leaves the four profiles. [Anagraphe](https://github.com/esther-poniatowski/anagraphe) now reports a block anchor token `^name` written in the prose as `raw-anchor`, for every anchor name. A configuration naming the rule is rejected as naming an unknown rule.
- **Breaking:** the rule `reference.heading_link` is deleted, and leaves the four profiles. [Anagraphe](https://github.com/esther-poniatowski/anagraphe) reports a fragment naming a heading as `heading-fragment`, for every link syntax and every fragment without a caret. A configuration naming the rule is rejected as naming an unknown rule.

### Changed (findings log)

- The package `elenchos_profile` of Elenchos writes the SARIF log in its canonical form, and the tests check every log with it. The file `environment.yml` pins the package. The driver declares `isComprehensive`, and a run without results omits `columnKind`. Every finding keeps its identity.
- **Breaking:** the module `hermeneia.report.sarif` no longer exports the discriminator and its helpers. The module `hermeneia.rules.judged_text` holds these functions, and the function `discriminator` takes the name `judged_text` there. The rules judging a pair of sentences import the name of their evidence feature from the same module.

### Changed (samples)

- The rule cases, the tests and the docstrings replace the samples taken from consumers by neutral ones. The sentences of the rule cases and the examples of the rule docstrings no longer quote the writing rules or the notes of a consumer. The frontmatter samples use the keys `summary` and `points`, and the citation samples use the key `author2020`. Each case keeps the construction that its rule reads, and no rule changes.

### Removed (term files)

- **Breaking:** the key `terminology.files` is deleted, and a configuration holding it is rejected. The key supposed that the project keeps a glossary in YAML. A project lists its terms under `terminology.terms`. Only a term of one word has an effect, since the rules compare single words.
- Hermeneia no longer requires `anagraphe-read`.

### Changed (regions)

Hermeneia takes the regions of its sources from [Merismos](https://github.com/esther-poniatowski/merismos), and its own segmentation is deleted. markdown-it still parses the blocks of a Markdown document.

- **Breaking:** the rules `math.display_unclosed` and `math.display_ambiguous` read the display formulas of Merismos, and their own pattern of a delimiter is deleted. A `$$` inside a code span, a code block or the frontmatter is no longer counted. A `$$` inside a sentence that no later `$$` closes, which Obsidian shows as text, opens no formula, so neither rule reports it. `math.display_unclosed` reports each unclosed formula on its opening line, and `math.display_ambiguous` counts the delimiters of the located formulas on each line.
- **Breaking:** the rule `reference.see_link` reads the links of Merismos, a Markdown link or a wikilink, and its own pattern of an opening bracket is deleted. A bracket opening no link, such as a numbered citation `see [42]` or a footnote `see [^1]`, is no longer reported. A reference link `[text][label]`, which Merismos does not locate, is no longer reported either. Each link led by "see" on a line is reported, instead of the first only.
- The rule `reference.generic_link_text` reads the text of each Markdown link from the regions of Merismos, and its own pattern of a link is deleted. A link text crossing a line break is now read, a link written in the frontmatter is no longer read, and an embed and a wikilink stay unread.
- **Breaking:** the code spans, the formulas and the link destinations of a paragraph or a heading come from the inline regions of Merismos. A `$` followed by a space opens no formula, and the destination of a link no longer includes its title.
- **Breaking:** a table cell takes its code spans, formulas and link destinations from the inline regions of Merismos, as a paragraph does. The text of a cell keeps the text of each link and loses its destination, and its formulas are masked, so the rules reading sentences no longer read a path or a symbol of a cell as words. A cell is located on its row after the cells before it, and over an escaped pipe, so its findings move to its own columns.
- **Breaking:** a callout opens an admonition whatever the case of its type, such as `[!note]`, and its fold sign leaves the title.
- The display formulas, the frontmatter and the callouts of a Markdown document come from Merismos. A frontmatter closed by `...` is no longer read.
- The text of a paragraph holding backslash escapes keeps the source offsets of its characters, so the findings after an escape move to their exact columns.
- The string values of a YAML file and of a frontmatter come from Merismos, which names the key holding each value since its release 0.2.0, the lowest that Hermeneia admits. The lines of a folded block scalar map to their source lines.
- **Breaking:** the comments of a YAML file, the docstrings and comments of a Python module, and the subject and body of a commit message come from Merismos. A docstring is dedented before its entries are read, so the specification lines of an indented docstring are left out. A commit message keeps a body line shaped like a trailer, and loses only its final block of trailers. A source that does not parse in its format contributes no string.

### Changed (command line)

The command line follows the command-line conventions of the workspace. The former names are retired without an alias.

- The configuration file `.hermeneia.yaml` or `.hermeneia.yml` is renamed `hermeneia.yml`.
- **Breaking:** [Hodegos](https://github.com/esther-poniatowski/hodegos/blob/main/docs/specification.md) locates the root of the run and the file `hermeneia.yml`. The file lies at one of three places: the root, its subfolder `.config/`, or its subfolder `config/`. Two places holding the file are an error naming both. `discover_configuration` replaces `resolve_root` and `find_settings`.
- **Breaking:** `config/tools/hermeneia.yml` is no longer read. A configuration file kept outside the three places of the root is named by `--config`, relative to the current folder.
- The configuration file is no longer searched upwards from the first target. The root of the run is resolved from `--root`, then the environment variable `HERMENEIA_ROOT`, then the nearest ancestor of the current folder holding the configuration file, then the current folder.
- `--root` names the root of the run in every format; it no longer requires `--format sarif`, and takes the short form `-r`.
- `--output` writes the report of every format, and takes the short form `-o`; `--config` takes the short form `-c`.
- `--version` and `-v` print the version; they formerly stopped on a missing command.

### Added

- New reference rules:
  - `reference.citation_as_agent`
  - `reference.citation_tail_parenthetical`
  - `reference.structural_metalanguage`
- New vocabulary rules:
  - `vocabulary.cardinality_framing`
  - `vocabulary.filler_noun_scaffolding`
- New syntax rule:
  - `syntax.multi_action_sentence`
- New structure rule:
  - `structure.declarative_heading`
- Shared citation-style resolver used by reference citation rules, with built-in styles:
  - `key_year_bracket`
  - `key_bracket`
  - `numeric_bracket`
  - `author_year_parenthetical`
  - `pandoc_citekey`

### Changed

- Citation-related rule options now support style-based and multi-pattern matching:
  - `citation_styles`
  - `citation_tag_pattern`
  - `citation_tag_patterns`
- `reference.citation_as_agent` now validates and resolves citation detection from both selected built-in citation styles and custom regex patterns.
- `reference.citation_tail_parenthetical` now validates and resolves citation detection from both selected built-in citation styles and custom regex patterns.
- Configuration resolution now fails early for unknown `citation_styles` values in citation rule overrides.
- Profile catalog includes an explicit `strict` profile variant for tighter prose constraints.

### Documentation

- Configuration guide now documents rule options for:
  - citation rules
  - structural metalanguage
  - multi-action sentences
  - cardinality framing
  - filler noun scaffolding
  - declarative headings
