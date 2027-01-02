# Rule Registry

This registry helps readers identify selected built-in rules by their examples. The [Writing Quality Model](writing-quality-model.md) explains the criteria behind the checks.

All four profiles enable the three register rules. The rules for adjectives and anthropomorphic verbs accept [field terms](configuration.md).

The table order follows the same progression as diagnosis and revision planning: surface wording, discourse linkage, paragraph coherence, document structure, audience fit, and mathematical exposition.

Grouping taxonomies:

- Rule IDs use topical namespaces (`vocabulary.*`, `syntax.*`, `linkage.*`, `reference.*`, `paragraph.*`, `structure.*`, `terminology.*`, `evidence.*`, `math.*`) for discoverability and policy control.
- Scoring/reporting use rule metadata `layer` (surface, discourse, paragraph, structure, audience).
- Therefore, sentence-level rules can appear across multiple namespaces when they target different phenomena.

Namespace purpose map:

| Namespace | Scope |
| --- | --- |
| `vocabulary.*` | Lexical choice and phrasing precision |
| `syntax.*` | Sentence complexity and grammatical load |
| `linkage.*` | Local rhetorical connection and emphasis |
| `reference.*` | Pronoun reference and cross-reference clarity |
| `paragraph.*` | Paragraph progression and redundancy |
| `structure.*` | Section/document information architecture |
| `terminology.*` | Definitions, acronyms, jargon burden |
| `evidence.*` | Claim support and calibration |
| `math.*` | Mathematical notation and proof exposition |

Each rule belongs to exactly one namespace. The sections below are ordered by revision workflow rather than by namespace alone.

## Surface Clarity and Precision

