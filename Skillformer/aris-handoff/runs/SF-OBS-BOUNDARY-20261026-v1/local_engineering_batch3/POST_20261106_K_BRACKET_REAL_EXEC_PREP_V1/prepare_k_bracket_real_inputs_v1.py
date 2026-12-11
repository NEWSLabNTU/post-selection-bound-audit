"""Prepare immutable local inputs for the reviewed real K bracket chain.

This script reads only saved local controls, metadata timelines, receipts, and
engineering evidence.  It never opens a numeric array, connects to a server,
or edits execution_policy.json.  The emitted bundle is deliberately not an
execution plan: an explicitly user-authorized K control policy and a fresh
clock record are still required before finalization.
"""
from __future__ import annotations

import ast
import base64
import csv
import gzip
import hashlib
import json
import shutil
from collections import Counter, defaultdict
from pathlib import Path, PurePosixPath


CONTRACT = "SF-OBS-BOUNDARY-20261026-v1"
REMOTE_WORK = PurePosixPath("/mnt/disk1/thsxw/skillformer_obs_boundary_v1")
REMOTE_ROOT = REMOTE_WORK / "k_bracket_real_v1_20261106"
OUTPUT = "STABLE_BUNDLE_V2"
REPORT_CAP = 128 << 20
WIRE_CAP = 180 << 20
READER_SECONDS = 21600
PACKAGE_CAP = 32 << 20
PER_FILE_CAP = 4 << 20
ENCODED_PACKAGE_CAP = 2 << 20


def require(ok, message):
    if not ok:
        raise ValueError(message)


def repo_root(path):
    for parent in (path, *path.parents):
        if (parent / "aris-handoff").is_dir() and (parent / ".aris").is_dir():
            return parent
    raise ValueError("repository root not found")


HERE = Path(__file__).resolve().parent
ROOT = repo_root(HERE)
HANDOFF = ROOT / "aris-handoff"
RUN = HANDOFF / "runs" / CONTRACT
LOCAL3 = RUN / "local_engineering_batch3"
TOOLS = HANDOFF / "tools"


def raw(path):
    path = Path(path)
    require(path.is_file() and not path.is_symlink(), "source file missing/symlink: " + str(path))
    return path.read_bytes()


def digest(data):
    return hashlib.sha256(data).hexdigest()


def sha(path):
    return digest(raw(path))


def canon(value, newline=True):
    data = json.dumps(value, sort_keys=True, ensure_ascii=True,
                      allow_nan=False, separators=(",", ":")).encode("utf-8")
    return data + (b"\n" if newline else b"")


def write_new(path, data):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "xb") as stream:
        stream.write(data)


def copy_new(source, target):
    data = raw(source)
    write_new(target, data)
    require(raw(target) == data, "copy differs: " + str(target))
    return digest(data)


def literal_assignment(path, name):
    tree = ast.parse(raw(path), filename=str(path))
    for node in tree.body:
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name) and target.id == name:
                    return ast.literal_eval(node.value)
    raise ValueError("assignment absent: " + name)


def relative_pin(path):
    path = Path(path)
    return {"path": str(path.resolve()), "sha256": sha(path)}


def remote_pin(name, file_sha):
    return {"path": str(REMOTE_ROOT / name), "sha256": file_sha}


