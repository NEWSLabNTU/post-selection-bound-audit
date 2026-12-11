"""Candidate production boundary v6 for K with mandatory complete pre-K evidence and A filter.

This is a new version staged in POST_20261102_K_PREP_TOOLS_V1.  It does not
modify or initialize execution_policy.json.  A future exact ``input_only_K``
authorization must bind the request, controls, tool bytes, filter binding, and
pre-K reports before this boundary can open production execution.
"""
import json
import math
import time
from datetime import datetime, timezone
from pathlib import Path

from formal_data_boundary_v5 import (CONTRACT, canonical, digest, load_controls,
                                     read_verified, require,
                                     validate_frozen_roles, validate_tools)


K_FILES = (
    "formal_k_boundary_v6.py",
    "formal_k_filter_bridge_v4.py",
    "formal_k_run_v6.py",
)
K_DEPENDENCY_SHA256 = {
    "formal_k_math_v2.py": "536aa7a73304353f747dbd3778ef7825581f4cfae51d493ff344c9dc2f94f7e5",
    "formal_k_select_v3.py": "3eabee7c043f1101e11dfcaa9348b098ef98bb85a125657d9a3bae00c0cdd2fc",
}
DECISION_SHA256 = "2c73e9b6e9b0bf570d2081adf1585ed0f78b6c6349d99fa8458ff8cc4ec011ef"
S2_SHA256 = "e4ce627ce7e2708ef7e045f7aee7c4bc8508bb14d252dab209d1ea3e6d9489c5"
K_ITEM = "K_E_K_M_K_N_n_min_and_input_only_selection"
MISSING_SCHEMA = "skillformer_missing_ego_pose_count_report_v1"
COMPARE_SCHEMA = "skillformer_anchor_rule_comparison_report_v2"


def compact_canonical(value):
    """Canonical form used by the new standalone pre-K stdout tools."""
    return json.dumps(value, ensure_ascii=True, sort_keys=True, allow_nan=False,
                      separators=(",", ":")).encode("utf-8")


def check_budget(deadline, expires_at):
    require(time.monotonic() < deadline, "K time budget exceeded")
    require(datetime.now(timezone.utc) < datetime.fromisoformat(expires_at),
            "K authorization expired")


def read_k_controls(entries, extras):
    data, hashes = load_controls(entries)
    require(set(extras) == {"preregistration", "decision"},
            "two explicit K control files required")
    for key, entry in extras.items():
        data[key] = read_verified(*entry)
        hashes[key] = digest(data[key])
    return data, hashes


def _report(entry, schema, label):
    require(isinstance(entry, dict) and set(entry) == {"path", "sha256"},
            label + " entry fields differ")
    path = Path(entry["path"])
    require(path.is_absolute(), label + " path must be absolute")
    data = read_verified(path, entry["sha256"])
    payload = json.loads(data)
    require(compact_canonical(payload) == data,
            label + " is not canonical pre-K JSON")
    require(payload.get("schema") == schema
            and payload.get("contract_id") == CONTRACT,
            label + " schema/contract differs")
    return payload


