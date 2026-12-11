"""Capture bounded local B1-B4 test evidence without exposing timeline bodies."""
from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import time
from pathlib import Path


CONTRACT = "SF-OBS-BOUNDARY-20261026-v1"
SCRIPTS = (
    "run_blocking_fix_positive_v1.sh",
    "run_blocking_fix_fault_injection_v1.sh",
)
SOURCE_FILES = (
    "formal_k_filter_bridge_v4.py",
    "formal_exclusion_reason_counts_v2.py",
    "formal_anchor_rule_compare_v2.py",
    "formal_k_boundary_v6.py",
    "formal_k_run_v6.py",
    "action_anchor_rule_compare_v2.sh",
    "action_exclusion_reason_counts_v2.sh",
    "action_k_filter_synthetic_v2.sh",
    "blocking_fix_fixture_builder_v1.py",
    "test_real_timelines_prepare_binding_v1.py",
    "test_formal_k_gate_v6.py",
    "run_blocking_fix_positive_v1.sh",
    "run_blocking_fix_fault_injection_v1.sh",
    "capture_blocking_fix_tests_v1.py",
)
TIMELINES = tuple(
    "aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/preflight/"
    "timeline_full_run01_b%dof4/stdout.json" % index
    for index in range(1, 5)
)
ROLE_CONTROLS = (
    "aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/roles/"
    "ROLE_FREEZE_RECORD_RUN03_20261028_224554.json",
    "aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/roles/"
    "role_allocation_run03/parents.csv",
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
        stdout_path = output / (script + ".stdout.bin")
        stderr_path = output / (script + ".stderr.bin")
        stdout_path.write_bytes(completed.stdout)
        stderr_path.write_bytes(completed.stderr)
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
        "schema": "skillformer_k_prep_blocking_fix_test_evidence_v1",
        "contract_id": CONTRACT,
        "status": status,
        "results": results,
        "source_sha256": {name: path_sha(package / name) for name in SOURCE_FILES},
        "approved_timeline_sha256": {
            Path(relative).parent.name: path_sha(repo / relative)
            for relative in TIMELINES
        },
        "frozen_role_control_sha256": {
            Path(relative).name: path_sha(repo / relative)
            for relative in ROLE_CONTROLS
        },
        "timeline_content_emitted": False,
        "timeline_operation": "prepare_binding_only",
        "synthetic_policy_and_controls_in_temp": True,
        "real_execution_policy_sha256_before": policy_before,
        "real_execution_policy_sha256_after": policy_after,
        "real_execution_policy_modified": policy_before != policy_after,
        "server_connection": False,
        "database_map_mini_array_or_real_exclusion_read": False,
        "gpu_used": False,
        "actual_K_run": False,
        "A4_run": False,
        "training_run": False,
        "batch_guard_v1_deployed_or_tested": False,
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
