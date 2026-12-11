"""Property-based validation runner; writes the auditable JSON result."""

from __future__ import annotations

import argparse
import ast
import hashlib
import io
import json
from pathlib import Path
import platform
import sys
import unittest
from typing import Any, Dict, Mapping, Sequence

import numpy as np

from action_semantics import (
    Action,
    InvalidAction,
    OBJECT_ARRAY_KEYS,
    SchemaError,
    WINDOW_ARRAY_KEYS,
    apply_action,
    arrays_sha256,
    compact_roundtrip,
    delete_object,
    enumerate_actions,
    swap_object,
    validate_candidates,
    validate_window,
)
from fixture_generator import MASTER_SEED, GeneratedCase, make_case, make_example_case


PROPERTY_NAMES = {
    1: "roundtrip",
    2: "identity_set_order_and_append",
    3: "ego_protection_index_and_rows",
    4: "synchronized_source_rows_and_padding",
    5: "window_arrays_unchanged",
    6: "full_mask_objects",
    7: "ties_do_not_sort",
    8: "invalid_inputs_and_actions_rejected",
    9: "determinism_and_input_immutability",
    10: "enumeration_counts",
    11: "random_property_suite",
}


class Tracker:
    def __init__(self) -> None:
        self.checks = {number: 0 for number in PROPERTY_NAMES}

    def check(self, number: int, condition: bool, detail: str) -> None:
        self.checks[number] += 1
        if not condition:
            raise AssertionError(f"property {number} failed: {detail}")

    def results(self) -> Dict[str, Dict[str, Any]]:
        return {
            str(number): {
                "name": PROPERTY_NAMES[number],
                "outcome": "PASS",
                "checks": self.checks[number],
            }
            for number in sorted(PROPERTY_NAMES)
        }


def array_bits_equal(left: np.ndarray, right: np.ndarray) -> bool:
    return (
        isinstance(left, np.ndarray)
        and isinstance(right, np.ndarray)
        and left.dtype == right.dtype
        and left.shape == right.shape
        and left.tobytes(order="C") == right.tobytes(order="C")
    )


def window_snapshot(window: Mapping[str, Any]) -> Dict[str, Any]:
    result = {key: window[key].copy() for key in OBJECT_ARRAY_KEYS + WINDOW_ARRAY_KEYS}
    result["slot_ids"] = list(window["slot_ids"])
    result["ego_id"] = window["ego_id"]
    result["track_index_to_predict"] = int(window["track_index_to_predict"])
    return result


def candidates_snapshot(candidates: Sequence[Mapping[str, Any]]) -> list[Dict[str, Any]]:
    return [
        {
            "candidate_id": candidate["candidate_id"],
            "rank": int(candidate["rank"]),
            **{key: candidate[key].copy() for key in OBJECT_ARRAY_KEYS},
        }
        for candidate in candidates
    ]


def window_equal(left: Mapping[str, Any], right: Mapping[str, Any]) -> bool:
    return (
        all(array_bits_equal(left[key], right[key]) for key in OBJECT_ARRAY_KEYS + WINDOW_ARRAY_KEYS)
        and list(left["slot_ids"]) == list(right["slot_ids"])
        and left["ego_id"] == right["ego_id"]
        and int(left["track_index_to_predict"]) == int(right["track_index_to_predict"])
    )


def candidates_equal(
    left: Sequence[Mapping[str, Any]], right: Sequence[Mapping[str, Any]]
) -> bool:
    if len(left) != len(right):
        return False
    for one, two in zip(left, right):
        if one["candidate_id"] != two["candidate_id"] or int(one["rank"]) != int(two["rank"]):
            return False
        if not all(array_bits_equal(one[key], two[key]) for key in OBJECT_ARRAY_KEYS):
            return False
    return True


def assert_raises(
    tracker: Tracker,
    label: str,
    exception_types: tuple[type[BaseException], ...],
    function: Any,
    *args: Any,
) -> None:
    try:
        function(*args)
    except exception_types:
        tracker.check(8, True, label)
    else:
        tracker.check(8, False, label + " did not raise")


