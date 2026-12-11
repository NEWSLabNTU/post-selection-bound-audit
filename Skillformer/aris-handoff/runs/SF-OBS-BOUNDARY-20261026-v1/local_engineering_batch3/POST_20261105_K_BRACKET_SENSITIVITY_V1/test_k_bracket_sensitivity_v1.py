"""Local synthetic tests for the bounded K bracket; no server or real arrays."""
import copy
import hashlib
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
TOOLS = ROOT / "aris-handoff" / "tools"
S2 = ROOT / "aris-handoff" / "implementation" / "s2_observations"
sys.path[:0] = [str(HERE), str(TOOLS), str(S2)]

import formal_k_bracket_v1 as bracket
import formal_k_select_v3 as select_v3
from test_k_fixtures_v2 import nested_rows


def canonical(value):
    return (json.dumps(value, sort_keys=True, separators=(",", ":")) + "\n").encode()


def check():
    return None


def parent_stream(parent, rows):
    yield parent, rows


def classified_stream(parent, rows, excluded):
    yield parent, [(row, row["record_id"] not in excluded) for row in rows]


def simple_functions():
    def normalizer(values):
        mean = values.mean(axis=0)
        scale = values.std(axis=0)
        scale[scale == 0] = 1.0
        return mean, scale
    return {"_fit_normalizer": normalizer}


def primary_equivalence_and_go():
    source = {
        "path": str((S2 / "interface_observations.py").resolve()),
        "sha256": select_v3.S2_SHA256,
    }
    functions = select_v3.feature_functions(source)
    d0_parent, a_parent = "synthetic_d0", "synthetic_a"
    d0_rows = nested_rows(d0_parent, 5)
    a_rows = nested_rows(a_parent, 2)
    excluded = {a_rows[-1]["record_id"]}
    proxy_rows = [row for row in a_rows if row["record_id"] not in excluded]
    original = select_v3.select_k(
        parent_stream(d0_parent, copy.deepcopy(d0_rows)),
        parent_stream(a_parent, copy.deepcopy(proxy_rows)),
        source, check, functions=functions)
    actual = bracket.select_k_with_bounded_bracket(
        parent_stream(d0_parent, copy.deepcopy(d0_rows)),
        classified_stream(a_parent, copy.deepcopy(a_rows), excluded),
        source, check, functions,
        missing_ego_pose_count=0,
        missing_report_sha256="a" * 64,
    )
    diagnostic = actual.pop("bounded_bracket_sensitivity")
    assert canonical(actual) == canonical(original)
    assert diagnostic["status"] == "K_BRACKET_SENSITIVITY_GO_REQUIRES_USER"
    assert diagnostic["all_E_M_N_selected_K_identical"] is True
    assert diagnostic["populations"] == {
        "registered_proxy_rows": len(proxy_rows),
        "complete_A_input_only_rows": len(a_rows),
        "proxy_is_subset": True,
    }
    assert diagnostic["actual_K_frozen"] is False
    assert diagnostic["GO_requires_explicit_user_K_freeze"] is True
    return diagnostic


def bounded_stop_and_near_threshold():
    # Sixteen separated, internally distinct D0 groups produce stable shared
    # k=16 centers.  Proxy has 29 rows per group; complete has 30.  Therefore
    # the registered branch cannot pass k=16 while the upper bound can.
    d0 = np.concatenate([
        np.array([[1000.0 * group + delta] for delta in (0.0, 0.1, 0.2)])
        for group in range(16)
    ])
    proxy = np.concatenate([
        np.full((29, 1), 1000.0 * group + 0.1) for group in range(16)
    ])
    complete = np.concatenate([
        np.full((30, 1), 1000.0 * group + 0.1) for group in range(16)
    ])
    values = {level: d0.copy() for level in select_v3.CANDIDATES}
    proxy_values = {level: proxy.copy() for level in select_v3.CANDIDATES}
    complete_values = {level: complete.copy() for level in select_v3.CANDIDATES}
    result = bracket._diagnostic(
        values, [f"d{i:03d}" for i in range(len(d0))],
        proxy_values, [f"a{i:04d}" for i in range(len(proxy))],
        complete_values, [f"a{i:04d}" for i in range(len(complete))],
        simple_functions(), check, 0, "b" * 64)
    assert result["status"] == "K_BRACKET_SENSITIVITY_STOP_REQUIRES_USER"
    assert result["first_divergent_or_invalid_level"] == "E"
    assert result["selected_K"]["registered_proxy"]["E"] != \
        result["selected_K"]["complete_input_only"]["E"]
    k16 = next(row for row in result["levels"]["E"]["candidate_near_threshold"]
               if row["K"] == 16)
    assert k16["near_threshold"]["registered_proxy"][
        "cells_by_offset_from_30"]["-1"] == 16
    assert k16["near_threshold"]["complete_input_only"][
        "cells_by_offset_from_30"]["0"] == 16
    assert result["actual_K_frozen"] is False
    return result


