"""Dynamically exercise the real v6 k_gate with temporary synthetic controls."""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path


CONTRACT = "SF-OBS-BOUNDARY-20261026-v1"
DECISION_SHA256 = "2c73e9b6e9b0bf570d2081adf1585ed0f78b6c6349d99fa8458ff8cc4ec011ef"
S2_SHA256 = "e4ce627ce7e2708ef7e045f7aee7c4bc8508bb14d252dab209d1ea3e6d9489c5"
K_ITEM = "K_E_K_M_K_N_n_min_and_input_only_selection"
PARENT_D0 = "2021.01.01.00.00.00_veh-1"
PARENT_V0 = "2021.01.02.00.00.00_veh-2"
PARENT_A = "2021.01.03.00.00.00_veh-3"
PARENT_B = "2021.01.04.00.00.00_veh-4"


def canonical(value):
    return json.dumps(value, ensure_ascii=True, sort_keys=True, allow_nan=False,
                      separators=(",", ":")).encode("utf-8")


def digest(data):
    return hashlib.sha256(data).hexdigest()


def write_bytes(path, data):
    path.write_bytes(data)
    return digest(data)


def write_json(path, value):
    return write_bytes(path, canonical(value))


def file_entry(path):
    return {"path": str(path.resolve()), "sha256": digest(path.read_bytes())}


def pre_k_reports(case, case_root):
    missing_scope = [
        {"role": "A", "parent_log": PARENT_A, "shard_count": 1},
        {"role": "D0", "parent_log": PARENT_D0, "shard_count": 1},
    ]
    missing = {
        "schema": "skillformer_missing_ego_pose_count_report_v1",
        "contract_id": CONTRACT,
        "status": "CLEAR",
        "missing_count": 0,
        "missing_rows": [],
        "automatic_continue_authorized": True,
        "scope": missing_scope,
        "parents_scanned": len(missing_scope),
    }
    comparison = {
        "schema": "skillformer_anchor_rule_comparison_report_v2",
        "contract_id": CONTRACT,
        "comparison_complete": True,
        "roles": ["D0", "V0"],
        "parents_by_role": {"D0": [PARENT_D0], "V0": [PARENT_V0]},
        "parent_row_counts": [
            {"role": "D0", "parent_log": PARENT_D0,
             "lidar_proxy_rows": 1, "full_time_rule_rows": 1},
            {"role": "V0", "parent_log": PARENT_V0,
             "lidar_proxy_rows": 1, "full_time_rule_rows": 1},
        ],
        "proxy_row_count": 2,
        "full_row_count": 2,
        "difference_count": 0,
    }
    decision = "NOT_NEEDED_ZERO_DIFFERENCES"

    if case == "missing_nonzero":
        missing.update({
            "status": "FINDINGS_PRESENT",
            "missing_count": 1,
            "missing_rows": [{"synthetic_finding": 1}],
            "automatic_continue_authorized": False,
        })
    elif case == "scope_incomplete":
        missing_scope = [missing_scope[1]]
        missing["scope"] = missing_scope
        missing["parents_scanned"] = 1
    elif case == "comparison_zero_rows":
        comparison["parent_row_counts"][0]["lidar_proxy_rows"] = 0
        comparison["parent_row_counts"][0]["full_time_rule_rows"] = 0
        comparison["proxy_row_count"] = 1
        comparison["full_row_count"] = 1
    elif case == "comparison_missing_parent":
        comparison["parent_row_counts"] = [comparison["parent_row_counts"][0]]
        comparison["proxy_row_count"] = 1
        comparison["full_row_count"] = 1
    elif case == "difference_without_decision":
        comparison["difference_count"] = 1
    elif case not in {"positive", "mixed_A_input", "mixed_D0_input"}:
        raise ValueError("unknown k_gate case: " + case)

    missing_path = case_root / "missing_report.json"
    comparison_path = case_root / "anchor_comparison_report.json"
    write_json(missing_path, missing)
    write_json(comparison_path, comparison)
    return {
        "missing_ego_pose": file_entry(missing_path),
        "missing_ego_pose_scope": missing_scope,
        "anchor_comparison": file_entry(comparison_path),
        "anchor_difference_decision": decision,
    }