def main():
    out = HERE / OUTPUT
    # A failed pre-write validation may leave only the two empty directories.
    # Reuse that empty shell, but never overwrite or mingle with any file.
    require(not out.exists() or not any(path.is_file() for path in out.rglob("*")),
            "stable output already contains files")
    files = out / "files"
    receipts_dir = files / "receipts"
    files.mkdir(parents=True, exist_ok=True)
    receipts_dir.mkdir(exist_ok=True)

    catalog_source = (LOCAL3 / "POST_20261105_READ2_CATALOG_FINAL_V3" /
                      "REAL_COMPLETE_CATALOG_V3_ATTEMPT2" /
                      "READ2_COMPLETE_CATALOG_V3.json")
    source_catalog = json.loads(raw(catalog_source))
    require(source_catalog.get("schema") == "skillformer_read2_receipt_catalog_v1",
            "complete catalog schema differs")
    require(len(source_catalog.get("parents", [])) == 352
            and len(source_catalog.get("receipts", [])) == 352,
            "complete catalog count differs")

    parents_csv = RUN / "roles" / "role_allocation_run03" / "parents.csv"
    frozen_rows = list(csv.DictReader(raw(parents_csv).decode("utf-8-sig").splitlines()))
    frozen = {row["recording_id"]: row["role"] for row in frozen_rows}
    require(len(frozen) == len(frozen_rows) == 443, "frozen parent table differs")
    require(
        {role: sum(row["role"] == role for row in frozen_rows)
         for role in ("D0", "V0", "A", "B")}
        == {"D0": 174, "V0": 133, "A": 45, "B": 91},
        "frozen parent role counts differ",
    )
    expected = {role: sorted(p for p, r in frozen.items() if r == role)
                for role in ("D0", "A")}
    require({role: len(items) for role, items in expected.items()}
            == {"D0": 174, "A": 45}, "D0/A frozen counts differ")

    receipt_index = {(row["role"], row["parent_log"]): row
                     for row in source_catalog["receipts"]}
    require(len(receipt_index) == 352, "complete catalog receipt identity duplicated")
    role_catalogs = {}
    records_by_role = Counter()
    input_bytes_by_role = Counter()
    copied_receipts = []
    for role in ("D0", "A"):
        entries = []
        for parent in expected[role]:
            entry = receipt_index.get((role, parent))
            require(entry is not None, "accepted receipt missing: " + role + "/" + parent)
            source = Path(entry["path"])
            data = raw(source)
            require(digest(data) == entry["sha256"], "accepted receipt SHA differs: " + parent)
            receipt = json.loads(data)
            require(receipt.get("schema") == "skillformer_parent_engineering_receipt_v2"
                    and receipt.get("contract_id") == CONTRACT
                    and receipt.get("role") == role
                    and receipt.get("parent_log") == parent
                    and receipt.get("status") == "ENGINEERING_ACCEPTED"
                    and receipt.get("numeric_arrays_read_by_receipt") is False,
                    "accepted receipt identity/status differs: " + parent)
            require(set(receipt.get("manifests", {})) >= {"inputs"},
                    "input manifest receipt pin missing: " + parent)
            records = receipt.get("records")
            require(type(records) is int and records > 0, "receipt record count differs: " + parent)
            records_by_role[role] += records
            for item in receipt.get("numeric_artifacts", []):
                path = str(item.get("path", ""))
                if "/inputs/" in path:
                    input_bytes_by_role[role] += int(item.get("size_bytes", 0))
            name = "receipt_" + role + "_" + parent + ".json"
            copy_new(source, receipts_dir / name)
            copied_receipts.append(name)
            entries.append({
                "parent_log": parent,
                "accepted_receipt": remote_pin(name, entry["sha256"]),
            })
        role_catalogs[role] = {
            "schema": "skillformer_k_role_catalog_v1",
            "contract_id": CONTRACT,
            "role": role,
            "parents": entries,
            "source_complete_catalog_sha256": sha(catalog_source),
        }
        write_new(files / (role + "_role_catalog.json"), canon(role_catalogs[role]))

    # Fixed metadata timelines: no DB or array is opened.
    timeline_names = []
    expected_timeline_shas = [
        "9188c1516e122c675e8316bce16dab208bba5ff6f16dc84da47bb2e5be108f67",
        "8d5e4dd6cd8fd506677ce42881b6f75751e9e55d23c18926c76cb5d771a85eba",
        "d79eda1069980a6ff8f0a2b9ffb8d70f8f421649cb23a94589e110bcb50ee5da",
        "b4ef3c41efb5e53b7ababc7bed5086c615fb9dda08871c826957f2a722daa4c8",
    ]
    for index, expected_sha in enumerate(expected_timeline_shas, 1):
        source = RUN / "preflight" / f"timeline_full_run01_b{index}of4" / "stdout.json"
        require(sha(source) == expected_sha, "timeline SHA differs")
        name = f"timeline_full_run01_b{index}of4.json"
        copy_new(source, files / name)
        timeline_names.append(name)

    matching_source = (LOCAL3 / "POST_20261101_K_A4_LOCAL_PREP" /
                       "A_LIDAR_FILTER_MATCHING_RULE_V3.md")
    matching_name = "A_LIDAR_FILTER_MATCHING_RULE_V3.md"
    matching_sha = copy_new(matching_source, files / matching_name)
    require(matching_sha == "507b27a5256a0436c0a4313717377edbb91ce79186a889aba9dce6d10944b4c3",
            "matching rule SHA differs")

    # Derive the compact, gate-specific zero-missing report from accepted full-read evidence.
    full_read_dir = (LOCAL3 / "POST_20261102_K_READ1_EXEC_PREP_V1" /
                     "FULL_V2_AUTHORIZED_20261103_ATTEMPT1")
    d4_source = full_read_dir / "D4_PARENT_COUNTS_V1.json"
    d4 = json.loads(raw(d4_source))
    d4_rows = d4.get("rows", [])
    require(len(d4_rows) == 352 and sum(row["missing_count"] for row in d4_rows) == 0
            and all(row["lidar_timestamps_us"] == [] for row in d4_rows),
            "accepted full-read missing-pose evidence is not zero/complete")
    full_spec_source = (LOCAL3 / "POST_20261102_K_READ1_EXEC_PREP_V1" /
                        "FULL_V2" / "full_v2_spec.json")
    full_spec = json.loads(raw(full_spec_source))
    shard_counts = Counter(row["parent_log"] for row in full_spec["db_files"])
    require(len(shard_counts) == 352 and sum(shard_counts.values()) == 3295,
            "full-read shard scope differs")
    d4_keys = {(row["role"], row["parent_log"]) for row in d4_rows}
    expected_scope_keys = {(row["role"], row["parent_log"])
                           for row in source_catalog["parents"]}
    require(d4_keys == expected_scope_keys, "missing-pose scope differs from complete catalog")
    scope = sorted(({"role": role, "parent_log": parent,
                     "shard_count": shard_counts[parent]}
                    for role, parent in d4_keys),
                   key=lambda row: (row["role"], row["parent_log"]))
    missing = {
        "schema": "skillformer_missing_ego_pose_count_report_v1",
        "contract_id": CONTRACT,
        "status": "CLEAR",
        "missing_count": 0,
        "missing_rows": [],
        "automatic_continue_authorized": True,
        "scope": scope,
        "parents_scanned": 352,
        "source_full_read1_spec_sha256": sha(full_spec_source),
        "source_d4_parent_counts_sha256": sha(d4_source),
        "source_engineering_acceptance_report_sha256": sha(
            full_read_dir / "FULL_READ1_EXECUTION_AND_ACCEPTANCE_REPORT_V1.md"),
    }
    missing_name = "missing_ego_pose_gate_report_v1.json"
    write_new(files / missing_name, canon(missing, newline=False))

    # Preserve the accepted full comparison but upload a compact gate projection.
    comparison_source = LOCAL3 / "KR2" / "k_read2_fv2br" / "ATTEMPT1" / "comparison.json"
    comparison = json.loads(raw(comparison_source))
    require(comparison.get("schema") == "skillformer_anchor_rule_comparison_report_v2"
            and comparison.get("contract_id") == CONTRACT
            and comparison.get("comparison_complete") is True
            and comparison.get("roles") == ["D0", "V0"]
            and comparison.get("difference_count") == 28770,
            "accepted anchor comparison differs")
    compact_comparison = {key: comparison[key] for key in (
        "schema", "contract_id", "comparison_complete", "roles",
        "parents_by_role", "parent_row_counts", "proxy_row_count",
        "full_row_count", "difference_count")}
    compact_comparison.update({
        "source_full_comparison_sha256": sha(comparison_source),
        "difference_details_omitted_from_gate_projection": True,
        "difference_decision": "USER_APPROVED_BOUNDED_BRACKET_PLAN_B",
    })
    comparison_name = "anchor_comparison_gate_projection_v1.json"
    write_new(files / comparison_name, canon(compact_comparison, newline=False))

    # Stage the exact reviewed worker/module closure.
    bracket = LOCAL3 / "POST_20261105_K_BRACKET_SENSITIVITY_V1"
    old_exec = LOCAL3 / "POST_20261103_K_SELECT_EXEC_PREP_V1"
    k_tools = LOCAL3 / "POST_20261102_K_PREP_TOOLS_V1"
    worker_source = bracket / "k_select_worker_v3.py"
    reviewed = literal_assignment(worker_source, "REVIEWED")
    source_map = {
        "k_select_worker_v3.py": worker_source,
        "formal_k_bracket_v1.py": bracket / "formal_k_bracket_v1.py",
        "k_select_input_stream_v1.py": old_exec / "k_select_input_stream_v1.py",
        "formal_k_boundary_v6.py": k_tools / "formal_k_boundary_v6.py",
        "formal_k_filter_bridge_v4.py": k_tools / "formal_k_filter_bridge_v4.py",
        "formal_k_run_v6.py": k_tools / "formal_k_run_v6.py",
        "interface_observations.py": (HANDOFF / "implementation" /
                                      "s2_observations" /
                                      "interface_observations.py"),
    }
    for name in reviewed:
        source_map.setdefault(name, TOOLS / name)
    for name, source in source_map.items():
        actual = copy_new(source, files / name)
        if name in reviewed:
            require(actual == reviewed[name], "reviewed module SHA differs: " + name)
    require(sha(files / "k_select_input_stream_v1.py") ==
            "19068b4c5e396f372e5df5989b7d113d082871a7b24ed58852d5cc242bbce4e0",
            "input stream SHA differs")

    feature_name = "interface_observations.py"
    require(sha(files / feature_name) ==
            "e4ce627ce7e2708ef7e045f7aee7c4bc8508bb14d252dab209d1ea3e6d9489c5",
            "feature source SHA differs")

    # Copy immutable controls.
    control_sources = {
        "research_contract.md": HANDOFF / "idea-stage" / "docs" / "research_contract.md",
        "role_freeze.json": RUN / "roles" / "ROLE_FREEZE_RECORD_RUN03_20261028_224554.json",
        "parents.csv": parents_csv,
        "preregistration.json": HANDOFF / "config" / "preregistration.json",
        "K_interpretation_decision.json": RUN / "g1" / "K_INTERPRETATION_USER_DECISION_20261029.json",
    }
    for name, source in control_sources.items():
        copy_new(source, files / name)
    require(sha(files / "K_interpretation_decision.json") ==
            "2c73e9b6e9b0bf570d2081adf1585ed0f78b6c6349d99fa8458ff8cc4ec011ef",
            "K interpretation decision SHA differs")

    a_catalog_sha = sha(files / "A_role_catalog.json")
    filter_sha = sha(files / "formal_a_lidar_filter_v4.py")
    binding = {
        "schema": "skillformer_k_a_lidar_filter_binding_v2",
        "contract_id": CONTRACT,
        "source_manifest_sha256": a_catalog_sha,
        "a_parent_logs": expected["A"],
        "filter_tool_sha256": filter_sha,
        "matching_rule_sha256": matching_sha,
        "timeline_payload_sha256": expected_timeline_shas,
        "formal_comparison_status": "NOT_PERFORMED_REQUIRES_SEPARATE_PRE_K_EVIDENCE",
    }
    binding_name = "A_filter_binding_v1.json"
    write_new(files / binding_name, canon(binding))

    code_sha = {name: sha(files / name) for name in (
        "formal_data_boundary_v5.py", "formal_data_store_v5.py",
        "formal_data_extract_v5.py", "formal_data_load_v5.py",
        "formal_data_boundary_v3.py", "formal_data_extract_v3.py",
        "formal_data_load_v3.py", "formal_nuplan_source_v3.py",
        "formal_nuplan_sql_v3.py", "formal_nuplan_processor_v3.py",
        "formal_data_supervisor_v3.py", "formal_time_grid_v3.py")}
    k_code = {name: sha(files / name) for name in (
        "formal_k_boundary_v6.py", "formal_k_filter_bridge_v4.py",
        "formal_k_run_v6.py")}
    request = {
        "schema": "skillformer_k_selection_request_v1",
        "contract_id": CONTRACT,
        "allocation_id": "run03",
        "attempt_id": "k_bracket_real_v1_20261106_attempt1",
        "code_sha256": code_sha,
        "K_code_sha256": k_code,
        "K_dependency_files": {
            name: remote_pin(name, sha(files / name))
            for name in ("formal_k_math_v2.py", "formal_k_select_v3.py")
        },
        "data_artifacts": {
            role: {"inputs": {
                **remote_pin(role + "_role_catalog.json",
                             sha(files / (role + "_role_catalog.json"))),
                "parent_logs": expected[role],
            }} for role in ("D0", "A")
        },
        "a_filter_binding": remote_pin(binding_name, sha(files / binding_name)),
        "pre_K_checks": {
            "missing_ego_pose": remote_pin(missing_name, sha(files / missing_name)),
            "missing_ego_pose_scope": scope,
            "anchor_comparison": remote_pin(comparison_name, sha(files / comparison_name)),
            "anchor_difference_decision":
                "USER_APPROVED_CONTINUE_WITH_REPORTED_DIFFERENCES",
        },
        "feature_source": remote_pin(feature_name, sha(files / feature_name)),
        "limits": {"seconds": READER_SECONDS, "output_bytes": REPORT_CAP},
        "output_dir": str(REMOTE_ROOT / "candidate"),
    }
    request_name = "K_control_request_v1.json"
    write_new(files / request_name, canon(request))

    stable_files = {}
    for path in sorted(files.rglob("*")):
        if path.is_file():
            # Remote upload uses flat basenames. Receipts are already unique.
            name = path.name
            require(name not in stable_files, "flat upload basename duplicated: " + name)
            data = raw(path)
            require(len(data) <= PER_FILE_CAP, "stable upload file exceeds 4 MiB: " + name)
            stable_files[name] = {"path": str(path.resolve()), "sha256": digest(data),
                                  "size_bytes": len(data)}

    require(sum(item["size_bytes"] for item in stable_files.values()) <= PACKAGE_CAP,
            "stable upload package exceeds 32 MiB")
    package = canon({name: base64.b64encode(raw(item["path"])).decode("ascii")
                     for name, item in stable_files.items()})
    packed = gzip.compress(package, mtime=0)
    encoded_size = len(base64.b64encode(packed))
    require(encoded_size <= ENCODED_PACKAGE_CAP,
            "stable upload package exceeds remote encoded cap")

    finalization = {
        "schema": "skillformer_k_bracket_real_finalization_inputs_v1",
        "status": "LOCAL_STABLE_INPUTS_READY_NOT_AUTHORIZED_NOT_EXECUTABLE",
        "contract_id": CONTRACT,
        "remote_root": str(REMOTE_ROOT),
        "upload_entry": "k_bracket_real_v1_upload",
        "read_entry": "k_bracket_real_v1_read",
        "reader_seconds": READER_SECONDS,
        "report_cap_bytes": REPORT_CAP,
        "wire_cap_bytes": WIRE_CAP,
        "max_records": sum(records_by_role.values()),
        "read_roles": ["D0", "A"],
        "A_future_read": False,
        "B_access": False,
        "controls_without_policy": {
            "contract": remote_pin("research_contract.md", sha(files / "research_contract.md")),
            "freeze": remote_pin("role_freeze.json", sha(files / "role_freeze.json")),
            "parents": remote_pin("parents.csv", sha(files / "parents.csv")),
            "request": remote_pin(request_name, sha(files / request_name)),
            "preregistration": remote_pin("preregistration.json", sha(files / "preregistration.json")),
            "decision": remote_pin("K_interpretation_decision.json",
                                   sha(files / "K_interpretation_decision.json")),
        },
        "a_timelines": [remote_pin(name, sha(files / name)) for name in timeline_names],
        "matching_rule": remote_pin(matching_name, matching_sha),
        "output_dir": str(REMOTE_ROOT / "candidate"),
        "stable_upload_files": stable_files,
        "module_sha256": {name: item["sha256"] for name, item in stable_files.items()
                           if name.endswith(".py")},
        "requires_before_finalization": [
            "explicit user authorization for the exact input_only_K control policy",
            "fresh <=24h server clock measurement",
            "cross-family limited review of the finalized spec/plans/request",
            "separate user approvals for upload and read actions",
        ],
    }
    write_new(out / "FINALIZATION_INPUTS_V1.json", canon(finalization))

    policy_template = {
        "schema": "skillformer_k_control_policy_authorization_template_v1",
        "status": "TEMPLATE_ONLY_NOT_AUTHORIZATION",
        "role_freeze": {"sha256": sha(files / "role_freeze.json")},
        "input_only_K_template": {
            "authorized": "MUST_BE_TRUE_ONLY_AFTER_EXPLICIT_USER_AUTHORIZATION",
            "purpose": "D0_A_INPUT_ONLY_K",
            "request_sha256": sha(files / request_name),
            "control_sha256": {
                "freeze": sha(files / "role_freeze.json"),
                "parents": sha(files / "parents.csv"),
                "contract": sha(files / "research_contract.md"),
            },
            "preregistration_sha256": sha(files / "preregistration.json"),
            "decision_sha256": sha(files / "K_interpretation_decision.json"),
            "roles": ["D0", "A"],
            "expires_at": "MUST_BE_BOUND_AFTER_USER_AUTHORIZATION",
            "K_tool_sha256": k_code,
            "K_dependency_sha256": {
                name: sha(files / name)
                for name in ("formal_k_math_v2.py", "formal_k_select_v3.py")
            },
            "limits": request["limits"],
            "tool_sha256": code_sha,
        },
    }
    write_new(out / "K_CONTROL_POLICY_AUTHORIZATION_TEMPLATE_V1.json",
              canon(policy_template))

    summary = {
        "schema": "skillformer_k_bracket_real_local_prep_summary_v1",
        "status": "PASS_LOCAL_STABLE_INPUTS_ONLY",
        "server_connected": False,
        "numeric_arrays_opened": False,
        "real_policy_modified": False,
        "K_computed": False,
        "K_frozen": False,
        "catalog_source_sha256": sha(catalog_source),
        "role_parent_counts": {role: len(expected[role]) for role in expected},
        "role_record_counts": dict(records_by_role),
        "role_input_array_bytes_from_receipts": dict(input_bytes_by_role),
        "total_records": sum(records_by_role.values()),
        "copied_receipts": len(copied_receipts),
        "stable_upload_file_count": len(stable_files),
        "stable_upload_raw_bytes": sum(item["size_bytes"] for item in stable_files.values()),
        "stable_upload_json_bytes": len(package),
        "stable_upload_gzip_bytes": len(packed),
        "stable_upload_base64_bytes": encoded_size,
        "stable_upload_caps": {
            "per_file_bytes": PER_FILE_CAP,
            "raw_package_bytes": PACKAGE_CAP,
            "encoded_package_bytes": ENCODED_PACKAGE_CAP,
        },
        "missing_ego_pose_count": 0,
        "anchor_difference_count": comparison["difference_count"],
        "reader_seconds_cap": READER_SECONDS,
        "report_cap_bytes": REPORT_CAP,
        "unmet_items": finalization["requires_before_finalization"],
    }
    write_new(out / "SUMMARY.json", canon(summary))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