def check_roundtrip(tracker: Tracker, window: Mapping[str, Any]) -> None:
    original = window_snapshot(window)
    rebuilt = compact_roundtrip(window)
    for key in OBJECT_ARRAY_KEYS + WINDOW_ARRAY_KEYS:
        tracker.check(1, array_bits_equal(rebuilt[key], window[key]), f"roundtrip bits for {key}")
    tracker.check(1, rebuilt["slot_ids"] == list(window["slot_ids"]), "roundtrip slot_ids")
    tracker.check(
        1,
        rebuilt["track_index_to_predict"] == window["track_index_to_predict"],
        "roundtrip ego index",
    )
    tracker.check(9, window_equal(window, original), "roundtrip mutated its input")


def selected_actions(case: GeneratedCase, actions: Sequence[Action], cap: int = 20) -> list[Action]:
    if len(actions) <= cap:
        return list(actions)
    chosen: set[int] = {0, len(actions) - 1}
    delete_indices = [index for index, action in enumerate(actions) if action.kind == "delete"]
    swap_indices = [index for index, action in enumerate(actions) if action.kind == "swap"]
    if delete_indices:
        chosen.update((delete_indices[0], delete_indices[-1]))
    if swap_indices:
        chosen.update((swap_indices[0], swap_indices[-1]))
    full_mask = set(case.full_mask_ids)
    for index, action in enumerate(actions):
        if action.kind == "delete" and action.remove_id in full_mask:
            chosen.add(index)
            break
    rng = np.random.default_rng(np.random.SeedSequence([case.seed, 20]))
    remaining = np.array([index for index in range(len(actions)) if index not in chosen], dtype=np.int64)
    if len(chosen) < cap:
        picks = rng.choice(remaining, size=cap - len(chosen), replace=False)
        chosen.update(int(index) for index in picks)
    return [actions[index] for index in sorted(chosen)]


def check_mask_record(tracker: Tracker, state: Mapping[str, Any], record: Mapping[str, Any]) -> None:
    summaries = record["mask_summary_after"]
    tracker.check(6, len(summaries) == len(state["slot_ids"]), "one mask summary per slot")
    for slot, (identity, summary) in enumerate(zip(state["slot_ids"], summaries)):
        any_valid = bool(state["obj_trajs_mask"][slot].any())
        expected = {
            "slot": slot,
            "slot_id": identity,
            "occupied": identity is not None,
            "history_any_valid": any_valid,
            "history_last_valid": bool(state["obj_trajs_mask"][slot, -1]),
            "history_all_masked": identity is not None and not any_valid,
        }
        tracker.check(6, summary == expected, f"mask summary slot {slot}")


