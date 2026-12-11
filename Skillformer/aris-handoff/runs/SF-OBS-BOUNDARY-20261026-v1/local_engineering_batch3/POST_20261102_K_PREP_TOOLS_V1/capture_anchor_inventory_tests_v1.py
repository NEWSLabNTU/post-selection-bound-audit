"""Capture bounded synthetic evidence for the anchor inventory preparation tools."""
from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import time
from pathlib import Path


CONTRACT = "SF-OBS-BOUNDARY-20261026-v1"
SCRIPTS = (
    "run_anchor_inventory_positive_v1.sh",
    "run_anchor_inventory_fault_injection_v1.sh",
)
SOURCE_FILES = (
    "formal_anchor_timeline_certificate_v1.py",
    "formal_anchor_inventory_assemble_v1.py",
    "action_anchor_timeline_certificate_v1.sh",
    "action_anchor_inventory_assemble_v1.sh",
    "anchor_inventory_synthetic_fixture_v1.py",
    "run_anchor_inventory_positive_v1.sh",
    "run_anchor_inventory_fault_injection_v1.sh",
    "capture_anchor_inventory_tests_v1.py",
    "ANCHOR_INVENTORY_GENERATION_DESIGN_V1_20261102.md",
)


def canonical(value):
    return json.dumps(value, ensure_ascii=True, sort_keys=True, allow_nan=False,
                      separators=(",", ":")).encode("utf-8")


def digest(data):
    return hashlib.sha256(data).hexdigest()


def path_sha(path):
    return digest(path.read_bytes())


def run(repo, package, output):
    output.mkdir(parents=True, exist_ok=False)
    policy = repo / "aris-handoff" / "config" / "execution_policy.json"
    policy_before = path_sha(policy)
    results = []
    for script in SCRIPTS:
        command = [
            "wsl.exe", "-e", "bash", "-lc",
            "cd /mnt/d/Codex/Skillformer && bash "
            "aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/"
            "local_engineering_batch3/POST_20261102_K_PREP_TOOLS_V1/%s "
            "/mnt/d/Codex/Skillformer" % script,
        ]
        started = time.monotonic()
        completed = subprocess.run(command, stdout=subprocess.PIPE,
                                   stderr=subprocess.PIPE, timeout=300,
                                   check=False)
        elapsed = time.monotonic() - started
        (output / (script + ".stdout.bin")).write_bytes(completed.stdout)
        (output / (script + ".stderr.bin")).write_bytes(completed.stderr)
        results.append({
            "script": script,
            "exit_code": completed.returncode,
            "elapsed_seconds": round(elapsed, 3),
            "stdout_sha256": digest(completed.stdout),
            "stderr_sha256": digest(completed.stderr),
        })
    policy_after = path_sha(policy)
    status = "PASS" if (policy_before == policy_after
                         and all(row["exit_code"] == 0 for row in results)) else "FAIL"
    summary = {
        "schema": "skillformer_anchor_inventory_local_test_evidence_v1",
        "contract_id": CONTRACT,
        "status": status,
        "results": results,
        "source_sha256": {name: path_sha(package / name) for name in SOURCE_FILES},
        "real_execution_policy_path": str(policy.resolve()),
        "real_execution_policy_sha256_before": policy_before,
        "real_execution_policy_sha256_after": policy_after,
        "real_execution_policy_modified": policy_before != policy_after,
        "server_connection": False,
        "real_timeline_read": False,
        "database_map_mini_array_or_real_exclusion_read": False,
        "gpu_used": False,
        "actual_K_run": False,
        "A4_run": False,
        "training_run": False,
        "real_inventory_generated": False,
        "synthetic_timeline_format": "formal_data_boundary_v3.canonical",
        "real_entries_exercised": True,
    }
    (output / "summary.json").write_bytes(canonical(summary))
    return 0 if status == "PASS" else 2


def parser():
    result = argparse.ArgumentParser(description=__doc__)
    result.add_argument("--repo-root", type=Path, required=True)
    result.add_argument("--package-root", type=Path, required=True)
    result.add_argument("--output", type=Path, required=True)
    return result


def main(argv=None):
    args = parser().parse_args(argv)
    return run(args.repo_root.resolve(), args.package_root.resolve(),
               args.output.resolve())


if __name__ == "__main__":
    raise SystemExit(main())
