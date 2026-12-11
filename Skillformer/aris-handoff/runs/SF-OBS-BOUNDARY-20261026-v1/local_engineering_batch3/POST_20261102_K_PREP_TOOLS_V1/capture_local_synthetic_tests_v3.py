"""Capture the final WSL shell chains with exact source hashes (attempt 3)."""
from __future__ import annotations

import hashlib
import json
import subprocess
import sys
import time
from pathlib import Path


def canonical(value):
    return json.dumps(value, ensure_ascii=True, sort_keys=True, allow_nan=False,
                      separators=(",", ":")).encode("utf-8")


def sha(data):
    return hashlib.sha256(data).hexdigest()


def main(argv=None):
    args = sys.argv if argv is None else argv
    if len(args) != 2:
        print("usage: capture_local_synthetic_tests_v3.py REPO_ROOT", file=sys.stderr)
        return 64
    repo = Path(args[1]).resolve()
    package = (repo / "aris-handoff" / "runs" /
               "SF-OBS-BOUNDARY-20261026-v1" / "local_engineering_batch3" /
               "POST_20261102_K_PREP_TOOLS_V1")
    output = package / "LOCAL_SYNTHETIC_TEST_ATTEMPT3"
    if output.exists():
        raise ValueError("evidence directory already exists")
    policy_path = repo / "aris-handoff" / "config" / "execution_policy.json"
    policy_data = policy_path.read_bytes()
    policy = json.loads(policy_data)
    if policy.get("formal_test_unlock") is not False:
        raise ValueError("formal_test_unlock unexpectedly changed")
    if policy.get("local_engineering_batch1", {}).get("server_authorized") is not False:
        raise ValueError("server authorization unexpectedly open")
    source_hashes = {
        path.name: sha(path.read_bytes())
        for path in sorted(package.iterdir(), key=lambda item: item.name)
        if path.is_file() and path.suffix in {".py", ".sh"}
    }
    output.mkdir()
    repo_wsl = "/mnt/d/Codex/Skillformer"
    scripts = ["run_synthetic_positive_v1.sh",
               "run_synthetic_fault_injection_v1.sh"]
    results = []
    for script in scripts:
        command = ["wsl.exe", "-e", "bash", "-lc",
                   "cd %s && bash %s/%s %s" % (
                       repo_wsl,
                       "aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/"
                       "local_engineering_batch3/POST_20261102_K_PREP_TOOLS_V1",
                       script, repo_wsl)]
        started = time.monotonic()
        completed = subprocess.run(command, stdout=subprocess.PIPE,
                                   stderr=subprocess.PIPE, timeout=120,
                                   check=False)
        elapsed = time.monotonic() - started
        stem = script.removesuffix(".sh")
        stdout_path = output / (stem + ".stdout.bin")
        stderr_path = output / (stem + ".stderr.bin")
        exit_path = output / (stem + ".exit_code.txt")
        stdout_path.write_bytes(completed.stdout)
        stderr_path.write_bytes(completed.stderr)
        exit_path.write_bytes((str(completed.returncode) + "\n").encode("ascii"))
        results.append({
            "script": script, "command": command,
            "exit_code": completed.returncode,
            "elapsed_seconds": round(elapsed, 6),
            "stdout_sha256": sha(completed.stdout),
            "stderr_sha256": sha(completed.stderr),
            "exit_code_sha256": sha(exit_path.read_bytes()),
        })
    summary = {
        "schema": "skillformer_k_prep_local_synthetic_test_evidence_v3",
        "contract_id": "SF-OBS-BOUNDARY-20261026-v1",
        "status": ("PASS" if all(row["exit_code"] == 0 for row in results)
                   else "FAIL"),
        "execution_policy_sha256": sha(policy_data),
        "formal_test_unlock_observed": False,
        "server_authorized_observed": False,
        "real_or_mini_data_read": False,
        "existing_numeric_arrays_read": False,
        "existing_exclusion_files_read": False,
        "database_inputs": "synthetic temporary SQLite only",
        "gpu_used": False,
        "network_or_server_connection": False,
        "supersedes_attempts_1_and_2_for_final_code": True,
        "earlier_attempts_preserved": True,
        "package_source_sha256": source_hashes,
        "results": results,
    }
    summary_data = canonical(summary)
    (output / "summary.json").write_bytes(summary_data)
    print(sha(summary_data))
    return 0 if summary["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