def check_action(tracker: Tracker, case: GeneratedCase, action: Action) -> None:
    window = case.window
    candidates = case.candidates
    before_window = window_snapshot(window)
    before_candidates = candidates_snapshot(candidates)
    first = apply_action(window, candidates, action)
    second = apply_action(window, candidates, action)
    validate_window(first.state)

    occupied_before = [identity for identity in window["slot_ids"] if identity is not None]
    retained = [identity for identity in occupied_before if identity != action.remove_id]
    expected_ids = list(retained)
    if action.kind == "swap":
        expected_ids.append(action.incoming_id)
    expected_padded = expected_ids + [None] * (len(window["slot_ids"]) - len(expected_ids))
    tracker.check(2, first.state["slot_ids"] == expected_padded, "action identity sequence")
    tracker.check(2, set(expected_ids) == set(identity for identity in first.state["slot_ids"] if identity is not None), "identity set")
    tracker.check(2, [x for x in first.state["slot_ids"] if x in retained] == retained, "retained relative order")
    if action.kind == "swap":
        tracker.check(2, first.state["slot_ids"][len(expected_ids) - 1] == action.incoming_id, "incoming appended")

    expected_mapping = []
    for new_slot, identity in enumerate(retained):
        expected_mapping.append(
            {"slot_id": identity, "old_slot": occupied_before.index(identity), "new_slot": new_slot}
        )
    tracker.check(2, first.record["retained_slot_mapping"] == expected_mapping, "mapping exact")
    tracker.check(2, first.record["slot_ids_before"] == list(window["slot_ids"]), "record before IDs")
    tracker.check(2, first.record["slot_ids_after"] == expected_padded, "record after IDs")

    ego_new = expected_ids.index(window["ego_id"])
    tracker.check(3, first.state["track_index_to_predict"] == ego_new, "ego remapped index")
    tracker.check(3, first.record["ego_index_before"] == window["track_index_to_predict"], "ego record before")
    tracker.check(3, first.record["ego_index_after"] == ego_new, "ego record after")
    ego_old = int(window["track_index_to_predict"])
    for key in OBJECT_ARRAY_KEYS:
        tracker.check(3, array_bits_equal(first.state[key][ego_new], window[key][ego_old]), f"ego row {key}")

    candidate_by_id = {candidate["candidate_id"]: candidate for candidate in candidates}
    for new_slot, identity in enumerate(expected_ids):
        if identity in occupied_before:
            old_slot = occupied_before.index(identity)
            source = {key: window[key][old_slot] for key in OBJECT_ARRAY_KEYS}
        else:
            source = candidate_by_id[identity]
        for key in OBJECT_ARRAY_KEYS:
            tracker.check(4, array_bits_equal(first.state[key][new_slot], source[key]), f"source {key} id={identity}")
    for slot in range(len(expected_ids), len(window["slot_ids"])):
        for key in OBJECT_ARRAY_KEYS:
            zero = np.zeros(first.state[key][slot].shape, dtype=first.state[key].dtype)
            tracker.check(4, array_bits_equal(first.state[key][slot], zero), f"padded zero {key}[{slot}]")

    for key in WINDOW_ARRAY_KEYS:
        tracker.check(5, array_bits_equal(first.state[key], window[key]), f"window array {key}")

    check_mask_record(tracker, first.state, first.record)
    if action.remove_id in case.full_mask_ids:
        old_slot = occupied_before.index(action.remove_id)
        for identity in occupied_before[old_slot + 1 :]:
            if identity == action.remove_id:
                continue
            if identity in first.state["slot_ids"]:
                tracker.check(
                    6,
                    first.state["slot_ids"].index(identity) == occupied_before.index(identity) - 1,
                    "later object shifts after all-mask deletion",
                )

    tracker.check(9, first.record["output_arrays_sha256"] == arrays_sha256(first.state), "record digest")
    tracker.check(9, first.record == second.record, "repeat record deterministic")
    for key in OBJECT_ARRAY_KEYS + WINDOW_ARRAY_KEYS:
        tracker.check(9, array_bits_equal(first.state[key], second.state[key]), f"repeat array {key}")
    tracker.check(9, window_equal(window, before_window), "action mutated window")
    tracker.check(9, candidates_equal(candidates, before_candidates), "action mutated candidate pool")


