"""Who an agent hears from, and what they said.

Two arms need other agents' numbers in the prompt, and they need them from
different places.

The **probe** shows one planted number. Across 13,020 severed calls no agent was
ever shown an estimate, so the floor measures drift with no input and says
nothing about whether these agents move when given one. Two rounds answers that:
the agent's own answer, then the seeded claim presented as someone else's.

The **replay** arm shows the recorded answers of an agent's lattice neighbours,
harvested from a run that already finished. Exposure happens; nothing the reader
writes reaches anyone.

The replay source is a flag, not a constant, and the choice is consequential.
Yoked to a severed run the recordings carry no seeded claim, because severed
agents are never shown one. That is the registered design, and it is why
live - replay bounds responsiveness, conversational texture and the presence of
the claim together rather than responsiveness alone (§4.1). Yoked to a live run
the recordings carry the claim, which is what a yoked control conventionally
means. Both are runnable from here and every row records which was used.
"""
from __future__ import annotations

import json
from collections import defaultdict
from pathlib import Path


def ring_lattice(n: int, degree: int) -> dict[int, list[int]]:
    """Each agent joined to its degree/2 nearest neighbours on each side.

    The registered wiring (§3.8.1). Degree eight gives a diameter of three on
    24 agents, so a single seed reaches everyone within the rounds the design
    allows; at degree four the diameter is six and agents never reached would
    sit at the floor by construction.
    """
    if degree % 2:
        raise ValueError(f"degree must be even, got {degree}")
    if degree >= n:
        raise ValueError(f"degree {degree} needs more than {n} agents")
    half = degree // 2
    return {
        i: sorted({(i + offset) % n for offset in range(-half, half + 1) if offset})
        for i in range(n)
    }


def load_recordings(path: Path) -> dict[tuple, dict[int, float]]:
    """Read a finished run into (cell, item, round) -> {agent: estimate}.

    Keyed by cell so a replay agent hears neighbours from its own temperature
    and heterogeneity condition. Replaying across cells would mix the
    manipulation into the feed.
    """
    recordings: dict[tuple, dict[int, float]] = defaultdict(dict)
    if not path.exists():
        raise FileNotFoundError(f"no recording at {path}")
    with path.open() as handle:
        for line in handle:
            line = line.strip()
            if not line:
                continue
            try:
                row = json.loads(line)
            except json.JSONDecodeError:
                continue  # a torn final line from a killed run
            if row.get("estimate") is None:
                continue
            key = (row["temperature"], row["heterogeneity"], row["item_id"], row["round"])
            recordings[key][row["agent"]] = row["estimate"]
    return dict(recordings)


def neighbour_estimates(recordings, lattice, temperature, heterogeneity,
                        item_id, round_index, agent):
    """What this agent's neighbours said in the previous round.

    Returns the values in neighbour order. A source run with fewer agents in a
    cell than this one has - the degenerate temperature-zero identical cell
    collapses to one - yields fewer values rather than an error, and the count
    is written to the log so a thin feed is visible rather than silent.
    """
    if round_index < 1:
        return []
    said = recordings.get((temperature, heterogeneity, item_id, round_index - 1), {})
    return [said[j] for j in lattice.get(agent, []) if j in said]
