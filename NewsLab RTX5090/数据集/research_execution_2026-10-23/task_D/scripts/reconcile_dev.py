#!/usr/bin/env python3
"""Reconcile a completed Task C dev conversion against its locked bound list."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import pickle
from collections import Counter
from pathlib import Path


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def tree_sizes(root: Path) -> dict:
    logical = allocated = files = directories = 0
    for path in [root, *root.rglob("*")]:
        stat = path.stat()
        allocated += stat.st_blocks * 512
        if path.is_file():
            files += 1
            logical += stat.st_size
        elif path.is_dir():
            directories += 1
    return {
        "logical_file_bytes": logical,
        "allocated_tree_bytes": allocated,
        "files": files,
        "directories": directories,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--selection", type=Path, required=True)
    parser.add_argument("--selection-sha256", required=True)
    parser.add_argument("--output-root", type=Path, required=True)
    parser.add_argument("--stderr-log", type=Path, required=True)
    parser.add_argument("--ledger-committed-bytes", type=int, required=True)
    parser.add_argument("--report", type=Path, required=True)
    args = parser.parse_args()

    selection_hash = sha256(args.selection)
    if selection_hash != args.selection_sha256.lower():
        raise RuntimeError("selection hash mismatch")
    payload = json.loads(args.selection.read_text(encoding="utf-8"))
    rows = payload["rows"]
    expected_files = {f"sd_nuplan_v1.1_{row['start_token']}.pkl" for row in rows}
    identities = [(row["recording_id"], int(row["actual_anchor_timestamp_us"])) for row in rows]
    tokens = [row["start_token"] for row in rows]

    scenarios = args.output_root / "scenarios"
    actual_files = {path.name for path in scenarios.glob("*.pkl")}
    summary_path = args.output_root / "dataset_summary.pkl"
    mapping_path = args.output_root / "dataset_mapping.pkl"
    manifest_path = args.output_root / "production_manifest.json"
    summary = pickle.loads(summary_path.read_bytes())
    mapping = pickle.loads(mapping_path.read_bytes())
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))

    summary_keys = set(summary)
    mapping_keys = set(mapping)
    list_inputs = manifest.get("list_inputs", [])
    input_hashes = [str(row.get("sha256", "")) for row in list_inputs]
    stderr_lines = args.stderr_log.read_text(encoding="utf-8", errors="replace").splitlines()
    stderr_counts = Counter(stderr_lines)
    fatal_lines = [line for line in stderr_lines if "Traceback" in line or "FATAL" in line]
    tree = tree_sizes(args.output_root)

    checks = {
        "locked_rows_2915": len(rows) == 2915,
        "identity_unique": len(set(identities)) == len(identities),
        "start_token_unique": len(set(tokens)) == len(tokens),
        "scenario_files_exact": actual_files == expected_files,
        "summary_keys_exact": summary_keys == expected_files,
        "mapping_keys_exact": mapping_keys == expected_files,
        "mapping_targets_scenarios": set(mapping.values()) == {"scenarios"},
        "manifest_identity_count": int(manifest.get("identity_count", -1)) == len(rows),
        "manifest_list_hash": args.selection_sha256.lower() in input_hashes,
        "ledger_not_below_current_tree": args.ledger_committed_bytes >= tree["allocated_tree_bytes"],
        "fatal_stderr_absent": not fatal_lines,
    }
    report = {
        "schema": "task-d-dev-final-reconciliation-v0.1",
        "status": "PASS" if all(checks.values()) else "FAIL",
        "selection": {
            "path": str(args.selection),
            "sha256": selection_hash,
            "rows": len(rows),
            "recordings": len({row["recording_id"] for row in rows}),
            "unique_identities": len(set(identities)),
            "unique_start_tokens": len(set(tokens)),
        },
        "outputs": {
            "root": str(args.output_root),
            "scenario_files": len(actual_files),
            "summary_rows": len(summary),
            "mapping_rows": len(mapping),
            "missing_files": sorted(expected_files - actual_files),
            "unexpected_files": sorted(actual_files - expected_files),
            "missing_summary": sorted(expected_files - summary_keys),
            "unexpected_summary": sorted(summary_keys - expected_files),
            "missing_mapping": sorted(expected_files - mapping_keys),
            "unexpected_mapping": sorted(mapping_keys - expected_files),
            "tree": tree,
            "hashes": {
                "dataset_summary.pkl": sha256(summary_path),
                "dataset_mapping.pkl": sha256(mapping_path),
                "production_manifest.json": sha256(manifest_path),
            },
        },
        "ledger": {
            "state": "COMMITTED",
            "committed_bytes": args.ledger_committed_bytes,
            "post_exit_tree_allocated_bytes": tree["allocated_tree_bytes"],
            "post_exit_cleanup_bytes": args.ledger_committed_bytes - tree["allocated_tree_bytes"],
        },
        "stderr": {
            "lines": len(stderr_lines),
            "distinct_lines": len(stderr_counts),
            "counts": [{"line": line, "count": count} for line, count in sorted(stderr_counts.items())],
            "fatal_lines": fatal_lines,
        },
        "checks": checks,
        "success_count": len(actual_files & expected_files),
        "failure_count": len(expected_files - actual_files),
        "duplicate_identity_count": len(identities) - len(set(identities)),
        "duplicate_start_token_count": len(tokens) - len(set(tokens)),
    }
    args.report.parent.mkdir(parents=True, exist_ok=True)
    temp = args.report.with_name("." + args.report.name + ".tmp")
    temp.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    os.replace(temp, args.report)
    print(json.dumps({
        "status": report["status"],
        "success": report["success_count"],
        "failures": report["failure_count"],
        "allocated": tree["allocated_tree_bytes"],
        "cleanup": report["ledger"]["post_exit_cleanup_bytes"],
        "report": str(args.report),
    }, sort_keys=True))
    return 0 if report["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
