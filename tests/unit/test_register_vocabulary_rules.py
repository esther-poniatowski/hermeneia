"""Planted cases of the evaluative, vague and anthropomorphic vocabulary rules."""

from __future__ import annotations

from pathlib import Path

import pytest

from hermeneia.config.profile import ProfileResolver
from hermeneia.config.schema import parse_project_config
from hermeneia.document.annotator import SpaCyDocumentAnnotator
from hermeneia.document.indexes import FeatureStore
from hermeneia.document.markdown import MarkdownDocumentParser
from hermeneia.document.parser import ParseRequest
from hermeneia.rules.base import RuleContext

EVALUATIVE = "vocabulary.evaluative_adjective"
VAGUE = "vocabulary.vague_verb"
ANTHROPOMORPHIC = "vocabulary.anthropomorphic_verb"


def _terms(registry, language_pack, rule_id: str, source: str, options=None) -> list[str]:
    """Return the matched terms of one rule on an annotated one-line document."""
    rules: dict[str, object] = {"active": [rule_id]}
    if options:
        rules["overrides"] = {rule_id: {"options": options}}
    profile = ProfileResolver(registry).resolve(
        parse_project_config({"rules": rules}), language_pack
    )
    document = MarkdownDocumentParser(language_pack).parse(
        ParseRequest(source=source + "\n", path=Path("demo.md"))
    )
    document = (
        SpaCyDocumentAnnotator(language_pack.parser_model).annotate(document, profile).document
    )
    context = RuleContext(profile, language_pack, FeatureStore(document, document.indexes))
    violations = registry.instantiate(profile.rules[rule_id]).check(document, context)
    return [violation.evidence.features["term"] for violation in violations]


@pytest.mark.parametrize(
    ("source", "term"),
    (
        ("The good fit confirms the model.", "good"),
        ("This interface is easy to test.", "easy"),
        ("The proof is elegant.", "elegant"),
        ("The second estimator performs better.", "better"),
        ("The result is bad for the baseline.", "bad"),
        ("The wrong file was edited.", "wrong"),
        ("The result looks fine.", "fine"),
        ("The proof is hard.", "hard"),
        ("This is the right answer.", "right"),
    ),
)
def test_evaluative_adjective_fires(registry, language_pack, source, term) -> None:
    assert _terms(registry, language_pack, EVALUATIVE, source) == [term]


@pytest.mark.parametrize(
    "source",
    (
        "The operator has a simple eigenvalue at zero.",
        "The working tree is clean.",
        "The key `good` selects the profile.",
        "The estimator converges in two steps.",
        'The rule replaces "good" with the criterion.',
        "The rule replaces \u201ceasy\u201d with the criterion.",
        "The fine-grained partition refines the coarse one.",
        "A hard constraint bounds the weights.",
        "The path is hard-coded in the script.",
        "The right inverse exists for a surjective map.",
        "The right-hand side holds the source term.",
        "The second bound is difficult to reach.",
        "The method is powerful on sparse data.",
        "The gain over the baseline is modest.",
    ),
)
def test_evaluative_adjective_passes(registry, language_pack, source) -> None:
    assert _terms(registry, language_pack, EVALUATIVE, source) == []


def test_evaluative_adjective_options(registry, language_pack) -> None:
    simple = "The design is simple."
    assert _terms(registry, language_pack, EVALUATIVE, simple) == ["simple"]
    assert (
        _terms(registry, language_pack, EVALUATIVE, simple, {"terms": {"remove": ["simple"]}}) == []
    )
    clean = "The working tree is clean."
    assert _terms(registry, language_pack, EVALUATIVE, clean, {"terms": {"add": ["clean"]}}) == [
        "clean"
    ]