def build_case(case, case_root, repo, package, tools, boundary, data_boundary):
    case_root.mkdir(parents=True, exist_ok=False)

    contract_path = case_root / "research_contract.synthetic.md"
    contract_sha = write_bytes(contract_path, b"synthetic contract control\n")
    parents_path = case_root / "parents.csv"
    parents_bytes = ("recording_id,role,db_shards\n"
                     f"{PARENT_D0},D0,1\n"
                     f"{PARENT_V0},V0,1\n"
                     f"{PARENT_A},A,1\n"
                     f"{PARENT_B},B,1\n").encode("utf-8")
    parents_sha = write_bytes(parents_path, parents_bytes)
    freeze_path = case_root / "freeze.synthetic.json"
    freeze = {
        "protocol_id": CONTRACT,
        "allocation_id": "run03",
        "status": "FROZEN_BY_EXPLICIT_USER_DECISION",
        "scientific_contract": {"sha256": contract_sha},
        "source_files": [{"path": str(parents_path), "sha256": parents_sha}],
        "roles": {key: {"parent_logs": 1} for key in ("D0", "V0", "A", "B")},
    }
    freeze_sha = write_json(freeze_path, freeze)

    prereg_path = case_root / "preregistration.synthetic.json"
    prereg = {
        "contract_id": CONTRACT,
        "unresolved": {K_ITEM: {"decision": {
            "candidates": {"K_E": [4, 6, 8, 12, 16],
                           "K_M": [2, 3, 4], "K_N": [2, 3]},
            "n_min": 30,
        }}},
    }
    prereg_sha = write_json(prereg_path, prereg)

    decision_source = (repo / "aris-handoff" / "runs" /
                       "SF-OBS-BOUNDARY-20261026-v1" / "g1" /
                       "K_INTERPRETATION_USER_DECISION_20261029.json")
    decision_bytes = decision_source.read_bytes()
    if digest(decision_bytes) != DECISION_SHA256:
        raise ValueError("pinned K interpretation decision bytes differ")
    decision_path = case_root / "decision.pinned-copy.json"
    write_bytes(decision_path, decision_bytes)

    binding_path = case_root / "a_filter_binding.synthetic.json"
    write_json(binding_path, {"synthetic": True, "actual_K_run": False})
    pre_k = pre_k_reports(case, case_root)

    r03_hashes = {}
    for name in data_boundary.CODE_FILES:
        path = tools / name
        r03_hashes[name] = digest(path.read_bytes())
    k_hashes = {
        name: digest((package / name).read_bytes())
        for name in boundary.K_FILES
    }
    dependencies = {
        name: {"path": str((tools / name).resolve()),
               "sha256": expected}
        for name, expected in boundary.K_DEPENDENCY_SHA256.items()
    }
    for name, entry in dependencies.items():
        if digest(Path(entry["path"]).read_bytes()) != entry["sha256"]:
            raise ValueError("pinned K dependency bytes differ: " + name)

    d0_parents = [PARENT_B] if case == "mixed_D0_input" else [PARENT_D0]
    a_parents = [PARENT_V0] if case == "mixed_A_input" else [PARENT_A]
    output_path = (case_root / "k_output_must_not_exist").resolve()
    limits = {"seconds": 60, "output_bytes": 1 << 20}
    feature_path = (repo / "aris-handoff" / "implementation" /
                    "s2_observations" / "interface_observations.py").resolve()
    if digest(feature_path.read_bytes()) != S2_SHA256:
        raise ValueError("reviewed S2 feature bytes differ")
    request = {
        "contract_id": CONTRACT,
        "allocation_id": "run03",
        "attempt_id": "synthetic-k-gate-" + case,
        "code_sha256": r03_hashes,
        "K_code_sha256": k_hashes,
        "K_dependency_files": dependencies,
        "data_artifacts": {
            "D0": {"inputs": {"path": str((case_root / "D0.inputs").resolve()),
                              "sha256": "d" * 64,
                              "parent_logs": d0_parents}},
            "A": {"inputs": {"path": str((case_root / "A.inputs").resolve()),
                             "sha256": "a" * 64,
                             "parent_logs": a_parents}},
        },
        "a_filter_binding": file_entry(binding_path),
        "pre_K_checks": pre_k,
        "feature_source": {"path": str(feature_path), "sha256": S2_SHA256},
        "limits": limits,
        "output_dir": str(output_path),
    }
    request_path = case_root / "request.synthetic.json"
    request_sha = write_json(request_path, request)

    policy = {
        "role_freeze": {"sha256": freeze_sha},
        "input_only_K": {
            "authorized": True,
            "purpose": "D0_A_INPUT_ONLY_K",
            "request_sha256": request_sha,
            "control_sha256": {
                "freeze": freeze_sha,
                "parents": parents_sha,
                "contract": contract_sha,
            },
            "preregistration_sha256": prereg_sha,
            "decision_sha256": DECISION_SHA256,
            "expires_at": "2099-01-01T00:00:00+00:00",
            "roles": ["D0", "A"],
            "tool_sha256": r03_hashes,
            "K_tool_sha256": k_hashes,
            "K_dependency_sha256": boundary.K_DEPENDENCY_SHA256,
            "limits": limits,
        },
    }
    policy_path = case_root / "execution_policy.synthetic.json"
    policy_sha = write_json(policy_path, policy)

    entries = {
        "policy": (policy_path, policy_sha),
        "freeze": (freeze_path, freeze_sha),
        "parents": (parents_path, parents_sha),
        "request": (request_path, request_sha),
        "contract": (contract_path, contract_sha),
    }
    extras = {
        "preregistration": (prereg_path, prereg_sha),
        "decision": (decision_path, DECISION_SHA256),
    }
    return entries, extras, output_path


