"""Rule reporting vague or colloquial verbs."""

from __future__ import annotations

from dataclasses import replace

from hermeneia.rules.base import AnnotatedRule
from hermeneia.rules.clauses import (
    children,
    clause_metadata,
    finding,
    lemma,
    register_tokens,
    token_span,
)
from hermeneia.rules.common import selected_terms

#: Dependencies that attach a particle to a verb, as in "end up" or "deal with".
PARTICLE_DEPENDENCIES = frozenset({"prt", "prep"})
#: Dependencies of a direct object. A verb of ``vague_verb_object_required`` requires one.
OBJECT_DEPENDENCIES = frozenset({"dobj", "obj"})


class VagueVerbRule(AnnotatedRule):
    """Report vague verbs such as "go" or "deal with".

    The rule exempts "stay" with an explicit property or bound.
    The property can be geometric, as in "stays planar".
    The bound can be numeric, as in "stays at zero".

    The rule exempts "land" for physical trajectories of objects or the gaze.

    The rule exempts literal loss of data, information or completed work.
    The rule still reports "lost in a flood of detail".

    A hyphenated adjective such as "short-lived" is exempt when its final token
    has the dependency ``amod`` or ``acomp``. Auxiliary verbs are exempt.
    Quoted text, marked questionnaire responses and inline code are exempt.

    A verb in the lexicon ``vague_verb_object_required`` must have a preceding subject
    and a direct object to trigger the rule. For example, "and so does the log" has
    no preceding subject.

    The option ``terms`` selects verbs from the lists ``everyday-verbs`` and
    ``phrasal-verbs``. A phrasal verb matches through its particle.
    """

    term_list_options = ("terms",)

    metadata = replace(
        clause_metadata(
            "vocabulary.vague_verb",
            "Replace a vague or colloquial verb with the relation that holds",
            options={
                "terms": {"lists": ("everyday-verbs", "phrasal-verbs"), "add": (), "remove": ()}
            },
        ),
        evidence_fields=("check", "term"),
    )

    def check(self, doc, ctx):
        """Report each vague verb of the prose sentences.

        Parameters
        ----------
        doc : Document
            Document to inspect.
        ctx : RuleContext
            Rule evaluation context.

        Returns
        -------
        list[Violation]
            One finding per vague verb.
        """
        lexicons = ctx.language_pack.lexicons
        entries = selected_terms(ctx, self.settings, "terms")
        verbs = frozenset(entry for entry in entries if " " not in entry)
        phrasal = frozenset(entry for entry in entries if " " in entry)
        object_required = frozenset(lexicons.vague_verb_object_required)
        violations = []
        for tokens, index in register_tokens(doc):
            token = tokens[index]
            if (token.pos or "").upper() != "VERB":
                continue
            # The parser can tag the second half of an adjective such as "short-lived" as a verb.
            if (
                token.dep in {"amod", "acomp"}
                and index >= 2
                and tokens[index - 1].text == "-"
                and tokens[index - 2].projection_end + 1 == token.projection_start
            ):
                continue
            verb = lemma(token)
            if verb == "land" and _literal_landing(tokens, index, lexicons.term_lists):
                continue
            if verb == "stay" and _persistent_state(tokens, index, lexicons.term_lists):
                continue
            if verb == "lose" and _literal_loss(tokens, index, lexicons.term_lists):
                continue
            term, last = _phrasal(tokens, index, verb, phrasal)
            if term is None and verb in verbs:
                if verb not in object_required or _has_subject_and_object(tokens, index):
                    term, last = verb, index
            if term is None:
                continue
            violations.append(
                finding(
                    self,
                    token_span(tokens, index, last),
                    f"'{term}' stands in for a relation: name the operation or the relation "
                    "that holds.",
                    "vague_verb",
                    "Replace the verb with the relation that holds, such as 'reads', "
                    "'contains', 'requires' or 'produces'.",
                    confidence=0.55,
                    features={"term": term},
                )
            )
        return violations


def _literal_landing(tokens, index: int, lists) -> bool:
    """Identify a trajectory, including the subject of "a proportion of saccades landed"."""
    subjects = [i for i in children(tokens, index) if tokens[i].dep == "nsubj"]
    nouns = lists.get("landing-subjects", ())
    phrases = lists.get("landing-phrases", ())
    for subject in subjects:
        if _matches_entity(tokens, subject, nouns, phrases):
            return True
        if lemma(tokens[subject]) not in lists.get("quantity-heads", ()):
            continue
        for prep in children(tokens, subject):
            if lemma(tokens[prep]) == "of" and any(
                _matches_entity(tokens, i, nouns, phrases)
                for i in children(tokens, prep)
                if tokens[i].dep == "pobj"
            ):
                return True
    return False


