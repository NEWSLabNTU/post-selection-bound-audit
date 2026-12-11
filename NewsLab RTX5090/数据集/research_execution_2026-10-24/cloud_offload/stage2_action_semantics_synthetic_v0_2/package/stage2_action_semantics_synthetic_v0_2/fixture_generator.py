"""Deterministic synthetic fixtures for the Stage-2 semantics reference."""

from __future__ import annotations

from dataclasses import dataclass
import argparse
import json
from pathlib import Path
from typing import Any, Dict, List, Optional

import numpy as np

from action_semantics import OBJECT_ARRAY_KEYS, WINDOW_ARRAY_KEYS


MASTER_SEED = 20261024


@dataclass
class GeneratedCase:
    window: Dict[str, Any]
    candidates: List[Dict[str, Any]]
    seed: int
    full_mask_ids: List[str]
    tied_ids: List[str]
    full_mask_probability: float


def derived_seed(case_index: int, master_seed: int = MASTER_SEED) -> int:
    """Derive a stable uint64 seed independently for a numbered case."""
    if case_index < 0:
        raise ValueError("case_index must be nonnegative")
    sequence = np.random.SeedSequence([master_seed, case_index])
    return int(sequence.generate_state(1, dtype=np.uint64)[0])


def _random_float32(rng: np.random.Generator, shape: tuple[int, ...]) -> np.ndarray:
    return rng.standard_normal(shape).astype(np.float32)


def _make_candidate(
    rng: np.random.Generator,
    candidate_id: str,
    rank: int,
    Th: int,
    A: int,
    Tf: int,
    full_mask: bool,
) -> Dict[str, Any]:
    history_mask = rng.random(Th) < 0.7
    future_mask = rng.random(Tf) < 0.7
    if full_mask:
        history_mask[:] = False
        future_mask[:] = False
    return {
        "candidate_id": candidate_id,
        "rank": int(rank),
        "obj_trajs": _random_float32(rng, (Th, A)),
        "obj_trajs_mask": history_mask.astype(np.bool_),
        "obj_trajs_pos": _random_float32(rng, (Th, 3)),
        "obj_trajs_last_pos": _random_float32(rng, (3,)),
        "obj_trajs_future_state": _random_float32(rng, (Tf, 4)),
        "obj_trajs_future_mask": future_mask.astype(np.bool_),
    }


def make_case(
    case_index: int,
    *,
    K: Optional[int] = None,
    Th: Optional[int] = None,
    Tf: Optional[int] = None,
    candidate_count: Optional[int] = None,
    occupied_count: Optional[int] = None,
) -> GeneratedCase:
    """Generate one contract-valid random window from the required ranges.

    When a dimension is supplied it is range-checked. A nonempty candidate
    pool always forces a full S0, exactly as required by the precondition.
    """
    seed = derived_seed(case_index)
    rng = np.random.default_rng(seed)
    K = int(rng.integers(2, 34)) if K is None else int(K)
    Th = int(rng.integers(1, 22)) if Th is None else int(Th)
    Tf = int(rng.integers(1, 61)) if Tf is None else int(Tf)
    candidate_count = int(rng.integers(0, 6)) if candidate_count is None else int(candidate_count)
    if not 2 <= K <= 33 or not 1 <= Th <= 21 or not 1 <= Tf <= 60:
        raise ValueError("K/Th/Tf outside required generator ranges")
    if not 0 <= candidate_count <= 5:
        raise ValueError("candidate_count outside 0..5")
    if candidate_count:
        if occupied_count is not None and int(occupied_count) != K:
            raise ValueError("nonempty candidate pool requires occupied_count == K")
        occupied = K
    else:
        occupied = int(rng.integers(1, K + 1)) if occupied_count is None else int(occupied_count)
        if not 1 <= occupied <= K:
            raise ValueError("occupied_count outside 1..K")

    # A, P, and Q are not bounded by the brief; these documented synthetic
    # ranges simply keep the property suite compact.
    A = int(rng.integers(1, 13))
    P = int(rng.integers(1, 9))
    Q = int(rng.integers(1, 17))
    object_specs = {
        "obj_trajs": ((K, Th, A), np.float32),
        "obj_trajs_mask": ((K, Th), np.bool_),
        "obj_trajs_pos": ((K, Th, 3), np.float32),
        "obj_trajs_last_pos": ((K, 3), np.float32),
        "obj_trajs_future_state": ((K, Tf, 4), np.float32),
        "obj_trajs_future_mask": ((K, Tf), np.bool_),
    }
    window: Dict[str, Any] = {}
    for key, (shape, dtype) in object_specs.items():
        value = np.zeros(shape, dtype=dtype)
        if dtype == np.float32:
            value[:occupied] = _random_float32(rng, (occupied,) + shape[1:])
        else:
            value[:occupied] = (rng.random((occupied,) + shape[1:]) < 0.7).astype(np.bool_)
        window[key] = value

    full_mask_probability = float(rng.uniform(0.0, 0.8))
    full_mask_ids: List[str] = []
    slot_ids = [f"w{case_index:04d}_s{slot:02d}" for slot in range(occupied)]
    for slot, identity in enumerate(slot_ids):
        if rng.random() < full_mask_probability:
            window["obj_trajs_mask"][slot] = False
            window["obj_trajs_future_mask"][slot] = False
            full_mask_ids.append(identity)

    # The brief names tied distances but declares no distance array. We encode
    # a geometric tie in the declared last-position rows. The semantics engine
    # never computes or receives a distance/ranking field for in-window rows.
    tied_ids: List[str] = []
    if occupied >= 2 and rng.random() < 0.75:
        tie_slots = rng.choice(occupied, size=2, replace=False)
        for slot in tie_slots:
            window["obj_trajs_last_pos"][int(slot)] = np.array([3.0, 4.0, 0.0], dtype=np.float32)
        tied_ids = [slot_ids[int(slot)] for slot in tie_slots]

    window["map_polylines"] = _random_float32(rng, (P, Q, 7))
    window["map_polylines_mask"] = (rng.random((P, Q)) < 0.8).astype(np.bool_)
    window["center_gt_trajs"] = _random_float32(rng, (Tf, 4))
    window["center_gt_trajs_mask"] = (rng.random(Tf) < 0.8).astype(np.bool_)
    ego_slot = int(rng.integers(0, occupied))
    window["slot_ids"] = slot_ids + [None] * (K - occupied)
    window["ego_id"] = slot_ids[ego_slot]
    window["track_index_to_predict"] = ego_slot

    candidates: List[Dict[str, Any]] = []
    for index in range(candidate_count):
        candidate_id = f"w{case_index:04d}_c{index:02d}"
        full_mask = bool(rng.random() < full_mask_probability)
        candidate = _make_candidate(rng, candidate_id, K + 2 * index, Th, A, Tf, full_mask)
        if full_mask:
            full_mask_ids.append(candidate_id)
        candidates.append(candidate)
    return GeneratedCase(window, candidates, seed, full_mask_ids, tied_ids, full_mask_probability)