def run(repo, package, temp_root):
    tools = (repo / "aris-handoff" / "tools").resolve()
    sys.path[:0] = [str(package), str(tools)]
    import formal_k_boundary_v6 as boundary
    import formal_data_boundary_v5 as data_boundary

    expectations = {
        "positive": None,
        "missing_nonzero": "missing ego_pose count is not zero/clear",
        "scope_incomplete": "missing-ego-pose scope omits a K D0/A input parent",
        "comparison_zero_rows": "anchor comparison contains a zero-row parent",
        "comparison_missing_parent": "anchor comparison row counts omit a frozen D0/V0 parent",
        "difference_without_decision": "reported anchor differences need an explicit user decision",
        "mixed_A_input": "K input parent outside frozen role",
        "mixed_D0_input": "K input parent outside frozen role",
    }
    results = []
    for case, expected_error in expectations.items():
        entries, extras, output = build_case(
            case, temp_root / case, repo, package, tools, boundary, data_boundary)
        try:
            data, hashes = boundary.read_k_controls(entries, extras)
            scope = boundary.k_gate(data, hashes, output)
        except data_boundary.BoundaryError as exc:
            if expected_error is None:
                raise
            if expected_error not in str(exc):
                raise ValueError("unexpected k_gate failure for %s: %s" % (case, exc))
            results.append({"case": case, "expected": "REJECT", "observed": "REJECT"})
        else:
            if expected_error is not None:
                raise ValueError("k_gate unexpectedly accepted: " + case)
            if scope["output"] != str(output) or output.exists():
                raise ValueError("positive k_gate output boundary differs")
            results.append({"case": case, "expected": "PASS", "observed": "PASS"})
    return canonical({
        "schema": "skillformer_k_gate_v6_dynamic_test_v1",
        "contract_id": CONTRACT,
        "status": "PASS",
        "real_k_gate_called": True,
        "synthetic_policy_and_controls_in_temp": True,
        "real_execution_policy_read": False,
        "real_execution_policy_modified": False,
        "actual_K_run": False,
        "cases": results,
    })


def parser():
    result = argparse.ArgumentParser(description=__doc__)
    result.add_argument("--repo-root", type=Path, required=True)
    result.add_argument("--package-root", type=Path, required=True)
    result.add_argument("--temp-root", type=Path, required=True)
    return result


def main(argv=None):
    args = parser().parse_args(argv)
    try:
        report = run(args.repo_root.resolve(), args.package_root.resolve(),
                     args.temp_root.resolve())
    except (KeyError, TypeError, ValueError, OSError, json.JSONDecodeError) as exc:
        print(str(exc), file=sys.stderr)
        return 2
    sys.stdout.buffer.write(report)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