@pytest.mark.parametrize(
    ("source", "term"),
    (
        ("The value goes into the log.", "go"),
        ("The script gets the token from the keychain.", "get"),
        ("The fix landed on the main branch.", "land"),
        ("The file lives in the docs folder.", "live"),
        ("The parser ends up with two trees.", "end up"),
        ("The handler deals with each error.", "deal with"),
        ("The script does the conversion.", "do"),
        ("The vault does the same in the next step.", "do"),
        ("The losing candidate never catches up.", "lose"),
    ),
)
def test_vague_verb_fires(registry, language_pack, source, term) -> None:
    assert _terms(registry, language_pack, VAGUE, source) == [term]


@pytest.mark.parametrize(
    "source",
    (
        "The check does not read the log.",
        "The key takes the value true.",
        "The reader finds the definition in the glossary.",
        "Done on 2026-11-20 for the vault.",
        "A step is done when its tests pass.",
        "The parser reads the heading, as the linter does.",
        "An unreadable source gives a finding, and so does a contradicting fact.",
        "Done on 2026-12-31 for six more producers, each in its own commit.",
        'The rule rewrites "the value goes into the log".',
    ),
)
def test_vague_verb_passes(registry, language_pack, source) -> None:
    assert _terms(registry, language_pack, VAGUE, source) == []


def test_vague_verb_options(registry, language_pack) -> None:
    source = "The file lives in the docs folder."
    assert _terms(registry, language_pack, VAGUE, source, {"terms": {"remove": ["live"]}}) == []
    source = "The key takes the value true."
    assert _terms(registry, language_pack, VAGUE, source, {"terms": {"add": ["take"]}}) == ["take"]


@pytest.mark.parametrize(
    ("source", "term"),
    (
        ("The rule says which input evokes each geometry.", "say"),
        ("The parser wants a string.", "want"),
        ("Hermeneia knows each rule.", "know"),
        ("The linter complains about the heading.", "complain"),
    ),
)
def test_anthropomorphic_verb_fires(registry, language_pack, source, term) -> None:
    assert _terms(registry, language_pack, ANTHROPOMORPHIC, source) == [term]


@pytest.mark.parametrize(
    "source",
    (
        "The reader knows the definition.",
        "We assume a convex loss.",
        "The participants see the stimulus twice.",
        "The mouse expects a reward.",
        "The function expects a sorted list.",
        "The solver assumes a convex loss.",
        "The parser intends each key as a path.",
        "The model understands negation after the second layer.",
        "The value is known before the run.",
        'The rule rewrites "the parser wants a string".',
    ),
)
def test_anthropomorphic_verb_passes(registry, language_pack, source) -> None:
    assert _terms(registry, language_pack, ANTHROPOMORPHIC, source) == []


def test_anthropomorphic_verb_accepts_named_persons(registry, language_pack) -> None:
    source = "Dehaene says that the code is sparse."
    assert _terms(registry, language_pack, ANTHROPOMORPHIC, source) == ["say"]
    options = {"human_subjects": {"add": ["Dehaene"]}}
    assert _terms(registry, language_pack, ANTHROPOMORPHIC, source, options) == []


@pytest.mark.parametrize(
    ("source", "phrase", "term"),
    (
        ("The model describes simple cells.", "simple cell", "simple"),
        ("The projection gives the best approximation.", "best approximation", "best"),
        ("The best fit minimizes the residual.", "best fit", "best"),
    ),
)
def test_field_terms_require_configuration(registry, language_pack, source, phrase, term):
    options = {"exempt_phrases": {"add": [phrase]}}
    assert _terms(registry, language_pack, EVALUATIVE, source) == [term]
    assert _terms(registry, language_pack, EVALUATIVE, source, options) == []
    assert _terms(registry, language_pack, EVALUATIVE, "The easy option.", options) == ["easy"]


def test_nominal_exemption_preserves_verbal_judgment(registry, language_pack):
    options = {"exempt_phrases": {"add": ["best fit"]}}
    assert _terms(registry, language_pack, EVALUATIVE, "The best fit is unique.", options) == []
    assert _terms(registry, language_pack, EVALUATIVE, "Which model fits best?", options) == [
        "best"
    ]


