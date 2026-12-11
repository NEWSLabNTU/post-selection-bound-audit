#!/usr/bin/env python3
"""Generate the deterministic synthetic population fixture (stdlib only)."""

from __future__ import annotations

import json
import random
from pathlib import Path
from typing import Any


SEED = 20261024
AGENT_IDS = ("alpha", "zero_real", "ego", "gamma", "delta", "epsilon", "zeta")
EGO_ID = "ego"
HISTORY_TIME = 4
HISTORY_FEATURES = 3
FUTURE_TIME = 3
FUTURE_FEATURES = 2
STATIC_FEATURES = 3
DEFAULT_K = 4


def build_fixture(seed: int = SEED) -> dict[str, Any]:
    rng = random.Random(seed)
    history: list[list[list[float]]] = []
    history_mask: list[list[bool]] = []
    future: list[list[list[float]]] = []
    future_mask: list[list[bool]] = []
    static: list[list[float]] = []

    for agent_index, agent_id in enumerate(AGENT_IDS):
        if agent_id == "zero_real":
            # Deliberately indistinguishable from numeric padding by values alone.
            # Membership is determined only by ID + occupied, not by these zeros.
            history.append([[0.0] * HISTORY_FEATURES for _ in range(HISTORY_TIME)])
            history_mask.append([False] * HISTORY_TIME)
            future.append([[0.0] * FUTURE_FEATURES for _ in range(FUTURE_TIME)])
            future_mask.append([False] * FUTURE_TIME)
            static.append([0.0] * STATIC_FEATURES)
            continue

        history.append(
            [
                [round((agent_index + 1) * 100 + time * 10 + feature + rng.random(), 8)
                 for feature in range(HISTORY_FEATURES)]
                for time in range(HISTORY_TIME)
            ]
        )
        history_mask.append([True, agent_index % 2 == 0, True, agent_index % 3 != 0])
        future.append(
            [
                [round((agent_index + 1) * 1000 + time * 10 + feature + rng.random(), 8)
                 for feature in range(FUTURE_FEATURES)]
                for time in range(FUTURE_TIME)
            ]
        )
        future_mask.append([True, agent_index % 2 != 0, True])
        # alpha and gamma deliberately tie on the second static value.  The
        # transformation never uses these values to sort or break ties.
        tie_score = 5.0 if agent_id in {"alpha", "gamma"} else float(10 - agent_index)
        static.append([float(agent_index + 1), tie_score, round(rng.random(), 8)])

    return {
        "fixture_version": "synthetic-v1",
        "seed": seed,
        "dimensions": {
            "population_agents": len(AGENT_IDS),
            "registered_slot_count": DEFAULT_K,
            "history_time": HISTORY_TIME,
            "history_features": HISTORY_FEATURES,
            "future_time": FUTURE_TIME,
            "future_features": FUTURE_FEATURES,
            "static_features": STATIC_FEATURES,
        },
        "population": {
            "ids": list(AGENT_IDS),
            "occupied": [True] * len(AGENT_IDS),
            "ego_id": EGO_ID,
            "history": history,
            "history_mask": history_mask,
            "future": future,
            "future_mask": future_mask,
            "static": static,
        },
        "registered_case": {
            "slot_count": DEFAULT_K,
            "outgoing_id": "alpha",
            "incoming_id": "delta",
            "expected_ids": ["zero_real", "ego", "gamma", "delta"],
            "expected_ego_index": 1,
        },
    }


def main() -> None:
    root = Path(__file__).resolve().parent
    output = root / "fixtures" / "fixture_seed_20261024.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(
        json.dumps(build_fixture(), indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    print(output)


if __name__ == "__main__":
    main()