| Rule ID | Rule Name | Rationale | Violation example | Preferred |
| --- | --- | --- | --- | --- |
| `syntax.sentence_length` | Sentence length target | Long sentences hide the main action and overload working memory. | One 45-word sentence | Split into two shorter statements |
| `syntax.passive_voice` | Active opening preference | Passive openings often hide who acts and weaken sentence force. | "It was shown that \(f\) converges." | "Lemma 2 shows that \(f\) converges." |
| `vocabulary.contraction` | Contraction avoidance | Formal technical prose should keep full forms for tone and precision. | "It doesn't satisfy" | "It does not satisfy" |
| `vocabulary.nominalization` | Nominalization clarity | Flags process nouns used as weak-support constructions, abstract noun phrases, or core argument placeholders. | "The composition of \(f\) with \(g\) yields ..." / "The derivation is ..." | "Composing \(f\) with \(g\) yields ..." / direct verb framing |
| `vocabulary.stacked_nominalization_chain` | Nominalization chain control | Long nominalization stacks compress several actions into one noun phrase and obscure dependencies. | "Optimization regularization stabilization calibration pipeline ..." | "Optimizing and regularizing ... stabilizes calibration ..." |
| `vocabulary.abstract_framing` | Abstract framing avoidance | Meta-framing can delay the operative statement and hide the mechanism. | "The role of commutativity is ..." / "It can be shown that ..." | "Commutativity determines ..." / direct claim statement |
| `vocabulary.vague_procedural_nominalization` | Procedural-argument specificity | Procedural nouns should name arguments explicitly rather than float as abstract placeholders. | "The comparison remains inconclusive." | "The comparison between X and Y remains inconclusive." |
| `vocabulary.concrete_subject` | Concrete-subject enforcement | Document/tool subjects often hide the real mathematical actor. | "This section derives the factorization." | "The ratio factorizes as ..." |
| `vocabulary.abstract_compound_modifier` | Compound abstraction control | Hyphenated or stacked pre-nominal abstractions often hide the concrete dependency. | "a context-dependent data-driven strategy" | "a strategy that depends on context and is driven by data" |
| `vocabulary.assumption_hypothesis_framing` | Assumption framing clarity | "the ... assumption/hypothesis" nominal framing can obscure the proposition itself. | "the compactness assumption" | "the assumption of compactness" |
| `vocabulary.prep_chain` | Preposition chain control | Dense prepositional stacks make relations hard to parse. | "A bound on the error in the estimate of the threshold in ..." | "The estimate for the threshold has error bound in ..." |
| `vocabulary.noun_cluster` | Noun cluster control | Long noun stacks compress relationships that readers must unpack. | "A high-order sparse tensor factorization method" | "A method that factorizes sparse high-order tensors" |
| `linkage.banned_transition` | Content-free transition ban | Content-free transition openers are blocked when they replace an explicit argumentative action. | "Therefore: ..." / "More explicitly: ..." | "Differentiating the eigenbasis expansion with respect to \(g\) yields: ..." |
| `reference.personal_pronoun` | First/second-person pronoun control | Direct writer/reader address weakens impersonal technical style. | "We now show ..." / "You can verify ..." | "The next step shows ..." |
| `reference.generic_one` | Generic actor "one" control | Generic actor phrasing hides who or what performs the action. | "One can derive ..." | "The argument derives ..." |
| `reference.bare_pronoun_opening` | Bare-pronoun opening ban | Pronoun-opened sentences without explicit noun heads obscure references. | "It follows that ..." / "This is necessary." | "The bound implies ..." / "This constraint is necessary." |
| `vocabulary.verbose_preamble` | Verbose preamble control | Long prefatory setup delays the main proposition. | "It provides the following benefits: ..." | "The method improves stability and speed." |
| `vocabulary.redundant_leadin` | Redundant lead-in ban | Formulaic lead-ins add words without information gain. | "In order to prove convergence, ..." | "To prove convergence, ..." |
| `syntax.long_inline_enumeration` | Long inline-enumeration control | Inlined sequences with too many items reduce scanability. | "alpha, beta, gamma, delta, epsilon, and zeta" | Lead-in sentence + bullet list |
| `syntax.multi_action_sentence` | One-action sentence focus | Sentences that stack multiple core actions reduce emphasis and blur argumentative progression. | "The method identifies the boundary and measures transfer." | Split into one primary action per sentence |
| `vocabulary.vague_phrasing` | Mechanism specificity | Vague mechanism phrases force readers to guess what drives the effect. | "The gain changes in several ways." | "Increasing \(g\) amplifies \(A_1(g)\), which tightens the decay bound." |
| `vocabulary.vague_verb` | [Vague verbs](../api/rules-vocabulary.md#vague-verb) | A verb such as "go" leaves the operation implicit. | "The value goes into the log." | "The script writes the value to the log." |
| `vocabulary.evaluative_adjective` | [Evaluative adjectives](../api/rules-vocabulary.md#evaluative-adjective) | An adjective such as "easy" leaves the criterion implicit. | "The proof is easy." | "The proof uses only the bound on the norm." |
| `vocabulary.anthropomorphic_verb` | [Anthropomorphic verbs](../api/rules-vocabulary.md#anthropomorphic-verb) | A verb such as "want" attributes a mental state to an inanimate subject. | "The model wants a reward." | "The model maximizes expected reward." |
| `vocabulary.double_negative` | Double-negative clarity | Double negatives can obscure polarity and force re-reading. | "The estimate is not without error." | "The estimate has error." |
| `vocabulary.boilerplate_opener` | Boilerplate-opener control | Boilerplate openers delay the concrete claim. | "Recently, there has been an increasing interest in ..." | Start with the direct claim and supporting mechanism |
| `vocabulary.indefinite_reference` | Indefinite reference specificity | Broad indefinite pronouns/adverbs blur object scope and mechanism. | "Everything improves somehow." | "The boundary estimate improves on the noisy subset because ..." |
| `vocabulary.filler_noun_scaffolding` | Filler-noun avoidance | Generic fillers such as *thing* or *aspect* hide the actual technical object. | "Several aspects improve." | "Boundary selectivity and transfer accuracy improve." |
| `vocabulary.cardinality_framing` | Cardinality-first framing control | Taxonomy labels should foreground content, not rhetorical counts. | "Three levels structure the argument." | "The levels structure the argument." |
| `linkage.case_scaffolding` | Case-phrase rewrite | "the ... case" scaffolding (including plural and opener forms) adds indirection and nominal clutter. | "In the commutative cases ..." | "For commutative matrices ..." |
| `linkage.numbered_case` | Numbered-case split control | Anonymous case numbering hides the semantic distinction between branches. | "Case 1: ... Case 2: ..." | "If the matrix is diagonal ... / If the matrix is singular ..." |
| `reference.cross_reference` | Explicit cross-reference target | Ambiguous references force readers to infer target objects and interrupt flow. | "As discussed above" | "As shown in Proposition 2 (#^prop-bound)" |
| `reference.structural_metalanguage` | Structural-metalanguage ban | Structural container references (section/table/file scaffolding) should be replaced with content labels. | "The section below summarizes ..." | "The observable summary below shows ..." |
| `reference.citation_as_agent` | Citation-as-agent ban | Citations should support claims, not act as grammatical subjects or containers (style matching is configurable: key/year, numeric, author-year, or custom regex). | "[bernardi2020] shows ..." / "from [bernardi2020]" | "The decoder transfers across contexts [bernardi2020]." |
| `reference.citation_tail_parenthetical` | Tail citation placement | Citation tags should appear at the end of the supported statement (style matching is configurable). | "In [bernardi2020], transfer appears." | "Transfer appears across contexts [bernardi2020]." |
| `reference.see_link` | "See [link]" scaffolding control | Standalone "See" link lead-ins add indirection and weak rhetorical integration. The links are the Markdown links and wikilinks that Merismos locates, embeds left out. | "See [Lemma 2](#^lemma-two)." | "Lemma 2 gives the bound [link]." |
| `reference.generic_link_text` | Generic/procedural link text control | Label-only links and procedural/container labels hide what the link contributes. | `[Lemma (Bound)](#^lemma-two)` / `[normality specialization](...)` | `[Boundary bound in Lemma 2](#^lemma-two)` / `[normal overlaps yield independent mode contributions](...)` |
| `syntax.missing_relative_pronoun` | Relative pronoun required | When a noun is followed directly by the subject of its relative clause, that subject is first parsed as a new constituent. | "the tests an answer must pass" | "the tests that an answer must pass" |
| `syntax.object_relative` | Object relative control | An object relative holds two noun phrases and an open dependency until its verb arrives. | "the specifications that each layer fixes" | "the specifications of each layer" |
| `syntax.relative_tail_claim` | Claim in a relative tail | A claim parked after ", which" lands in the position of incidental detail. | "…, which makes the suite fail." | "As a result, the suite fails." |
| `syntax.condition_in_subject` | Condition packed in the subject | An indefinite subject restricted by a relative clause states a case without marking it as one. | "A kind that no case can hold is listed." | "When no case can hold a kind, the registry lists it." |
| `syntax.counterfactual_detour` | Counterfactual detour | A fact established through an unrealized alternative leaves the reader to recover the fact. | "A vocabulary would have had to draw its own distinctions." | "The value sets already draw every distinction." |
| `reference.free_relative` | Named object | A free relative or "the one" names the object by its role in a clause. | "What a candidate proposes is a system." | "A candidate proposes a system." |
| `vocabulary.aphorism` | Literal claim | A chain of copulas compresses an argument into a memorable form. | "An answer is a model, and a model is a system." | "A candidate answer proposes a model of the target system." |
| `vocabulary.component_kind` | Kind of a named component | The kind of a component, such as a command, a key or a package, is not given to the reader by its name alone. The name may stand alone where its kind is given by its column, its list or a plural noun, or has already been given in the paragraph. Proper names, such as those of tools, can be added to the code spans with the option `names`. The finding is a question. | "The environment `rubric` replaces `graderubric`." | "The environment `rubric` replaces the environment `graderubric`." |
| `structure.field_form` | Field form | Explicit selection only. The rule checks the forms set by a single configuration. The format owner checks each key across its file family. | `# The key is optional.` | `# optional` |

## Discourse Linkage and Emphasis

| Rule ID | Rule Name | Rationale | Violation | Preferred |
| --- | --- | --- | --- | --- |
| `syntax.subject_verb_distance` | Subject-verb distance | Long gaps weaken sentence core and increase parse effort. | "The theorem, after two technical lemmas, holds." | "After two technical lemmas, the theorem holds." |
| `syntax.subordinate_clause` | Clause load control | Too many subordinate clauses bury the main proposition. | "Although ... because ... if ..." in one sentence | Split into two sentences |
| `syntax.embedding_depth` | Embedding-depth control | Deeply embedded sentence structure increases parse cost and often needs multiple reads. | "Although ..., which ..., when ..., ..." | Split into shorter sentences with one main action each |
| `linkage.stress_position` | Stress-position quality | Weak sentence endings reduce emphasis and retention. | "From lemma 2, spectral convergence follows." | "The key implication of Lemma 2 is spectral convergence." |
| `linkage.transition_quality` | Transition articulation | Flags weakly linked adjacent shifts, if-consequence sentences missing `then`, implicit contrasts without explicit contrast markers, and paragraph chains with low continuity/no connectors. | "If X, Y." / "Sentence A. Sentence B flips polarity." | "If X, then Y." / "Sentence A. By contrast, Sentence B ..." |
| `linkage.semicolon_connector` | Semicolon connector articulation | Semicolon-linked clauses need explicit connective framing unless strictly parallel. | "The bound tightens; the variance shrinks." | "The bound tightens; therefore, the variance shrinks." |
| `linkage.adverbial_position` | Adverbial at the boundary | A sentence adverbial placed inside its clause arrives after the reader has parsed that clause. | "A researcher therefore names …" | "Therefore, a researcher names …" |
| `linkage.indefinite_opening` | Topic of an indefinite subject | An indefinite subject presents a new entity, the usual form of a drifting topic. The finding is a question. | "… A formula combines the kinds." | "… The registry declares the kinds." |
| `linkage.unstated_modality` | Modality of a consequence | A consequence in the indicative leaves an obligation indistinguishable from a fact. The finding is a question. | "Therefore, the checker reports every kind." | "Therefore, the checker must report every kind." |
| `linkage.clause_subject` | Known subject of a subordinate clause | A subject met for the first time inside an adverbial, comparative or relative clause must be anchored there by the reader as a new entity. The finding is a question. | "The module holds two keys. The keys are read when a file loads the module." | "The module holds two keys. The keys are read when the module is loaded by a file." |
| `linkage.displaced_topic` | Repeated object behind a new subject | A noun phrase of the previous sentence is known, so it should open the next clause instead of closing it. The finding is a question. | "The archive holds the index. A script reads the index." | "The archive holds the index. The index is read by a script." |
| `linkage.row_subject` | Known subject of a table cell | Each table row is read alone, so a known subject can come only from the earlier cells of the row and from the text before the table. The finding is a question. | Row "depth", cell "the parser stops at this level" | Row "depth", cell "the last level read by the parser" |
| `linkage.component_subject` | Function before component | The function sought by the reader is delayed when its component is named first. The component may stay the subject only in four cases: the clause announces the organization of a document; it defines the component or lists its parts, right after the component is introduced; it states a requirement on the component or a property of it, in a paragraph on that component; or its inversion would hide the person who holds a duty, replace the imperative of a step, or delay the verb behind a long subject. The list of components can be replaced with the option `components`. The finding is a question. | "The script converts the records." | "The records are converted by the script." |
| `linkage.actor_indicative` | Modality of an action | An action of a reader, an author or a document stated in the indicative reads as a report of fact. The list of subjects can be replaced with the option `actors`. The finding is a question. | "The user keeps one copy." | "The user should keep one copy." |
| `linkage.removed_modal` | Modality kept by an edit | An obligation or a possibility becomes a fact when its modal is removed by an edit. The former text of each line is read under the option `--changed` only, so no removal is reported in another run. The finding is a question. | "can be loaded" edited into "is loaded" | "can be loaded" kept |

## Paragraph Coherence and Redundancy

| Rule ID | Rule Name | Rationale | Violation | Preferred |
| --- | --- | --- | --- | --- |
| `paragraph.topic_sentence` | Topic sentence strength | Scores early sentences for paragraph-centrality and penalizes opener-only transitions as topic candidates. | Paragraph opens with setup detail only | First sentence states the governing claim |
| `paragraph.parallelism` | List-frame parallelism | Non-parallel list frames slow scanning and weaken structure. | Mixed verb/noun list items | Align all list items to one frame |
| `paragraph.inline_enumeration_overload` | Inline enumeration overload | Dense inline lists are hard to scan and hide item boundaries. | "We consider (i) ..., (ii) ..., (iii) ..." | Lead-in sentence + bullet list |
| `paragraph.inline_case_split` | Inline case split control | Case distinctions packed into one sentence reduce comparability and increase parsing load, including `if/when ...; otherwise ...` and repeated comma-delimited conditionals. | "When X ...; when Y ..." / "If X, A, if Y, B." | Lead-in sentence + explicit case bullets |
| `paragraph.double_framing` | Double-framing control | Framing both the lead-in and each list item repeats rhetorical scaffolding without adding content. | "This section provides ...: - This point ... - This point ..." | Keep framing in the lead-in; make items directly informative |
| `paragraph.lexical_repetition` | Non-adjacent restatement detection | Flags high-overlap non-adjacent sentence pairs when the later sentence does not add clear support signals. | "Claim X. [intervening sentence]. Claim X." | Keep one formulation and add genuinely new contribution |
| `paragraph.concept_reference_drift` | Concept label stability | Flags paragraphs that rotate labels for likely the same referent while sentence overlap suggests shared meaning. | "the method ... the approach ... the framework ..." | Keep one canonical label for one concept |
| `paragraph.reformulation_inflation` | Reformulation inflation control | Flags reformulation markers ("in other words", "equivalently", etc.) when adjacent overlap is high and support signals are absent. | "Claim X. In other words, Claim X." | Replace restatement with evidence, scope, or consequence |
| `paragraph.sentence_redundancy` | Adjacent sentence redundancy | Back-to-back restatements reduce information density. | Two adjacent sentences restate same claim | Keep one and add new support |
| `paragraph.paragraph_redundancy` | Cross-paragraph redundancy | Repeated paragraphs waste space and blur progression. | Two paragraphs state same result | Merge or differentiate roles |
| `paragraph.vague_rhetorical_opener` | Vague rhetorical opener control *(experimental)* | Vague rhetorical lead-ins delay the claim without adding technical content. | "In this context, ..." / "It should be noted that ..." | Start with the concrete claim or operation |

## Document Structure and Navigation

| Rule ID | Rule Name | Rationale | Violation | Preferred |
| --- | --- | --- | --- | --- |
| `structure.heading_parallelism` | Heading frame parallelism | Sibling headings should present a consistent grammatical frame. | "Define Objects" / "Main Result" / "Applying the Theorem" | Normalize to one frame type |
| `structure.heading_capitalization` | Heading capitalization consistency | Mixed heading styles create visual and navigational friction. | "Main Result" / "Main derivation" | Apply one style across siblings |
| `structure.declarative_heading` | Declarative heading form | Headings should state deliverables, not ask questions or issue imperatives. | "Why does transfer emerge?" / "Define transfer geometry" | "Transfer emergence mechanism" |
| `structure.heading_level_skip` | Heading-level continuity | Skipping heading depth (for example H1 → H3) breaks navigational hierarchy. | `# Setup` then `### Details` | Insert `##` intermediate level |
| `structure.section_balance` | Section balance | Severe length imbalance often signals argument underdevelopment. | One section is much longer than all siblings | Redistribute material or split scope |
| `structure.section_order_sequence` | Reader-sequence ordering | Purpose and usage context should appear before setup/configuration/advanced sections. | `Installation` before `Overview` | Move overview/purpose first, then setup and advanced details |
| `structure.section_opener_block_kind` | Section opener framing | Sections should open with purpose-oriented prose before blocked structured blocks or definition-style openers; heading levels and blocked block kinds are configurable. | Heading followed immediately by display math, list, table, code block, or definition-style opener | Start with one sentence stating the section question/strategy |
| `structure.opening_sentence_presence` | Opening sentence presence | Documents should begin with one purpose sentence before configured structured content block kinds. | File starts with a list/table/code/display block | Add one opening sentence before structured content |
| `structure.opening_message_focus` | Opening-message focus | Opening sentence should communicate one core purpose before dense enumeration. | "Clear, concise, convincing, ... prose matters." | State one purpose sentence, then enumerate supporting dimensions |
| `structure.orphan_section` | Orphan-section shell detection | A heading with one direct child and little parent prose weakens hierarchy clarity. | `# Methods` followed only by `## Algorithm` | Merge shell heading or add parent-level framing prose |
| `structure.prose_outside_heading` | Prose-under-heading discipline | Significant prose before any heading weakens document structure. | Long paragraph appears before first heading | Move prose under an explicit heading |

## Audience Fit and Evidence Discipline

| Rule ID | Rule Name | Rationale | Violation | Preferred |
| --- | --- | --- | --- | --- |
| `terminology.definition_before_use` | Define before first use | Checks first symbol use against local definition signals (markers, assignment/copula patterns, symbol-binding frames). | "Substitute in \(T(x)\) ..." with no local definition | Define \(T\) at first mention |
| `terminology.acronym_burden` | Acronym definition and dominance | Flags acronyms used before local definition and acronyms that over-dominate their full forms in running prose. | "The PDE ..." with no prior expansion, or repeated "PDE" after one expansion | Expand first, then keep full form primary in prose |
| `terminology.jargon_density` | Jargon density by audience | Dense specialist jargon can exclude target readers. | Jargon-heavy sentence in learner profile | Replace or define terms |
| `evidence.claim_calibration` | Claim-evidence calibration | Strong claims should carry nearby support cues. | "This clearly proves ..." with no support signal | Add citation, equation, or result reference |
| `evidence.qualitative_claim_without_quant_support` | Qualitative claim support | Qualitative performance/stability claims should include nearby quantitative support cues. | "The method is robust across settings." | Add bound, estimate, theorem/equation reference, or citation |
| `evidence.imprecise_quantifier_without_citation` | Imprecise-quantifier citation support | Quantifiers like "several" or "others" should be evidence-backed. | "Several methods succeed while others fail." | Add citation or replace with specific sourced claims |

## Mathematical Exposition

| Rule ID | Rule Name | Rationale | Violation | Preferred |
| --- | --- | --- | --- | --- |
| `math.display_math` | Display math lead-in and punctuation | Readers need to know what an equation is doing before they parse symbols, and line-boundary punctuation should stay in prose. | `Therefore:` then `$$ A_1(g)=\cdots , $$` | "Substituting into the lower bound yields:" then `$$ A_1(g)=\cdots $$` |
| `math.display_ambiguous` | Display delimiter disambiguation | Three display delimiters or more on one line join two formulas, which makes equation boundaries unclear. The delimiters are those of the formulas that Merismos locates. | "`$$ A(g)=\cdots $$ and $$ B(g) $$`" | Put each equation in its own `$$...$$` block |
| `math.display_unclosed` | Display delimiter closure | An unclosed display block breaks both readability and parser structure. The formulas are those that Merismos locates, so a delimiter inside a sentence that no later delimiter closes, which Obsidian shows as text, is not reported. | `$$` then equation lines with no closing delimiter | Add the matching closing `$$` |
| `math.display_followup_interpretation` | Post-display context | Optional heuristic for audits requiring the following prose to connect each non-trivial formula to its context. | Formula followed only by "The claim is immediate." | Connect the formula to its context in the following prose |
| `math.consecutive_display_blocks_without_bridge` | Consecutive-display bridge | Chains of display equations need one motivating bridge sentence. | Two or more consecutive display blocks with no stated purpose | Add one motivation sentence before the chain |
| `math.inline_math` | Equation-like inline math control | Long or equation-like inline math burdens sentence parsing and hides argumentative structure. | "We use \(A_1(g)=\frac{g}{1-g\lambda_1}\) in the argument." | "The dominant amplification factor satisfies:" then `$$ A_1(g)=\frac{g}{1-g\lambda_1} $$` |
| `math.bare_symbol` | Bare symbol qualifier control | Qualifier/prepositional phrases should name mathematical objects. | "growth in \(P\)" with no object context | "growth in the power function \(P\)" |
| `math.shorthand` | Shorthand-introduction restraint | New notation has cognitive cost and should pay for itself through repeated use. | Introduce `\(\rho := \|\mathbf{u}\|\)` once and never reuse it | Keep `\(\|\mathbf{u}\|\)` inline unless the shorthand is reused substantially |
| `math.assumption_motivation_order` | Assumption motivation ordering | Assumptions should be introduced by purpose, not stated without role context. | "Assume the sequence is bounded." | "To ensure stability, assume the sequence is bounded." |
| `math.imperative_opening` | Imperative opening avoidance | Imperative proof prose can read as shorthand rather than explanation. | "Let \(x\in X\)" | "For any fixed input \(x\in X\)" |
| `math.prose_math` | Prose relation paraphrase control | Prose paraphrases of formal relations add words while reducing precision. | "Since \(x\) times \(y\) equals 1" / "the term is of order \(n^{-1}\)" | "Since \(xy=1\)" / "\(f(n)=\mathcal{O}(n^{-1})\)" |
| `math.proof_marker` | Proof marker opener requirement | A closing marker without a proof opener leaves proof scope implicit. | Body text ends with `□` but no opening | Open with `*Proof.*`, then close with `□` |
| `math.proof_placement_context` | Proof placement context | Proof opener should follow at least one interpretive bridge after formal statements. | "Lemma ... ." immediately followed by "Proof." | Insert a short interpretive paragraph before proof |

## Notes

- Profiles control which rules run by default.
- Rule options, severities, and weights are configurable.
- Most language-sensitive pattern inventories are provided by the active language pack.
- See [Configuration](configuration.md) for activation and override semantics.
- A link whose fragment names a heading instead of a block anchor is reported by [Anagraphe](https://github.com/esther-poniatowski/anagraphe/blob/main/docs/guide/references.md) as `heading-fragment`, which owns the checks of link targets.
- A block anchor token `^name` written in the prose in place of a link is reported by Anagraphe as `raw-anchor`.