@pytest.mark.parametrize(
    ("source", "nearby", "term"),
    (
        ("The second task is easier than the first task.", "The task is easier.", "easier"),
        (
            "The dominant dimensions of V1 fluctuations predicted V2 worse than the "
            "predictive dimensions did.",
            "The dominant dimensions predicted V2 worse.",
            "worse",
        ),
        (
            "The mixed pattern better matches prefrontal-cortex recordings.",
            "The model handles errors better.",
            "better",
        ),
        ("The model fits the data best.", "The model fits best.", "best"),
        ("The model best fits the data.", "The best model fits the data.", "best"),
        (
            "The first model fits the data better than the second.",
            "The better model has more parameters than the baseline.",
            "better",
        ),
    ),
)
def test_stated_comparison(registry, language_pack, source, nearby, term):
    assert _terms(registry, language_pack, EVALUATIVE, source) == []
    assert _terms(registry, language_pack, EVALUATIVE, nearby) == [term]


@pytest.mark.parametrize(
    ("source", "nearby", "term", "options"),
    (
        ("The upper-right cell is empty.", "The right answer is here.", "right", {}),
        ("The slide starts right below the title.", "The right location is listed.", "right", {}),
        (
            "The lower-left cell is empty.",
            "The left option is absent.",
            "left",
            {"terms": {"add": ["left"]}},
        ),
        ("hard-coded and dispersed parameters", "The proof is hard.", "hard", {}),
        (
            "The hard-blocker compliance check runs.",
            "The hard problem remains.",
            "hard",
            {"exempt_phrases": {"add": ["hard blocker"]}},
        ),
    ),
)
def test_position_and_compound(registry, language_pack, source, nearby, term, options):
    assert _terms(registry, language_pack, EVALUATIVE, source, options) == []
    assert _terms(registry, language_pack, EVALUATIVE, nearby, options) == [term]


def test_compound_does_not_exempt_a_grade(registry, language_pack):
    assert _terms(registry, language_pack, EVALUATIVE, "The easy-to-use tool.") == ["easy"]
    assert _terms(registry, language_pack, EVALUATIVE, "hard-blocker compliance") == ["hard"]


@pytest.mark.parametrize(
    ("source", "nearby"),
    (
        ("The merge loses the edits.", "The reader loses the thread."),
        ("The file is lost.", "The rule is lost in a flood of detail."),
        ("lost methodological reasons", "The losing candidate never catches up."),
        ("The file is dotted (lost) next to the computer.", "The candidate is lost."),
        ("Information about individual identities is lost.", "The argument loses its force."),
        ("The archive lost the data.", "The model lost the contest."),
        ("The backup recovered lost artifacts.", "The reader lost interest."),
        (
            "A PDF compiled successfully cannot be lost for lack of a matching route.",
            "The point is lost in the discussion.",
        ),
    ),
)
def test_literal_loss(registry, language_pack, source, nearby):
    assert _terms(registry, language_pack, VAGUE, source) == []
    assert _terms(registry, language_pack, VAGUE, nearby) == ["lose"]


def test_imperative_with_introductory_phrase(registry, language_pack):
    source = (
        "For configuration loading, Markdown transformations, and exception types, "
        "see [Instruction assembly API](../api/instructions.md)."
    )
    assert _terms(registry, language_pack, ANTHROPOMORPHIC, source) == []
    assert _terms(
        registry, language_pack, ANTHROPOMORPHIC, "For each input, the readout sees the signal."
    ) == ["see"]
    assert _terms(registry, language_pack, ANTHROPOMORPHIC, "Try a second path.") == []
    assert _terms(registry, language_pack, ANTHROPOMORPHIC, "The parser tries a second path.") == [
        "try"
    ]