def _persistent_state(tokens, index: int, lists) -> bool:
    """Recognize a property or a bound that continues to hold."""
    if index + 1 == len(tokens):
        return False
    following = tokens[index + 1]
    # The parser can attach "high" to a parenthetical noun and tag "planar" as a noun.
    if following.pos == "ADJ" or lemma(following) in lists.get("state-properties", ()):
        return True
    for child in children(tokens, index):
        token = tokens[child]
        if token.dep == "acomp" or (token.dep == "attr" and token.pos == "ADJ"):
            return True
        if token.dep == "prep" and _state_boundary(tokens, child, lists):
            return True
    return False


def _state_boundary(tokens, index: int, lists) -> bool:
    """Read the object of a state preposition, including a coordinated bound."""
    prep = lemma(tokens[index])
    if prep == "in":
        return any(
            lemma(tokens[i]) in lists.get("state-frames", ()) for i in children(tokens, index)
        )
    if prep not in {"at", "above", "below", "near", "within", "under", "over"}:
        return False
    # A trailing citation can become the object of "near" in "near maximal [key]".
    if prep == "near" and index + 1 < len(tokens) and tokens[index + 1].pos == "ADJ":
        return True
    for child in children(tokens, index):
        token = tokens[child]
        if token.dep == "conj" and _state_boundary(tokens, child, lists):
            return True
        if token.dep == "pobj" and (
            token.pos in {"ADJ", "NUM"} or lemma(token) in lists.get("state-bounds", ())
        ):
            return True
    return False


def _literal_loss(tokens, index: int, lists) -> bool:
    """Identify the missing object across active, passive and reduced clauses."""
    if _figurative_loss(tokens, index, lists):
        return False
    token = tokens[index]
    affected = [
        child
        for child in children(tokens, index)
        if tokens[child].dep in OBJECT_DEPENDENCIES or tokens[child].dep == "nsubjpass"
    ]
    head = token.head_idx
    if head is not None and token.dep in {"amod", "acl"}:
        affected.append(head)
    if head is not None and token.dep in {"conj", "parataxis", "advcl"}:
        # A coordinated predicate or a parenthesis can share the subject of its head.
        affected.extend(
            child
            for child in children(tokens, head)
            if tokens[child].dep in {"nsubj", "nsubjpass"}
        )
    nouns = lists.get("information-objects", ())
    phrases = lists.get("information-phrases", ())
    return any(_matches_entity(tokens, i, nouns, phrases) for i in affected)


def _matches_entity(tokens, index: int, nouns, phrases) -> bool:
    """Match a noun alone or with a modifier, independent of the order of the two words."""
    name = lemma(tokens[index])
    if name in nouns or any(
        f"{lemma(tokens[modifier])} {name}" in phrases for modifier in children(tokens, index)
    ):
        return True
    # In a long clause, "completed" can attach to the main verb of "work already completed".
    following = index + 1
    if following < len(tokens) and tokens[following].pos == "ADV":
        following += 1
    return (
        following < len(tokens)
        and tokens[following].pos == "VERB"
        and f"{lemma(tokens[following])} {name}" in phrases
    )


def _figurative_loss(tokens, index: int, lists) -> bool:
    """Distinguish obscured information from a missing record by the complement of "lose"."""
    people = lists.get("person-nouns", frozenset()) | lists.get("personal-pronouns", frozenset())
    for prep in children(tokens, index):
        if tokens[prep].dep != "prep":
            continue
        for obj in children(tokens, prep):
            if tokens[obj].dep != "pobj":
                continue
            noun = lemma(tokens[obj])
            if lemma(tokens[prep]) == "on" and noun in people:
                return True
            if lemma(tokens[prep]) not in {"in", "amid", "among", "amidst"}:
                continue
            if noun in lists.get("loss-obscurers", ()):
                return True
            if noun in lists.get("loss-metaphors", ()) and any(
                lemma(tokens[child]) == "of" for child in children(tokens, obj)
            ):
                return True
    return False


def _has_subject_and_object(tokens, index: int) -> bool:
    """Whether the verb at ``index`` governs a direct object and a nominal subject before it.

    The parser reads the inverted subject of "and so does the log" as an object, so the clause has
    no subject before the verb.
    """
    dependents = children(tokens, index)
    has_object = any((tokens[child].dep or "") in OBJECT_DEPENDENCIES for child in dependents)
    return has_object and any(
        tokens[child].dep == "nsubj" and child < index for child in dependents
    )


def _phrasal(tokens, index: int, verb: str, phrasal: frozenset[str]) -> tuple[str | None, int]:
    """Return the phrasal verb formed by a verb and one of its particles, with the particle index."""
    for child in children(tokens, index):
        if (tokens[child].dep or "") not in PARTICLE_DEPENDENCIES:
            continue
        candidate = f"{verb} {tokens[child].text.lower()}"
        if candidate in phrasal:
            return candidate, max(index, child)
    return None, index


def register(registry) -> None:
    """Register the rule.

    Parameters
    ----------
    registry : RuleRegistry
        Rule registry used to resolve implementations.
    """
    registry.add(VagueVerbRule)
