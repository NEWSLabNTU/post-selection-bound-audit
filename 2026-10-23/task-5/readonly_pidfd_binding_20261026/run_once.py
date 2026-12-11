import hashlib
import json
from pathlib import Path
import subprocess
import sys
import time


ROOT = Path(__file__).resolve().parent
TRANSPORT = Path(r"D:\Codex\2026-10-23\task-5\real_candidate_v0_3_retry1\TRANSPORT_ASCII.json")
REMOTE_PYTHON = "/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python"
HOST = "thsxw@10.4.42.243"
HOST_FINGERPRINT = "SHA256:byleXj0cb66aHD3OHjb/lQ181pSSKDxVNyxCYEQv2gc"


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def main():
    config = json.loads(TRANSPORT.read_text(encoding="utf-8"))
    if config.get("host") != HOST or config.get("host_fingerprint") != HOST_FINGERPRINT:
        raise RuntimeError("bound transport identity mismatch")
    probe_path = ROOT / "probe.py"
    payload = probe_path.read_bytes()
    argv = [
        "ssh",
        "-T",
        "-o", "BatchMode=yes",
        "-o", "StrictHostKeyChecking=yes",
        "-o", "HostKeyAlgorithms=ssh-ed25519",
        "-o", "ConnectTimeout=5",
        "-o", "ConnectionAttempts=1",
        "-o", "UserKnownHostsFile=" + config["known_hosts"],
        "-i", config["identity_file"],
        HOST,
        REMOTE_PYTHON + " -B -I -S -",
    ]
    started_ns = time.time_ns()
    started_monotonic = time.monotonic()
    timed_out = False
    try:
        completed = subprocess.run(argv, input=payload, capture_output=True, timeout=60, check=False)
        exit_code = completed.returncode
        stdout = completed.stdout
        stderr = completed.stderr
    except subprocess.TimeoutExpired as exc:
        timed_out = True
        exit_code = None
        stdout = exc.stdout or b""
        stderr = exc.stderr or b""
    finished_ns = time.time_ns()
    receipt = {
        "schema": "readonly-pidfd-binding-receipt-v1",
        "argv": argv,
        "remote_command": REMOTE_PYTHON + " -B -I -S -",
        "started_ns": started_ns,
        "finished_ns": finished_ns,
        "seconds": time.monotonic() - started_monotonic,
        "timed_out": timed_out,
        "exit_code": exit_code,
        "stdout_bytes": len(stdout),
        "stdout_sha256": sha256(stdout),
        "stderr_bytes": len(stderr),
        "stderr_sha256": sha256(stderr),
        "payload_bytes": len(payload),
        "payload_sha256": sha256(payload),
        "transport_config_path": str(TRANSPORT),
        "transport_config_sha256": sha256(TRANSPORT.read_bytes()),
        "connection_attempts": 1,
        "retry": False,
    }
    (ROOT / "stdout.json").write_bytes(stdout)
    (ROOT / "stderr.bin").write_bytes(stderr)
    (ROOT / "receipt.json").write_text(json.dumps(receipt, indent=2), encoding="utf-8")
    print(json.dumps(receipt, indent=2))
    return 124 if timed_out else (exit_code if exit_code is not None else 1)


if __name__ == "__main__":
    raise SystemExit(main())