def missing_pose_stop():
    d0 = np.arange(48, dtype=float).reshape(-1, 1)
    a = np.repeat(np.arange(16, dtype=float), 30).reshape(-1, 1)
    values = {level: d0.copy() for level in select_v3.CANDIDATES}
    a_values = {level: a.copy() for level in select_v3.CANDIDATES}
    result = bracket._diagnostic(
        values, [f"d{i}" for i in range(len(d0))],
        a_values, [f"a{i}" for i in range(len(a))],
        a_values, [f"a{i}" for i in range(len(a))],
        simple_functions(), check, 1, "c" * 64)
    assert result["status"] == "K_BRACKET_SENSITIVITY_STOP_REQUIRES_USER"
    assert result["missing_ego_pose"]["clear"] is False
    assert result["actual_K_frozen"] is False
    return result


def valid_minimum_invalid_larger_candidates():
    d0 = np.arange(5, dtype=float).reshape(-1, 1)
    a = np.repeat(np.arange(4, dtype=float), 30).reshape(-1, 1)
    values = {level: d0.copy() for level in select_v3.CANDIDATES}
    a_values = {level: a.copy() for level in select_v3.CANDIDATES}
    result = bracket._diagnostic(
        values, [f"d{i}" for i in range(len(d0))],
        a_values, [f"a{i}" for i in range(len(a))],
        a_values, [f"a{i}" for i in range(len(a))],
        simple_functions(), check, 0, "d" * 64)
    candidates = result["levels"]["E"]["candidate_near_threshold"]
    k4 = next(row for row in candidates if row["K"] == 4)
    k6 = next(row for row in candidates if row["K"] == 6)
    assert k4["near_threshold"]["registered_proxy"]["available"] is True
    for population in ("registered_proxy", "complete_input_only"):
        audit = k6["near_threshold"][population]
        assert audit == {
            "available": False,
            "reason": "D0_CANDIDATE_INVALID",
            "planned_cells": 6,
            "computed_cells": 0,
            "cells_ge_30": None,
            "cells_lt_30": None,
            "cells_within_3_of_30": None,
            "cells_by_offset_from_30": None,
            "minimum": None,
            "maximum": None,
            "counts": None,
        }
    return result


def minimum_candidate_invalid_stop():
    d0 = np.arange(4, dtype=float).reshape(-1, 1)
    a = np.repeat(np.arange(4, dtype=float), 30).reshape(-1, 1)
    values = {level: d0.copy() for level in select_v3.CANDIDATES}
    a_values = {level: a.copy() for level in select_v3.CANDIDATES}
    diagnostic = bracket._diagnostic(
        values, [f"d{i}" for i in range(len(d0))],
        a_values, [f"a{i}" for i in range(len(a))],
        a_values, [f"a{i}" for i in range(len(a))],
        simple_functions(), check, 0, "e" * 64)
    assert diagnostic["status"] == "K_BRACKET_SENSITIVITY_STOP_REQUIRES_USER"
    assert diagnostic["first_divergent_or_invalid_level"] == "E"
    k4 = diagnostic["levels"]["E"]["candidate_near_threshold"][0]
    assert k4["near_threshold"]["registered_proxy"]["available"] is False
    primary = bracket._selection_from_precomputed(
        values, [f"d{i}" for i in range(len(d0))],
        a_values, [f"a{i}" for i in range(len(a))],
        simple_functions(), check)
    assert primary["status"] == "BLOCKED_MINIMUM_CANDIDATE_INVALID"
    assert primary["actual_K_frozen"] is False
    assert primary["all_parents_stable_claimed"] is False
    assert primary["representative_seed"] == 0
    return diagnostic


def main():
    go = primary_equivalence_and_go()
    stop = bounded_stop_and_near_threshold()
    missing = missing_pose_stop()
    invalid_larger = valid_minimum_invalid_larger_candidates()
    invalid_minimum = minimum_candidate_invalid_stop()
    result = {
        "schema": "skillformer_k_bracket_local_test_v1",
        "status": "PASS_LOCAL_SYNTHETIC_ONLY",
        "registered_primary_byte_equivalent_to_v3": True,
        "go_case": go["status"],
        "divergence_case": stop["status"],
        "missing_pose_case": missing["status"],
        "valid_minimum_invalid_larger_case": invalid_larger["status"],
        "minimum_candidate_invalid_case": invalid_minimum["status"],
        "actual_K_frozen": False,
        "server_connected": False,
        "real_policy_modified": False,
        "test_file_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    }
    evidence = HERE / "test-evidence"
    evidence.mkdir(exist_ok=True)
    (evidence / "TEST_RESULT_V1.json").write_bytes(canonical(result))
    print(json.dumps(result, sort_keys=True))


if __name__ == "__main__":
    main()