def test_subject_verb_exemption(registry, language_pack):
    source = "Neurons preferring a searched-for feature synchronize their activity."
    options = {"exempt_pairs": {"add": ["neuron prefer"]}}
    assert _terms(registry, language_pack, ANTHROPOMORPHIC, source) == ["prefer"]
    assert _terms(registry, language_pack, ANTHROPOMORPHIC, source, options) == []
    assert _terms(
        registry, language_pack, ANTHROPOMORPHIC, "The neuron wants a reward.", options
    ) == ["want"]
    assert _terms(
        registry, language_pack, ANTHROPOMORPHIC, "The parser prefers a string.", options
    ) == ["prefer"]


@pytest.mark.parametrize(
    ("rule", "option", "nearby", "term"),
    (
        (VAGUE, "I do not do it.", "The script does the conversion.", "do"),
        (EVALUATIVE, "I find it easier.", "The task is easier.", "easier"),
        (ANTHROPOMORPHIC, "The model wants a string.", "The parser wants a string.", "want"),
    ),
)
def test_questionnaire_response(registry, language_pack, rule, option, nearby, term):
    source = f"# Questionnaire\n\n□ {option}\n\n{nearby}"
    assert _terms(registry, language_pack, rule, source) == [term]
    assert _terms(registry, language_pack, rule, f"# Checklist\n\n□ {nearby}") == [term]


def test_questionnaire_response_boundaries(registry, language_pack):
    source = (
        "# Questionnaire\n\n"
        "□ Block immediately and move on to something else\n"
        "□ Try one or two leads then give up quickly\n"
        "□ Search for several minutes before giving up\n\n"
        "The parser tries a second path."
    )
    assert _terms(registry, language_pack, ANTHROPOMORPHIC, source) == ["try"]
    example = (
        "# Questionnaire\n\n"
        "- □ I find it easier.\n"
        "  *Example: The estimator performs better.*"
    )
    assert _terms(registry, language_pack, EVALUATIVE, example) == ["better"]
    table = "# Questionnaire\n\n| Answer | Comment |\n|---|---|\n| □ I find it easier | The easy option |"
    assert _terms(registry, language_pack, EVALUATIVE, table) == ["easy"]
    checklist = "# Questionnaire\n\n□ I find it easier.\n\n# Checklist\n\n□ The task is easier."
    assert _terms(registry, language_pack, EVALUATIVE, checklist) == ["easier"]


@pytest.mark.parametrize(
    ("rule", "option", "nearby", "term"),
    (
        (EVALUATIVE, "The upper-right cell", "The easy option", "easy"),
        (VAGUE, "The file is lost", "The file lives in the docs folder", "live"),
        (ANTHROPOMORPHIC, "Try a second path", "The parser wants a string", "want"),
    ),
)
@pytest.mark.parametrize("layout", ("# {}", "- {}", "| Result |\n|---|\n| {} |"))
def test_register_positions(registry, language_pack, rule, option, nearby, term, layout):
    assert _terms(registry, language_pack, rule, layout.format(option)) == []
    assert _terms(registry, language_pack, rule, layout.format(nearby)) == [term]


@pytest.mark.parametrize(
    ("literal", "figurative"),
    (
        ("The data are lost during the backup.", "The data are lost in a flood of detail."),
        ("The message was lost in transit.", "The message was lost on the reader."),
        ("The file is lost in the archive.", "The output is lost in a sea of figures."),
        ("The data were lost in a flood.", "The speaker lost the message in a flood of details."),
        ("The signal is lost in noise.", "The message is lost amid the detail."),
    ),
)
def test_loss_complements(registry, language_pack, literal, figurative):
    assert _terms(registry, language_pack, VAGUE, literal) == []
    assert _terms(registry, language_pack, VAGUE, figurative) == ["lose"]