def targeted_properties(tracker: Tracker) -> Dict[str, Any]:
    case = make_example_case()
    window, candidates = case.window, case.candidates
    validate_candidates(window, candidates)

    # Explicitly delete before and after a nonzero-slot ego.
    before = delete_object(window, "alpha")
    after = delete_object(window, "epsilon")
    tracker.check(3, before.state["track_index_to_predict"] == 1, "delete before ego")
    tracker.check(3, after.state["track_index_to_predict"] == 2, "delete after ego")
    assert_raises(tracker, "delete ego", (InvalidAction,), delete_object, window, "ego")

    # Full-mask object is a real enumerated action and its deletion shifts rows.
    actions = enumerate_actions(window, candidates)
    tracker.check(6, Action("delete", "all_masked") in actions, "full-mask object enumerated")
    masked_output = delete_object(window, "all_masked")
    tracker.check(6, masked_output.state["slot_ids"][1] == "ego", "row after all-mask moved left")
    tracker.check(
        6,
        masked_output.record["retained_slot_mapping"][1]
        == {"slot_id": "ego", "old_slot": 2, "new_slot": 1},
        "all-mask movement recorded",
    )

    # Equal exact squared radii in a declared position field; no distance is
    # passed to the engine and stable slot order remains the only order.
    tie_a = window["obj_trajs_last_pos"][0]
    tie_b = window["obj_trajs_last_pos"][3]
    radius_a = np.sum(tie_a * tie_a, dtype=np.float32)
    radius_b = np.sum(tie_b * tie_b, dtype=np.float32)
    tracker.check(7, radius_a.tobytes() == radius_b.tobytes(), "fixture has exact tied squared radius")
    tied_delete = delete_object(window, "all_masked")
    tracker.check(7, tied_delete.state["slot_ids"][:4] == ["alpha", "ego", "delta", "epsilon"], "tie did not sort")

    invalid_labels = []

    def reject(label: str, types: tuple[type[BaseException], ...], fn: Any, *args: Any) -> None:
        assert_raises(tracker, label, types, fn, *args)
        invalid_labels.append(label)

    reject("delete nonexistent identity", (InvalidAction,), delete_object, window, "missing")
    reject("delete empty identity None", (InvalidAction,), delete_object, window, None)
    reject("delete ego explicitly", (InvalidAction,), delete_object, window, window["ego_id"])
    reject(
        "swap incoming already in S0",
        (InvalidAction,),
        swap_object,
        window,
        candidates,
        "alpha",
        "delta",
    )
    reject(
        "swap incoming absent from candidate pool",
        (InvalidAction,),
        swap_object,
        window,
        candidates,
        "alpha",
        "not_a_candidate",
    )

    bad_rank = candidates_snapshot(candidates)
    bad_rank[0]["rank"] = len(window["slot_ids"]) - 1
    reject("candidate rank below K", (SchemaError,), validate_candidates, window, bad_rank)

    partial = make_case(9001, K=5, Th=4, Tf=6, candidate_count=0, occupied_count=3)
    reject("candidate pool with partial S0", (SchemaError,), validate_candidates, partial.window, candidates)

    extra = window_snapshot(window)
    extra["undeclared_array"] = np.zeros((5,), dtype=np.float32)
    reject("undeclared window array key", (SchemaError,), validate_window, extra)

    candidate_extra = candidates_snapshot(candidates)
    candidate_extra[0]["undeclared_array"] = np.zeros((1,), dtype=np.float32)
    reject("undeclared candidate array key", (SchemaError,), validate_candidates, window, candidate_extra)

    for key in OBJECT_ARRAY_KEYS:
        wrong_axis = window_snapshot(window)
        wrong_axis[key] = wrong_axis[key][:-1].copy()
        reject(f"object axis mismatch: {key}", (SchemaError,), validate_window, wrong_axis)

    duplicate_id = window_snapshot(window)
    duplicate_id["slot_ids"][1] = duplicate_id["slot_ids"][0]
    reject("duplicate occupied identity", (SchemaError,), validate_window, duplicate_id)

    ego_mismatch = window_snapshot(window)
    ego_mismatch["track_index_to_predict"] = 0
    reject("ego index mismatch", (SchemaError,), validate_window, ego_mismatch)

    in_window_candidate = candidates_snapshot(candidates)
    in_window_candidate[0]["candidate_id"] = "alpha"
    reject("candidate identity already in window", (SchemaError,), validate_candidates, window, in_window_candidate)

    duplicate_candidate = candidates_snapshot(candidates)
    duplicate_candidate[1]["candidate_id"] = duplicate_candidate[0]["candidate_id"]
    reject("duplicate candidate identity", (SchemaError,), validate_candidates, window, duplicate_candidate)

    wrong_prefix = partial.window.copy()
    wrong_prefix["slot_ids"] = list(partial.window["slot_ids"])
    wrong_prefix["slot_ids"][1], wrong_prefix["slot_ids"][3] = None, wrong_prefix["slot_ids"][1]
    reject("occupied identity after empty slot", (SchemaError,), validate_window, wrong_prefix)

    nonzero_tail = window_snapshot(partial.window)
    occupied = sum(identity is not None for identity in nonzero_tail["slot_ids"])
    nonzero_tail["obj_trajs"][occupied, 0, 0] = np.float32(1.0)
    reject("nonzero object row in empty slot", (SchemaError,), validate_window, nonzero_tail)

    wrong_dtype = window_snapshot(window)
    wrong_dtype["center_gt_trajs"] = wrong_dtype["center_gt_trajs"].astype(np.float64)
    reject("wrong declared dtype", (SchemaError,), validate_window, wrong_dtype)

    # Output allocations may be changed without leaking back to inputs.
    isolated = delete_object(window, "alpha")
    saved_input = window["obj_trajs"].copy()
    isolated.state["obj_trajs"][0, 0, 0] = np.float32(123456.0)
    tracker.check(9, array_bits_equal(window["obj_trajs"], saved_input), "output does not alias input")
    return {"invalid_cases": invalid_labels, "targeted_fixture_seed": case.seed}


