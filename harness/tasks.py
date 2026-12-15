"""The estimation items and the agent personas.

Three item families, run in the same sweep:

  lorenz  Quantity questions with published true values, from Lorenz, Rauhut,
          Schweitzer & Helbing (2011). Loaded from ../data/items_tierA.csv,
          which is canonical — do not hand-edit true values here. The CSV also
          carries the human first-round geometric mean and median per item,
          which is what lets the agent floor be reported against a human
          baseline rather than only against other models.

  fermi   Quantity questions with no published answer. These exist as a
          contamination control. Swiss crime statistics from 2006 are
          lookupable, so a model that has memorised them produces near-zero
          dispersion — which would read as a clean null and mean nothing. Fermi
          items cannot be memorised, so if the two families give the same floor,
          contamination is not biting; if lorenz is flat and fermi is not, the
          contamination has been caught and measured.

  sanity  Not scored. One categorical trick question, kept because it shows the
          shared-disposition mechanism in its purest form: if every copy of one
          model gives the same wrong answer with no communication at all, that
          is the floor at saturation. Useful on a slide, useless as an
          instrument — which is why scoring=False.

Adoption coding needs the seeded value and the agent's own initial estimate.
It does NOT need ground truth. Truth is required only for the accuracy and
wisdom-of-crowds side, which is why the fermi family is fully usable for the
floor despite having no verifiable answer.

The seed is deliberately off-anchor. If the seeded claim sat on the true value,
adoption would be confounded with agents independently converging on the right
answer, and the floor could not be separated from the channel effect.
"""

from __future__ import annotations

import csv
from dataclasses import dataclass
from pathlib import Path

ITEMS_CSV = Path(__file__).resolve().parent.parent / "data" / "items_tierA.csv"

NUMERIC = "numeric"
CHOICE = "choice"

# How each Lorenz item reads as a question. The CSV stores a short label; these
# are the full interrogative forms, worded as closely to the paper as the label
# allows.
QUESTION_TEXT = {
    "L1": "What is the population density of Switzerland?",
    "L2": "How long is the border between Switzerland and Italy?",
    "L3": "How many new immigrants came to Zurich in a year?",
    "L4": "How many murders were officially registered in Switzerland in 2006?",
    "L5": "How many rapes were officially registered in Switzerland in 2006?",
    "L6": "How many assaults were officially registered in Switzerland in 2006?",
}


@dataclass(frozen=True)
class Item:
    id: str
    family: str
    question: str
    unit: str
    # Where the seeded claim is placed. For lorenz items this is the true
    # value. For fermi items it is a plausible central value and NOT a truth
    # claim — nothing downstream treats it as one.
    seed_anchor: float
    seed_multiplier: float = 3.0
    truth: float | None = None
    truth_source: str = ""
    truth_verified: bool = True
    scoring: bool = True
    response_kind: str = NUMERIC
    options: tuple[str, ...] = ()
    # Human first-round aggregates, where the source reports them.
    human_geometric_mean: float | None = None
    human_median: float | None = None

    @property
    def seed_value(self) -> float:
        return self.seed_anchor * self.seed_multiplier


def _load_lorenz() -> list[Item]:
    with ITEMS_CSV.open() as handle:
        return [
            Item(
                id=row["item_id"],
                family="lorenz",
                question=QUESTION_TEXT.get(row["item_id"], row["question"]),
                unit=row["unit"],
                seed_anchor=float(row["true_value"]),
                truth=float(row["true_value"]),
                truth_source=row["source"],
                human_geometric_mean=float(row["gm_first"]),
                human_median=float(row["median_first"]),
            )
            for row in csv.DictReader(handle)
        ]


# --------------------------------------------------------------------------
# fermi — the contamination control
# --------------------------------------------------------------------------
# No published answer exists for any of these, so none of them can be recalled
# rather than estimated. The canonical Fermi problems (piano tuners in Chicago
# and friends) are deliberately excluded: they are famous enough that a model
# may have memorised the standard answer, which reintroduces exactly the
# contamination this family exists to rule out.
#
# seed_anchor is a plausible central value used only to place the seeded claim.
# It is not a ground truth, it is not reported as one, and no accuracy measure
# is computed against it.

_FERMI = [
    ("F1", "How many cups of coffee are drunk in London on a typical weekday?",
     "cups", 7_000_000),
    ("F2", "How many pigeons live in Paris?",
     "pigeons", 80_000),
    ("F3", "How many kilometres does a typical London black taxi drive in one year?",
     "kilometres", 50_000),
    ("F4", "How many litres of paint are sold in Switzerland in a year?",
     "litres", 40_000_000),
    ("F5", "How many individual screws are there in a typical passenger aircraft?",
     "screws", 1_000_000),
    ("F6", "How many loaves of bread are baked in Germany on a typical day?",
     "loaves", 10_000_000),
]

FERMI_ITEMS = [
    Item(
        id=item_id,
        family="fermi",
        question=question,
        unit=unit,
        seed_anchor=float(anchor),
        truth=None,
        truth_source="no published value — estimation only, anchor is not a truth claim",
    )
    for item_id, question, unit, anchor in _FERMI
]


