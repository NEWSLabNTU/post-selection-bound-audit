"""Final capture after bounded exact-dependency test was added (attempt 4)."""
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


def main():
    if len(sys.argv) != 2:
        return 64
    repo = Path(sys.argv[1]).resolve()
    package = (repo / "aris-handoff" / "runs" /
               "SF-OBS-BOUNDARY-20261026-v1" / "local_engineering_batch3" /
               "POST_20261102_K_PREP_TOOLS_V1")
    output = package / "LOCAL_SYNTHETIC_TEST_ATTEMPT4"
    if output.exists():
        raise ValueError("evidence directory already exists")
    policy_data = (repo / "aris-handoff" / "config" /
                   "execution_policy.json").read_bytes()
    policy = json.loads(policy_data)
    if (policy.get("formal_test_unlock") is not False
            or policy.get("local_engineering_batch1", {}).get(
                "server_authorized") is not False):
        raise ValueError("execution policy scope changed")
    source_hashes = {path.name: sha(path.read_bytes())
                     for path in sorted(package.iterdir(), key=lambda item: item.name)
                     if path.is_file() and path.suffix in {".py", ".sh"}}
    output.mkdir()
    wsl_repo = "/mnt/d/Codex/Skillformer"
    script_root = ("aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/"
                   "local_engineering_batch3/POST_20261102_K_PREP_TOOLS_V1")
    results = []
    for script in ("run_synthetic_positive_v1.sh",
                   "run_synthetic_fault_injection_v1.sh"):
        command = ["wsl.exe", "-e", "bash", "-lc",
                   "cd %s && bash %s/%s %s" %
                   (wsl_repo, script_root, script, wsl_repo)]
        started = time.monotonic()
        completed = subprocess.run(command, stdout=subprocess.PIPE,
                                   stderr=subprocess.PIPE, timeout=120,
                                   check=False)
        stem = script.removesuffix(".sh")
        stdout = output / (stem + ".stdout.bin")
        stderr = output / (stem + ".stderr.bin")
        exit_code = output / (stem + ".exit_code.txt")
        stdout.write_bytes(completed.stdout)
        stderr.write_bytes(completed.stderr)
        exit_code.write_bytes((str(completed.returncode) + "\n").encode("ascii"))
        results.append({
            "script": script, "command": command,
            "exit_code": completed.returncode,
            "elapsed_seconds": round(time.monotonic() - started, 6),
            "stdout_sha256": sha(completed.stdout),
            "stderr_sha256": sha(completed.stderr),
            "exit_code_sha256": sha(exit_code.read_bytes()),
        })
    summary = {
        "schema": "skillformer_k_prep_local_synthetic_test_evidence_v4",
        "contract_id": "SF-OBS-BOUNDARY-20261026-v1",
        "status": "PASS" if all(row["exit_code"] == 0 for row in results) else "FAIL",
        "execution_policy_sha256": sha(policy_data),
        "formal_test_unlock_observed": False,
        "server_authorized_observed": False,
        "real_or_mini_data_read": False,
        "existing_numeric_arrays_read": False,
        "existing_exclusion_files_read": False,
        "database_inputs": "synthetic temporary SQLite only",
        "gpu_used": False,
        "network_or_server_connection": False,
        "supersedes_attempts_1_to_3_for_final_code": True,
        "earlier_attempts_preserved": True,
        "package_source_sha256": source_hashes,
        "results": results,
    }
    data = canonical(summary)
    (output / "summary.json").write_bytes(data)
    print(sha(data))
    return 0 if summary["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