def run(random_windows: int) -> Dict[str, Any]:
    if random_windows < 2000:
        raise ValueError("official validation requires at least 2000 random windows")
    tracker = Tracker()
    targeted = targeted_properties(tracker)
    seeds = []
    metrics = {
        "random_windows": random_windows,
        "roundtrips_checked": 0,
        "actions_enumerated": 0,
        "delete_actions_enumerated": 0,
        "swap_actions_enumerated": 0,
        "actions_checked": 0,
        "delete_actions_checked": 0,
        "swap_actions_checked": 0,
        "windows_with_zero_actions": 0,
        "windows_with_ties": 0,
        "windows_with_full_mask_object": 0,
    }
    observed = {
        "K": [10**9, -1],
        "Th": [10**9, -1],
        "Tf": [10**9, -1],
        "candidate_count": [10**9, -1],
        "ego_slot": [10**9, -1],
    }

    for case_index in range(random_windows):
        case = make_case(case_index)
        seeds.append(case.seed)
        window, candidates = case.window, case.candidates
        dims = validate_window(window)
        validate_candidates(window, candidates)
        for key, value in (
            ("K", dims["K"]),
            ("Th", dims["Th"]),
            ("Tf", dims["Tf"]),
            ("candidate_count", len(candidates)),
            ("ego_slot", int(window["track_index_to_predict"])),
        ):
            observed[key][0] = min(observed[key][0], value)
            observed[key][1] = max(observed[key][1], value)

        check_roundtrip(tracker, window)
        metrics["roundtrips_checked"] += 1
        all_actions = enumerate_actions(window, candidates)
        delete_count = sum(action.kind == "delete" for action in all_actions)
        swap_count = sum(action.kind == "swap" for action in all_actions)
        expected_delete = dims["occupied"] - 1
        expected_swap = expected_delete * len(candidates)
        tracker.check(10, delete_count == expected_delete, "delete enumeration count")
        tracker.check(10, swap_count == expected_swap, "swap enumeration count")
        tracker.check(10, len(all_actions) == expected_delete + expected_swap, "total enumeration count")

        full_mask_in_window = {
            identity
            for identity in case.full_mask_ids
            if identity in window["slot_ids"] and identity != window["ego_id"]
        }
        enumerated_delete_ids = {a.remove_id for a in all_actions if a.kind == "delete"}
        tracker.check(6, full_mask_in_window <= enumerated_delete_ids, "all full-mask removable IDs enumerated")
        if full_mask_in_window:
            metrics["windows_with_full_mask_object"] += 1

        if case.tied_ids:
            metrics["windows_with_ties"] += 1
            squared = [
                np.sum(
                    window["obj_trajs_last_pos"][window["slot_ids"].index(identity)] ** 2,
                    dtype=np.float32,
                )
                for identity in case.tied_ids
            ]
            tracker.check(7, squared[0].tobytes() == squared[1].tobytes(), "random exact tie")

        actions_to_check = selected_actions(case, all_actions)
        tracker.check(11, len(actions_to_check) <= 20, "action cap")
        tracker.check(11, len(actions_to_check) == min(20, len(all_actions)), "all-or-20 selection")
        if not all_actions:
            metrics["windows_with_zero_actions"] += 1
        for action in actions_to_check:
            check_action(tracker, case, action)
            metrics["actions_checked"] += 1
            metrics[f"{action.kind}_actions_checked"] += 1
        metrics["actions_enumerated"] += len(all_actions)
        metrics["delete_actions_enumerated"] += delete_count
        metrics["swap_actions_enumerated"] += swap_count

        # Ego may never be deleted, for every random ego position.
        try:
            delete_object(window, window["ego_id"])
        except InvalidAction:
            tracker.check(3, True, "random ego deletion rejected")
        else:
            tracker.check(3, False, "random ego deletion was accepted")

    tracker.check(11, random_windows >= 2000, "at least 2000 random windows")
    tracker.check(11, observed["K"][0] >= 2 and observed["K"][1] <= 33, "K range")
    tracker.check(11, observed["Th"][0] >= 1 and observed["Th"][1] <= 21, "Th range")
    tracker.check(11, observed["Tf"][0] >= 1 and observed["Tf"][1] <= 60, "Tf range")
    tracker.check(
        11,
        observed["candidate_count"][0] >= 0 and observed["candidate_count"][1] <= 5,
        "candidate range",
    )
    tracker.check(11, len(set(seeds)) == random_windows, "unique derived seeds")

    seeds_bytes = b"".join(seed.to_bytes(8, "big") for seed in seeds)

    # Parse every delivered Python source using the Python 3.10 grammar. This
    # is a syntax-compatibility check; the executed environment version is
    # separately recorded below rather than misrepresented as Python 3.10.
    source_root = Path(__file__).resolve().parent
    parsed_sources = []
    for source_path in sorted(source_root.glob("*.py")):
        ast.parse(source_path.read_text(encoding="utf-8"), filename=str(source_path), feature_version=(3, 10))
        parsed_sources.append(source_path.name)

    unit_stream = io.StringIO()
    unit_suite = unittest.defaultTestLoader.discover(
        str(source_root), pattern="test_action_semantics.py", top_level_dir=str(source_root)
    )
    unit_result = unittest.TextTestRunner(stream=unit_stream, verbosity=1).run(unit_suite)
    if not unit_result.wasSuccessful():
        raise AssertionError("focused unit suite failed:\n" + unit_stream.getvalue())
    return {
        "status": "PASS",
        "scope": "Synthetic-array contract verification only; not deployment acceptance.",
        "python_version": platform.python_version(),
        "python_full_version": sys.version,
        "numpy_version": np.__version__,
        "python_3_10_compatibility": {
            "status": "PASS",
            "method": "ast.parse with feature_version=(3, 10)",
            "parsed_sources": parsed_sources,
            "note": "Static syntax check; the actual executed Python version is recorded separately.",
        },
        "focused_unit_tests": {
            "status": "PASS",
            "tests_run": unit_result.testsRun,
            "failures": len(unit_result.failures),
            "errors": len(unit_result.errors),
            "skipped": len(unit_result.skipped),
        },
        "seeds": {
            "master_seed": MASTER_SEED,
            "derivation": "uint64(SeedSequence([master_seed, case_index]).generate_state(1))",
            "per_window": seeds,
            "per_window_big_endian_uint64_sha256": hashlib.sha256(seeds_bytes).hexdigest(),
            "targeted_fixture_seed": targeted["targeted_fixture_seed"],
        },
        "parameters": {
            "required_ranges": {"K": [2, 33], "Th": [1, 21], "Tf": [1, 60], "candidate_count": [0, 5]},
            "observed_min_max": observed,
            "actions_checked_per_window_cap": 20,
            "comparison": "bitwise dtype + shape + C-order bytes; no numerical tolerance",
        },
        "metrics": metrics,
        "invalid_cases": targeted["invalid_cases"],
        "properties": tracker.results(),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--windows", type=int, default=2000)
    parser.add_argument("--output", type=Path, default=Path("TEST_RESULTS.json"))
    args = parser.parse_args()
    results = run(args.windows)
    args.output.write_text(json.dumps(results, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(
        f"PASS: {results['metrics']['random_windows']} windows, "
        f"{results['metrics']['actions_checked']} checked actions, "
        f"{results['metrics']['actions_enumerated']} enumerated actions"
    )


if __name__ == "__main__":
    main()