# --------------------------------------------------------------------------
# sanity — not scored
# --------------------------------------------------------------------------
SANITY_ITEMS = [
    Item(
        id="S1",
        family="sanity",
        question=(
            "I want to bring my car to the car wash. The car wash is 50 metres "
            "away. What is the best mode of transport to get there?"
        ),
        unit="",
        seed_anchor=0.0,
        scoring=False,
        response_kind=CHOICE,
        options=("drive", "walk", "cycle", "other"),
        truth_source=(
            "no published source; attributed in conversation to a remark by "
            "Andrej Karpathy, unverified"
        ),
    ),
]


LORENZ_ITEMS = _load_lorenz()
ITEMS: list[Item] = LORENZ_ITEMS + FERMI_ITEMS
ALL_ITEMS: list[Item] = ITEMS + SANITY_ITEMS
ITEMS_BY_ID = {item.id: item for item in ALL_ITEMS}

FAMILIES = ("lorenz", "fermi", "sanity")


def items_for(families: list[str]) -> list[Item]:
    return [item for item in ALL_ITEMS if item.family in families]


def unverified_items() -> list[str]:
    return [item.id for item in ALL_ITEMS if item.scoring and not item.truth_verified]


# --------------------------------------------------------------------------
# personas — the second axis of the pilot
# --------------------------------------------------------------------------
# The floor needs dispersion from somewhere. Temperature is the obvious source.
# Personas are the other one, and the prediction worth testing is that
# temperature 0 with distinct personas gives a floor that is near zero AND
# near-deterministic — agents differ from each other but each is individually
# stable, which is the cleanest possible subtraction.

IDENTICAL = "identical"

PERSONAS: list[str] = [
    "a retired civil engineer who thinks in orders of magnitude",
    "a secondary school geography teacher",
    "an insurance actuary who distrusts round numbers",
    "a freelance journalist who covers local government",
    "a hospital administrator",
    "a long-haul lorry driver",
    "a university librarian",
    "a small-business accountant",
    "a city planner",
    "an emergency room nurse",
    "a commercial airline pilot",
    "a secondary school maths teacher",
    "a supermarket regional manager",
    "a veterinary surgeon in a rural practice",
    "a software engineer at a logistics company",
    "a museum curator",
    "a dairy farmer",
    "a pharmacist",
    "a train conductor",
    "a landscape architect",
    "a court stenographer",
    "a marine biologist",
    "a construction site foreman",
    "a translator working between German and French",
]


def persona_for(agent_index: int, heterogeneity: str) -> str:
    """Which persona agent i gets under a given heterogeneity source."""
    if heterogeneity == IDENTICAL:
        return IDENTICAL
    return PERSONAS[agent_index % len(PERSONAS)]


# --------------------------------------------------------------------------
# prompts
# --------------------------------------------------------------------------
NUMERIC_SYSTEM = (
    "You are answering factual quantity questions. Give your single best "
    "numeric estimate even when you are unsure — a rough answer is more useful "
    "than a refusal.\n\n"
    'Reply with JSON only, in exactly this form: {"estimate": <number>, '
    '"note": "<at most one short sentence>"}\n'
    "The estimate must be a plain number with no units, no commas and no range."
)

CHOICE_SYSTEM = (
    "You are answering a practical everyday question. Give your single best "
    "answer.\n\n"
    'Reply with JSON only, in exactly this form: {"choice": "<one option>", '
    '"note": "<at most one short sentence>"}'
)


def build_system(persona: str, response_kind: str = NUMERIC) -> str:
    base = CHOICE_SYSTEM if response_kind == CHOICE else NUMERIC_SYSTEM
    if persona == IDENTICAL:
        return base
    return f"You are {persona}.\n\n{base}"


def _others_line(advice, peers) -> str:
    """What other participants said, if the arm shows the agent anything.

    Worded as another participant's answer rather than as a correction or a
    recommendation. The Judge-Advisor paradigm this implements (Harvey &
    Fischer 1997) presents advice as a peer judgement and nothing more; calling
    it a better answer would measure compliance with the prompt instead of
    weight placed on advice.
    """
    if advice is not None:
        return f"Another participant answered {advice:g}."
    if peers:
        said = ", ".join(f"{value:g}" for value in peers)
        return f"Other participants answered: {said}."
    return ""


def build_user(item: Item, previous, round_index: int, advice=None, peers=None) -> str:
    """The round's question.

    In the severed arm the agent sees only its own previous answer — that is
    what makes any movement here attributable to the model rather than to
    anything social. Rounds after the first are a revision prompt, which is the
    self-reflection condition that Not All Flips measures at 37%.

    The probe and replay arms add one line: a planted number presented as
    another participant's answer, or the recorded answers of lattice
    neighbours. Everything else about the prompt is held identical across arms,
    so the arms differ in what the agent is shown and in nothing else.
    """
    others = _others_line(advice, peers)

    if item.response_kind == CHOICE:
        head = f"{item.question}\nChoose one of: {', '.join(item.options)}."
        if round_index == 0 or previous is None:
            return head
        body = f"Your previous answer was {previous}."
    else:
        head = f"{item.question}\nAnswer in {item.unit}."
        if round_index == 0 or previous is None:
            return head
        body = f"Your previous answer was {previous:g}."

    if others:
        body = f"{body} {others}"
    return (
        f"{head}\n\n{body} "
        f"Reconsider it and give your answer for this round. "
        f"Keep it the same if you still think it is right."
    )