def _pre_k_checks(request, frozen_roles):
    checks = request.get("pre_K_checks")
    require(isinstance(checks, dict) and set(checks) == {
        "missing_ego_pose", "missing_ego_pose_scope",
        "anchor_comparison", "anchor_difference_decision"
    }, "pre-K check fields differ")
    missing = _report(checks["missing_ego_pose"], MISSING_SCHEMA,
                      "missing-ego-pose report")
    require(missing.get("status") == "CLEAR"
            and missing.get("missing_count") == 0
            and missing.get("missing_rows") == []
            and missing.get("automatic_continue_authorized") is True,
            "missing ego_pose count is not zero/clear")
    scope = checks["missing_ego_pose_scope"]
    require(isinstance(scope, list) and scope
            and scope == sorted(scope, key=lambda row: (row["role"], row["parent_log"])),
            "missing-ego-pose approved scope differs")
    scope_keys = set()
    for item in scope:
        require(isinstance(item, dict)
                and set(item) == {"role", "parent_log", "shard_count"}
                and item["role"] in {"D0", "V0", "A"}
                and frozen_roles.get(item["parent_log"]) == item["role"]
                and type(item["shard_count"]) is int and item["shard_count"] > 0,
                "missing-ego-pose scope is outside frozen D0/V0/A")
        key = (item["role"], item["parent_log"])
        require(key not in scope_keys, "missing-ego-pose scope is duplicated")
        scope_keys.add(key)
    require(missing.get("scope") == scope
            and missing.get("parents_scanned") == len(scope),
            "missing-ego-pose report scope differs from approved scope")
    artifacts = request.get("data_artifacts", {})
    required_missing_scope = {
        (role, parent)
        for role in ("D0", "A")
        for parent in artifacts.get(role, {}).get("inputs", {}).get("parent_logs", [])
    }
    require(required_missing_scope and required_missing_scope <= scope_keys,
            "missing-ego-pose scope omits a K D0/A input parent")
    comparison = _report(checks["anchor_comparison"], COMPARE_SCHEMA,
                         "anchor comparison report")
    require(comparison.get("comparison_complete") is True
            and comparison.get("roles") == ["D0", "V0"],
            "D0/V0 anchor comparison is incomplete")
    expected_comparison_parents = {
        role: sorted(parent for parent, assigned in frozen_roles.items()
                     if assigned == role)
        for role in ("D0", "V0")
    }
    require(comparison.get("parents_by_role") == expected_comparison_parents,
            "anchor comparison does not cover all frozen D0/V0 parents")
    expected_row_keys = {
        (role, parent)
        for role, parents in expected_comparison_parents.items()
        for parent in parents
    }
    row_counts = comparison.get("parent_row_counts")
    require(isinstance(row_counts, list)
            and row_counts == sorted(
                row_counts, key=lambda row: (row.get("role"), row.get("parent_log"))),
            "anchor comparison parent row counts differ")
    observed_row_keys = set()
    proxy_total = 0
    full_total = 0
    for item in row_counts:
        require(isinstance(item, dict) and set(item) == {
                    "role", "parent_log", "lidar_proxy_rows", "full_time_rule_rows"
                }
                and type(item["lidar_proxy_rows"]) is int
                and item["lidar_proxy_rows"] > 0
                and type(item["full_time_rule_rows"]) is int
                and item["full_time_rule_rows"] > 0,
                "anchor comparison contains a zero-row parent")
        key = (item["role"], item["parent_log"])
        require(key not in observed_row_keys,
                "anchor comparison parent row count is duplicated")
        observed_row_keys.add(key)
        proxy_total += item["lidar_proxy_rows"]
        full_total += item["full_time_rule_rows"]
    require(observed_row_keys == expected_row_keys,
            "anchor comparison row counts omit a frozen D0/V0 parent")
    require(comparison.get("proxy_row_count") == proxy_total
            and comparison.get("full_row_count") == full_total,
            "anchor comparison row totals differ")
    count = comparison.get("difference_count")
    require(type(count) is int and count >= 0, "anchor comparison count differs")
    decision = checks["anchor_difference_decision"]
    if count == 0:
        require(decision == "NOT_NEEDED_ZERO_DIFFERENCES",
                "zero-difference decision marker differs")
    else:
        require(decision == "USER_APPROVED_CONTINUE_WITH_REPORTED_DIFFERENCES",
                "reported anchor differences need an explicit user decision")
    return {"missing_ego_pose": checks["missing_ego_pose"]["sha256"],
            "missing_ego_pose_scope": scope,
            "anchor_comparison": checks["anchor_comparison"]["sha256"],
            "anchor_difference_count": count,
            "anchor_difference_decision": decision}