@pytest.mark.parametrize(
    ("response", "checklist"),
    (
        (
            "# Which method?\n\n□ I do not do it.",
            "# Questionnaire\n\n## Checklist\n\n□ The script does the conversion.",
        ),
        (
            "## Which method?\n\n- □ I do not do it.",
            "# Questionnaire\n\n## Preparation checklist\n\n- □ The script does the conversion.",
        ),
        (
            "# Questionnaire\n\n## Checklist\n\n## Methods\n\n□ I do not do it.",
            "## Questionnaire\n\n## Exercises\n\n□ The script does the conversion.",
        ),
    ),
)
def test_local_response_scope(registry, language_pack, response, checklist):
    assert _terms(registry, language_pack, VAGUE, response) == []
    assert _terms(registry, language_pack, VAGUE, checklist) == ["do"]


def test_response_scope_ends_at_unmarked_prose(registry, language_pack):
    source = "Which method?\n\n□ I do not do it.\n\nThe script does the conversion."
    assert _terms(registry, language_pack, VAGUE, source) == ["do"]


@pytest.mark.parametrize(
    ("rule", "title", "prose", "term"),
    (
        (EVALUATIVE, "Best Practices for Scientific Computing", "The proof is elegant.", "elegant"),
        (VAGUE, "The File Lives in the Archive", "The file lives in the folder.", "live"),
        (ANTHROPOMORPHIC, "The Model Wants a String", "The parser wants a string.", "want"),
    ),
)
def test_cited_title_scope(registry, language_pack, rule, title, prose, term):
    source = f"[Wilson et al. (2014). {title}](https://doi.org/10.1234/abc) {prose}"
    assert _terms(registry, language_pack, rule, source) == [term]


def test_bibliographic_link_in_table(registry, language_pack):
    source = (
        "| Reference | Comment |\n|---|---|\n"
        "| [Wilson et al. (2014). Best Practices for Scientific Computing](paper.md) "
        "| The easy option |"
    )
    assert _terms(registry, language_pack, EVALUATIVE, source) == ["easy"]
    ordinary = "[The easy option](guide.md) is a good choice."
    assert _terms(registry, language_pack, EVALUATIVE, ordinary) == ["easy", "good"]


def test_citation_without_title_preserves_prose(registry, language_pack):
    source = "[Wilson (2014)](paper.md) gives a good example."
    assert _terms(registry, language_pack, EVALUATIVE, source) == ["good"]


@pytest.mark.parametrize(
    ("modifier", "verb"),
    (
        ("short-lived attentional capture", "The file lives in the folder."),
        ("The short-lived response decays.", "The file lived in the folder."),
        ("A long-lived branch holds the changes.", "The file has lived in the folder."),
    ),
)
def test_compound_adjective_and_verb(registry, language_pack, modifier, verb):
    assert _terms(registry, language_pack, VAGUE, modifier) == []
    assert _terms(registry, language_pack, VAGUE, verb) == ["live"]


@pytest.mark.parametrize(
    ("state", "vague"),
    (
        ("The message box stays empty.", "The terminal command stays."),
        ("The population stays active.", "The comparison stays with the gap."),
        ("The gain ratio stays at or below one.", "The file stays at this path."),
        ("The curve stays planar.", "The shift stays an interpretation."),
        ("The hidden layer stays close to a fixed projection.", "The file stays in the folder."),
        ("The encoding stays in input-frame coordinates.", "The file stays in the archive."),
        ("The procedure stays the same.", "The command stays with the script."),
        ("The procedure and the decision tree stay displayed.", "The slide stays."),
        ("The dimensionality stays near maximal.", "The file stays near the root."),
        ("The representations stay grid-like.", "The file stays on the server."),
        ("The segregation can stay high (separated regions per context).", "The model stays."),
    ),
)
def test_persistent_state(registry, language_pack, state, vague):
    assert _terms(registry, language_pack, VAGUE, state) == []
    assert _terms(registry, language_pack, VAGUE, vague) == ["stay"]


