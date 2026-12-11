#!/usr/bin/env python3
"""Build a compact, fail-closed certificate over the large read2 review inputs."""

from __future__ import annotations

import hashlib
import json
import sys
from collections import Counter
from pathlib import Path


EXPECTED = {
    "frozen_scope": (
        "aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/"
        "POST_20261104_READ2_CATALOG_REFRESH_V2/SOURCE_SNAPSHOTS_V2/frozen_scope.json",
        "4ac7aea344a386de37d7df8e1b1a51c960b79b4944f94e7daa271e54d58dffe2",
    ),
    "D0_ledger": (
        "aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/"
        "SCALEOUT_BATCHES_20261031/ledgers/D0/ledger_revision_000348.json",
        "0ee4375a2c558d342661c51d4eed5304ae8c4798f16e90a374cfd184eecddfe2",
    ),
    "V0_ledger": (
        "aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/"
        "SCALEOUT_BATCHES_20261031/ledgers/V0/ledger_revision_000270.json",
        "2d33fd551af6c1306ad17cbb42a5e4461807dd3a9e2445783889ced244adb95e",
    ),
    "A_ledger": (
        "aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/"
        "SCALEOUT_BATCHES_20261031/ledgers/A/ledger_revision_000090.json",
        "3794ba2f2f69a63cfabe7d5270467c9fea6b7ebdea74694fdc721fd889e46d58",
    ),
    "catalog": (
        "aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/"
        "POST_20261105_READ2_CATALOG_FINAL_V3/REAL_COMPLETE_CATALOG_V3_ATTEMPT2/"
        "READ2_COMPLETE_CATALOG_V3.json",
        "4a3c9b2dc80f0509cb0e3ea9352681529502cd4644e6393d101b083e22029154",
    ),
    "receipt_certificate": (
        "aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/"
        "POST_20261105_READ2_CATALOG_FINAL_V3/RECEIPT_VERIFICATION_CERTIFICATE_V1.json",
        "a98582d3871d8055fef87697285c389908ab130d7546817916512eed447f5715",
    ),
    "worker_spec": (
        "aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/"
        "POST_20261105_READ2_CATALOG_FINAL_V3/READ2_FULL_BUNDLE_CANDIDATE_V3_ATTEMPT2/"
        "worker_spec.json",
        "d81c97e311d600d194ac31627a0c621e7168c6e177d43ac92a0f6e9ec2007620",
    ),
    "upload_plan": (
        "aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/"
        "POST_20261105_READ2_CATALOG_FINAL_V3/READ2_FULL_BUNDLE_CANDIDATE_V3_ATTEMPT2/"
        "upload_plan.json",
        "aa317124077f87ca9d4ac9d1277ba557ee0783170e8b067ea50dd945c7729ecb",
    ),
    "read_plan": (
        "aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/"
        "POST_20261105_READ2_CATALOG_FINAL_V3/READ2_FULL_BUNDLE_CANDIDATE_V3_ATTEMPT2/"
        "read_plan.json",
        "1e5830debb4c22eeecaaf8de37d3851b2ffa362ea3d8df0923808ae99e3f5082",
    ),
}


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def canonical_sha(value: object) -> str:
    return sha256_bytes(
        json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")
    )


def load_fixed(repo_root: Path, name: str) -> tuple[Path, dict, dict]:
    rel, expected_sha = EXPECTED[name]
    path = repo_root / Path(rel)
    raw = path.read_bytes()
    observed = sha256_bytes(raw)
    if observed != expected_sha:
        raise RuntimeError(f"{name} SHA mismatch: {observed} != {expected_sha}")
    value = json.loads(raw.decode("utf-8"))
    if not isinstance(value, dict):
        raise RuntimeError(f"{name} is not a JSON object")
    return path, value, {"path": rel, "sha256": observed, "bytes": len(raw)}


def parent_pairs(rows: list[dict]) -> list[tuple[str, str]]:
    result = [(row["parent_log"], row["role"]) for row in rows]
    if len(result) != len(set(result)):
        raise RuntimeError("duplicate parent/role pair")
    if len({parent for parent, _ in result}) != len(result):
        raise RuntimeError("duplicate parent identity")
    return result