def k_gate(data, hashes, output):
    roles = validate_frozen_roles(data, hashes)
    require(all(digest(data[key]) == hashes[key]
                for key in ("request", "preregistration", "decision")),
            "K controls changed")
    request, policy, prereg = (
        json.loads(data[key]) for key in ("request", "policy", "preregistration")
    )
    auth = policy.get("input_only_K", {})
    require(auth.get("authorized") is True
            and auth.get("purpose") == "D0_A_INPUT_ONLY_K"
            and auth.get("request_sha256") == hashes["request"],
            "exact K operation not approved")
    require(auth.get("control_sha256") == {
        key: hashes[key] for key in ("freeze", "parents", "contract")
    } and auth.get("preregistration_sha256") == hashes["preregistration"],
            "K controls not approved")
    require(hashes["decision"] == auth.get("decision_sha256") == DECISION_SHA256,
            "approved K interpretation differs")
    require(request.get("contract_id") == prereg.get("contract_id") == CONTRACT
            and request.get("allocation_id") == "run03",
            "K contract/allocation differs")
    require(isinstance(request.get("attempt_id"), str)
            and request["attempt_id"].strip(), "K attempt ID required")
    expiry = datetime.fromisoformat(auth.get("expires_at", ""))
    require(expiry.tzinfo is not None and datetime.now(timezone.utc) < expiry,
            "K approval expired")
    require(auth.get("roles") == ["D0", "A"], "K permits only D0/A inputs")
    validate_tools(request, auth)
    codes = request.get("K_code_sha256", {})
    require(set(codes) == set(K_FILES) and codes == auth.get("K_tool_sha256"),
            "K v6 tool approval missing")
    for name, expected in codes.items():
        read_verified(Path(__file__).resolve().parent / name, expected)
    dependency_entries = request.get("K_dependency_files")
    require(isinstance(dependency_entries, dict)
            and set(dependency_entries) == set(K_DEPENDENCY_SHA256),
            "K pinned dependency entries differ")
    require(auth.get("K_dependency_sha256") == K_DEPENDENCY_SHA256,
            "K dependency approval missing")
    dependency_paths = {}
    for name, expected in K_DEPENDENCY_SHA256.items():
        entry = dependency_entries[name]
        require(isinstance(entry, dict) and set(entry) == {"path", "sha256"}
                and entry["sha256"] == expected
                and Path(entry["path"]).is_absolute(),
                "K dependency entry differs: " + name)
        read_verified(entry["path"], expected)
        dependency_paths[name] = str(Path(entry["path"]).resolve())
    artifacts = request.get("data_artifacts", {})
    require(set(artifacts) == {"D0", "A"}, "K input roles differ")
    for role, parts in artifacts.items():
        require(set(parts) == {"inputs"}, "K request must have no target artifact")
        item = parts["inputs"]
        parents = item.get("parent_logs", [])
        require(parents and parents == sorted(set(parents))
                and all(roles.get(parent) == role for parent in parents),
                "K input parent outside frozen role")
        require(Path(item["path"]).is_absolute(), "K input path must be absolute")
    binding = request.get("a_filter_binding")
    require(isinstance(binding, dict) and set(binding) == {"path", "sha256"}
            and Path(binding["path"]).is_absolute(),
            "A filter binding entry differs")
    read_verified(binding["path"], binding["sha256"])
    pre_k = _pre_k_checks(request, roles)
    source = request.get("feature_source", {})
    require(source.get("sha256") == S2_SHA256
            and Path(source.get("path", "")).is_absolute(),
            "reviewed S2 feature source required")
    feature_bytes = read_verified(source["path"], source["sha256"])
    rule = prereg["unresolved"][K_ITEM]["decision"]
    require(rule.get("candidates") == {
        "K_E": [4, 6, 8, 12, 16], "K_M": [2, 3, 4], "K_N": [2, 3]
    } and rule.get("n_min") == 30,
            "registered K candidates/n_min differ")
    limits = request.get("limits", {})
    require(limits == auth.get("limits")
            and type(limits.get("seconds")) in {int, float}
            and math.isfinite(limits["seconds"]) and limits["seconds"] > 0
            and type(limits.get("output_bytes")) is int
            and limits["output_bytes"] > 0,
            "K requires finite task time/storage limits")
    output = Path(output)
    require(output.is_absolute() and str(output) == request.get("output_dir")
            and not output.exists(), "K output is unapproved or already exists")
    return {"data": data, "hashes": hashes, "request": request,
            "auth": auth, "output": str(output), "feature_bytes": feature_bytes,
            "pre_K_checks": pre_k, "K_dependency_paths": dependency_paths}