@pytest.mark.parametrize(
    ("source", "nearby"),
    (
        ("Right after the route on GitHub, the fork holds every commit.", "The right route."),
        ("The check runs right before the build.", "The right check runs before the build."),
        ("The result appears right now.", "The right result appears now."),
    ),
)
def test_temporal_right(registry, language_pack, source, nearby):
    assert _terms(registry, language_pack, EVALUATIVE, source) == []
    assert _terms(registry, language_pack, EVALUATIVE, nearby) == ["right"]


@pytest.mark.parametrize(
    ("literal", "figurative"),
    (
        ("The run resumes without losing the work already completed.", "The reader loses interest."),
        ("The backup lost the completed work.", "The model loses the contest."),
        ("The work completed before the crash was lost.", "The work was lost in a sea of detail."),
        ("The crash erased the files and lost the saved work.", "The team lost the argument."),
    ),
)
def test_loss_of_completed_work(registry, language_pack, literal, figurative):
    assert _terms(registry, language_pack, VAGUE, literal) == []
    assert _terms(registry, language_pack, VAGUE, figurative) == ["lose"]


@pytest.mark.parametrize(
    ("literal", "figurative"),
    (
        ("The saccade landed on the target.", "The fix landed on the main branch."),
        (
            "Behavioral consequence: proportion of early saccades landed on salient distractor",
            "The results landed on the existing observable.",
        ),
        ("The plane landed on the runway.", "The model landed on a choice."),
        ("The ball lands on the floor.", "The dissociation lands as a refinement."),
        ("The eye movements landed on the target.", "The results landed on the target."),
    ),
)
def test_literal_landing(registry, language_pack, literal, figurative):
    assert _terms(registry, language_pack, VAGUE, literal) == []
    assert _terms(registry, language_pack, VAGUE, figurative) == ["land"]


@pytest.mark.parametrize(
    ("rule", "statement", "nearby", "term"),
    (
        (
            VAGUE,
            "Before starting, I go through the entire statement and begin with the exercises I master",
            "The script does the conversion.",
            "do",
        ),
        (EVALUATIVE, "I find the task easy", "The task is easy.", "easy"),
        (ANTHROPOMORPHIC, "I think the model wants a string", "The parser wants a string.", "want"),
    ),
)
def test_binary_response_statement(registry, language_pack, rule, statement, nearby, term):
    source = f"- {statement}: □ yes □ no\n\n{nearby}"
    assert _terms(registry, language_pack, rule, source) == [term]


def test_binary_response_preserves_other_text(registry, language_pack):
    source = "The proof is elegant. I find it easy: □ yes □ no"
    assert _terms(registry, language_pack, EVALUATIVE, source) == ["elegant"]
    source = "The task is easy: □ pending □ complete"
    assert _terms(registry, language_pack, EVALUATIVE, source) == ["easy"]
    source = "# Checklist\n\n- The script does the conversion: □ yes □ no"
    assert _terms(registry, language_pack, VAGUE, source) == ["do"]


def test_bound_before_citation(registry, language_pack):
    source = (
        "Across cortical areas (primary sensory → higher-order associative and cognitive), "
        "tuning heterogeneity weakens, embedding dimension rises, the number of independent "
        "conditions rises, and shattering dimensionality stays near maximal [posani2024]."
    )
    assert _terms(registry, language_pack, VAGUE, source) == []
    assert _terms(registry, language_pack, VAGUE, "The file stays near the root [smith2020].") == [
        "stay"
    ]


def test_completed_work_in_coordinated_sentence(registry, language_pack):
    source = (
        "Definition: a run that meets a fault or an interruption resumes from a known state "
        "without losing the work already completed, and legitimate edge cases give correct results."
    )
    assert _terms(registry, language_pack, VAGUE, source) == []
    nearby = "The reader loses the thread before the analysis is completed."
    assert _terms(registry, language_pack, VAGUE, nearby) == ["lose"]