def main() -> int:
    if len(sys.argv) != 3:
        raise SystemExit("usage: build_compact_package_certificate_v1.py REPO_ROOT OUTPUT_JSON")
    repo_root = Path(sys.argv[1]).resolve()
    output = Path(sys.argv[2]).resolve()

    objects: dict[str, dict] = {}
    sources: dict[str, dict] = {}
    for name in EXPECTED:
        _, objects[name], sources[name] = load_fixed(repo_root, name)

    frozen = objects["frozen_scope"]
    catalog = objects["catalog"]
    receipt_cert = objects["receipt_certificate"]
    worker = objects["worker_spec"]
    upload = objects["upload_plan"]
    read = objects["read_plan"]

    frozen_pairs = parent_pairs(frozen["parents"])
    catalog_pairs = parent_pairs(catalog["parents"])
    worker_pairs = parent_pairs(worker["parents"])
    if frozen_pairs != catalog_pairs or catalog_pairs != worker_pairs:
        raise RuntimeError("frozen/catalog/worker parent sequence differs")
    role_counts = dict(sorted(Counter(role for _, role in catalog_pairs).items()))
    if role_counts != {"A": 45, "D0": 174, "V0": 133}:
        raise RuntimeError(f"unexpected role counts: {role_counts}")

    receipts = catalog["receipts"]
    receipt_pairs = parent_pairs(receipts)
    if receipt_pairs != catalog_pairs:
        raise RuntimeError("catalog receipt sequence differs from parent sequence")
    receipt_by_parent = {row["parent_log"]: row for row in receipts}

    rows = receipt_cert["rows"]
    if parent_pairs(rows) != catalog_pairs:
        raise RuntimeError("receipt certificate sequence differs from catalog")
    for row in rows:
        catalog_row = receipt_by_parent[row["parent_log"]]
        if row["path"] != catalog_row["path"] or row["catalog_sha256"] != catalog_row["sha256"]:
            raise RuntimeError(f"receipt certificate binding mismatch: {row['parent_log']}")
        if row["observed_sha256"] != row["catalog_sha256"]:
            raise RuntimeError(f"receipt observed SHA mismatch: {row['parent_log']}")
        if row["status"] != "ENGINEERING_ACCEPTED" or row["numeric_arrays_read_by_receipt"] is not False:
            raise RuntimeError(f"receipt acceptance invariant failed: {row['parent_log']}")

    ledger_summaries: dict[str, dict] = {}
    ledger_union: list[tuple[str, str]] = []
    for role in ("A", "D0", "V0"):
        ledger = objects[f"{role}_ledger"]
        if ledger["role"] != role:
            raise RuntimeError(f"ledger role mismatch: {role}")
        entries = ledger["entries"]
        if any(entry["state"] != "ENGINEERING_ACCEPTED" for entry in entries):
            raise RuntimeError(f"non-accepted final ledger entry: {role}")
        if any(entry["active_attempt"] is not None for entry in entries):
            raise RuntimeError(f"active attempt in final ledger: {role}")
        for entry in entries:
            history = entry["attempt_history"]
            if not history or not history[-1].get("terminal_record"):
                raise RuntimeError(f"missing terminal record: {entry['parent_log']}")
            terminal = history[-1]["terminal_record"]
            receipt = receipt_by_parent[entry["parent_log"]]
            if terminal["path"] != receipt["path"] or terminal["sha256"] != receipt["sha256"]:
                raise RuntimeError(f"ledger terminal record differs from catalog: {entry['parent_log']}")
            ledger_union.append((entry["parent_log"], role))
        ledger_summaries[role] = {
            "revision": ledger["revision"],
            "entries": len(entries),
            "state_counts": dict(sorted(Counter(e["state"] for e in entries).items())),
            "active_attempt_count": sum(e["active_attempt"] is not None for e in entries),
            "terminal_bindings_match_catalog": True,
        }
    if sorted(ledger_union) != sorted(catalog_pairs):
        raise RuntimeError("final ledger union differs from catalog parent set")

    if upload["uploads"] != read["uploads"]:
        raise RuntimeError("upload/read upload maps differ")
    plan_differences = {key for key in set(upload) | set(read) if upload.get(key) != read.get(key)}
    if plan_differences != {"action", "entry"}:
        raise RuntimeError(f"unexpected upload/read plan differences: {sorted(plan_differences)}")
    if (upload["action"], upload["entry"], read["action"], read["entry"]) != (
        "upload", "k_read2_fv2u", "read", "k_read2_fv2r"
    ):
        raise RuntimeError("unexpected action/entry values")
    uploads = upload["uploads"]
    expected_receipt_keys = {
        f"receipt_{row['role']}_{row['parent_log']}.json": {
            "path": row["path"], "sha256": row["sha256"]
        }
        for row in receipts
    }
    for key, expected in expected_receipt_keys.items():
        if uploads.get(key) != expected:
            raise RuntimeError(f"receipt upload binding mismatch: {key}")
    non_receipt_keys = sorted(set(uploads) - set(expected_receipt_keys))
    if non_receipt_keys != [
        "formal_d1_identity_exclusion_adapter_v2.py",
        "formal_exclusion_reason_counts_v3.py",
        "formal_read2_worker_v1.py",
        "spec.json",
    ]:
        raise RuntimeError(f"unexpected non-receipt uploads: {non_receipt_keys}")
    if uploads["spec.json"] != {
        "path": str((repo_root / Path(EXPECTED["worker_spec"][0])).resolve()),
        "sha256": EXPECTED["worker_spec"][1],
    }:
        raise RuntimeError("spec.json upload does not bind the fixed worker spec")

    a_snapshot = upload["A_acceptance_snapshot"]
    a_snapshot_pairs = [(row["parent_log"], "A") for row in a_snapshot["parents"]]
    if a_snapshot_pairs != [pair for pair in catalog_pairs if pair[1] == "A"]:
        raise RuntimeError("A acceptance snapshot differs from catalog A parents")
    if any(row["status"] != "ENGINEERING_ACCEPTED" for row in a_snapshot["parents"]):
        raise RuntimeError("A acceptance snapshot contains a non-accepted parent")

    d1_action = worker["d1_action"]
    count_action = worker["count_action"]
    non_a_pairs = [pair for pair in catalog_pairs if pair[1] in {"D0", "V0"}]
    if parent_pairs(d1_action["parents"]) != non_a_pairs:
        raise RuntimeError("D1 action parents differ from catalog D0/V0 parents")
    if parent_pairs(count_action["parents"]) != catalog_pairs:
        raise RuntimeError("count action parents differ from full catalog")
    if len(d1_action["accepted_parent_receipts"]) != len(non_a_pairs):
        raise RuntimeError("D1 accepted receipt count differs from D0/V0 parent count")
    if len(count_action["receipts"]) != len(catalog_pairs):
        raise RuntimeError("count action receipt count differs from full catalog")

    certificate = {
        "schema": "skillformer_read2_compact_package_certificate_v1",
        "status": "LOCAL_DERIVED_EVIDENCE_NOT_EXECUTION_AUTHORIZATION",
        "server_connected": False,
        "numeric_arrays_read": False,
        "source_files": sources,
        "parent_scope": {
            "count": len(catalog_pairs),
            "role_counts": role_counts,
            "ordered_parent_role_sha256": canonical_sha(catalog["parents"]),
            "frozen_catalog_worker_exact_order_match": True,
            "final_ledger_union_exact_set_match": True,
            "duplicate_parent_count": 0,
        },
        "frozen_scope": {
            "schema": frozen["schema"],
            "contract_id": frozen["contract_id"],
            "roles": frozen["roles"],
            "d2_roles": frozen["d2_roles"],
            "db_file_count": len(frozen["db_files"]),
            "limits": frozen["limits"],
            "production_tool_sha256": frozen["production_tool_sha256"],
        },
        "final_ledgers": ledger_summaries,
        "catalog_and_receipts": {
            "catalog_schema": catalog["schema"],
            "parent_count": len(catalog["parents"]),
            "receipt_count": len(receipts),
            "receipt_certificate_schema": receipt_cert["schema"],
            "receipt_certificate_count": receipt_cert["receipt_count"],
            "receipt_certificate_role_counts": receipt_cert["counts"],
            "receipt_certificate_total_bytes": receipt_cert["receipt_total_bytes"],
            "all_receipt_observed_sha_match_catalog": True,
            "all_receipts_engineering_accepted": True,
            "all_receipts_numeric_arrays_read_false": True,
        },
        "worker_spec": {
            "schema": worker["schema"],
            "contract_id": worker["contract_id"],
            "mode": worker["mode"],
            "max_seconds": worker["max_seconds"],
            "parent_count": len(worker["parents"]),
            "module_sha256": worker["module_sha256"],
            "d1_action": {
                "schema": d1_action["schema"],
                "action_id": d1_action["action_id"],
                "contract_id": d1_action["contract_id"],
                "roles": d1_action["roles"],
                "limits": d1_action["limits"],
                "parent_count": len(d1_action["parents"]),
                "accepted_parent_receipt_count": len(d1_action["accepted_parent_receipts"]),
                "canonical_sha256": canonical_sha(d1_action),
                "parents_match_catalog_D0_V0": True,
            },
            "count_action": {
                "schema": count_action["schema"],
                "action_id": count_action["action_id"],
                "contract_id": count_action["contract_id"],
                "limits": count_action["limits"],
                "parent_count": len(count_action["parents"]),
                "receipt_count": len(count_action["receipts"]),
                "canonical_sha256": canonical_sha(count_action),
                "parents_match_full_catalog": True,
            },
        },
        "plans": {
            "upload_sha256": sources["upload_plan"]["sha256"],
            "read_sha256": sources["read_plan"]["sha256"],
            "only_differences": ["action", "entry"],
            "upload_count": len(uploads),
            "receipt_upload_count": len(expected_receipt_keys),
            "non_receipt_uploads": non_receipt_keys,
            "upload_maps_exact_match": True,
            "receipt_upload_bindings_match_catalog": True,
            "A_acceptance_snapshot_matches_catalog": True,
            "reader_seconds": upload["reader_seconds"],
            "remote_root": upload["remote_root"],
            "report_cap_bytes": upload["report_cap_bytes"],
            "wire_cap_bytes": upload["wire_cap_bytes"],
            "chain_sha256": upload["chain_sha256"],
            "local_inputs": upload["local_inputs"],
            "pipeline_dependencies": upload["pipeline_dependencies"],
        },
        "assertions": {
            "all_fixed_source_sha256_match": True,
            "all_scope_and_binding_checks_pass": True,
            "execution_authorized": False,
        },
    }
    output.parent.mkdir(parents=True, exist_ok=False)
    output.write_bytes((json.dumps(certificate, ensure_ascii=False, indent=2) + "\n").encode("utf-8"))
    print(json.dumps({"status": "PASS", "output": str(output), "sha256": sha256_bytes(output.read_bytes())}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