def make_example_case() -> GeneratedCase:
    """Small fixture with nonzero ego slot, all-mask row, tie, and candidates."""
    case = make_case(0, K=5, Th=4, Tf=6, candidate_count=2)
    window = case.window
    # Set deterministic identities and the nonzero ego position explicitly.
    window["slot_ids"] = ["alpha", "all_masked", "ego", "delta", "epsilon"]
    window["ego_id"] = "ego"
    window["track_index_to_predict"] = 2
    window["obj_trajs_mask"][1] = False
    window["obj_trajs_future_mask"][1] = False
    window["obj_trajs_last_pos"][0] = np.array([3.0, 4.0, 0.0], dtype=np.float32)
    window["obj_trajs_last_pos"][3] = np.array([-3.0, -4.0, 0.0], dtype=np.float32)
    case.full_mask_ids = [
        identity
        for slot, identity in enumerate(window["slot_ids"])
        if not bool(window["obj_trajs_mask"][slot].any())
    ]
    case.tied_ids = ["alpha", "delta"]
    return case


def write_example_fixture(destination: Path) -> None:
    case = make_example_case()
    destination.mkdir(parents=True, exist_ok=False)
    (destination / "window_arrays").mkdir()
    (destination / "candidates").mkdir()
    for key in OBJECT_ARRAY_KEYS + WINDOW_ARRAY_KEYS:
        np.save(destination / "window_arrays" / f"{key}.npy", case.window[key], allow_pickle=False)
    for index, candidate in enumerate(case.candidates):
        candidate_dir = destination / "candidates" / f"candidate_{index:02d}"
        candidate_dir.mkdir()
        for key in OBJECT_ARRAY_KEYS:
            np.save(candidate_dir / f"{key}.npy", candidate[key], allow_pickle=False)
        (candidate_dir / "metadata.json").write_text(
            json.dumps(
                {"candidate_id": candidate["candidate_id"], "rank": candidate["rank"]},
                indent=2,
                sort_keys=True,
            )
            + "\n",
            encoding="utf-8",
        )
    metadata = {
        "seed": case.seed,
        "master_seed": MASTER_SEED,
        "slot_ids": case.window["slot_ids"],
        "ego_id": case.window["ego_id"],
        "track_index_to_predict": case.window["track_index_to_predict"],
        "full_mask_ids": case.full_mask_ids,
        "tied_ids": case.tied_ids,
        "tie_definition": "equal Euclidean radius in obj_trajs_last_pos; not consumed by semantics",
    }
    (destination / "metadata.json").write_text(
        json.dumps(metadata, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    write_example_fixture(args.destination)


if __name__ == "__main__":
    main()

