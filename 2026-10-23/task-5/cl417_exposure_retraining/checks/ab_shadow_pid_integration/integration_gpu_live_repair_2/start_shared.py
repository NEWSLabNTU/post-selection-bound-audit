"""One-attempt local lab entry, held until a site and an approval are separately bound."""
import argparse
import datetime as dt
import hashlib
import json
import os
import pwd
import shutil
import socket
import subprocess
import sys
import time
from pathlib import Path

COMMON_SHA = 'bfdb75c8f517bf6d371ec7c48d1753787e2b5af1c2b544d3c9bcb95ca39b594a'


def load_shared_common():
    """Load only the exact sibling bytes under isolated Python."""
    helper = Path(__file__).resolve().with_name("shared_common.py")
    if helper.resolve(strict=True) != helper or not helper.is_file():
        raise ValueError("canonical shared helper required")
    with helper.open("rb") as handle:
        raw = handle.read(16 * 1024 + 1)
    if hashlib.sha256(raw).hexdigest() != COMMON_SHA:
        raise ValueError("shared helper bytes differ")
    namespace = {"__file__": str(helper), "__name__": "_cl417_bound_shared_common"}
    exec(compile(raw, str(helper), "exec"), namespace)
    return namespace


def main():
    common = load_shared_common()
    approved_lock, confined, digest, exact_bytes, write_new = (
        common[key] for key in ("approved_lock", "confined", "digest", "exact_bytes", "write_new")
    )
    parser = argparse.ArgumentParser()
    parser.add_argument("lab_root", type=Path)
    parser.add_argument("--lock-sha256", required=True)
    parser.add_argument("--approval-sha256", required=True)
    args = parser.parse_args()
    root = args.lab_root
    lock = approved_lock(root, args.lock_sha256, args.approval_sha256)
    site = lock["site"]
    who = (socket.gethostname(), pwd.getpwuid(os.geteuid()).pw_name)
    if who != ("newslab-server-241", "thsxw") or who != (site["host"], site["account"]) or os.geteuid() != site["uid"]:
        raise ValueError("bound host/account mismatch")
    for namespace in ("pid", "mnt", "net"):
        if os.readlink(f"/proc/self/ns/{namespace}") != site["namespaces"][namespace]:
            raise ValueError(f"namespace {namespace} is not bound")
    if Path("/proc/self/cgroup").read_text(encoding="ascii") != site["cgroup_record"]:
        raise ValueError("cgroup does not match the binding")
    runtime = confined(root, "mx_shadow")
    records = confined(root, "records")
    if not records.is_dir() or not runtime.is_dir():
        raise ValueError("lab record/runtime directories are missing")
    if shutil.disk_usage(runtime).free < 154294967296:
        raise ValueError("candidate start space condition is not met on runtime filesystem")
    if shutil.disk_usage(records).free < 268435456:
        raise ValueError("exit receipt space is not available")
    now = dt.datetime.now(dt.timezone.utc)
    run_limit = lock["run_limit_seconds"]
    if type(run_limit) is not int or not 0 < run_limit <= 2580:
        raise ValueError("one-attempt action budget exceeds 43 minutes before exit reserve")
    command = lock["start_sequence"]
    if command["path"] != "control/shadow_sequence.sh":
        raise ValueError("only the bound same-node shadow sequence is accepted")
    script = confined(root, command["path"])
    if digest(exact_bytes(script, 16 * 1024 * 1024)) != command["sha256"]:
        raise ValueError("shadow sequence SHA mismatch")
    env = lock["execution_environment"]
    if not isinstance(env, dict) or not all(isinstance(k, str) and isinstance(v, str) for k, v in env.items()):
        raise ValueError("bound execution environment is incomplete")
    if env.get("HOME") != str(root) or env.get("PATH") != "/usr/bin:/bin":
        raise ValueError("execution environment is outside the lab shell contract")
    env = dict(env, CL417_SHADOW_ATTEMPT=lock["attempt_id"])
    pins = lock["bundle_file_sha256"]
    required = {"control/verify_deploy.py", "control/code_pins.json", "control/deploy_inputs.json",
                "control/watcher/watch_shared.py", "control/watcher/SCRIPT_SHA256.json",
                "control/watcher/scripts/00000000_04_00.0/" + lock["attempt_id"] + "/start_241.sh"}
    if set(pins) != required:
        raise ValueError("exact shadow input and executable identities are required")
    for relative, want in pins.items():
        if digest(exact_bytes(confined(root, relative), 16 * 1024 * 1024)) != want:
            raise ValueError(f"bundle pin mismatch: {relative}")
    relative_start = "00000000_04_00.0/" + lock["attempt_id"] + "/start_241.sh"
    table = json.loads(exact_bytes(confined(root, "control/watcher/SCRIPT_SHA256.json"), 1024 * 1024))
    if table != {relative_start: pins["control/watcher/scripts/" + relative_start]}:
        raise ValueError("watcher table must bind only the approved shadow start")
    env = dict(env, CL417_SHADOW_ROOT=str(root),
               CL417_SHADOW_DEPLOY_SHA256=pins["control/deploy_inputs.json"],
               CL417_SHADOW_CODE_PINS_SHA256=pins["control/code_pins.json"])
    started_ns = time.monotonic_ns()
    now = dt.datetime.now(dt.timezone.utc)
    receipt = confined(root, "records/attempt_started.json", exists=False)
    write_new(receipt, {"attempt_id": lock["attempt_id"], "lock_sha256": args.lock_sha256,
                        "approval_sha256": args.approval_sha256, "sequence_sha256": command["sha256"],
                        "site": site["host"], "uid": os.geteuid(), "utc": now.isoformat(),
                        "started_monotonic_ns": started_ns, "run_limit_seconds": run_limit, "exit_reserve_seconds": 120})
    directory_fd = os.open(records, os.O_RDONLY | os.O_DIRECTORY)
    try:
        os.fsync(directory_fd)
    finally:
        os.close(directory_fd)
    # From here this identity is consumed even if process creation or receipt writing fails.
    state = {"attempt_id": lock["attempt_id"], "disposition": "UNKNOWN", "wrapper_returncode": None}
    try:
        stdout = confined(root, "records/sequence.stdout", exists=False)
        stderr = confined(root, "records/sequence.stderr", exists=False)
        with stdout.open("xb") as out, stderr.open("xb") as err:
            result = subprocess.run(["/bin/bash", "--noprofile", "--norc", str(script)], cwd=root, env=env,
                                    stdin=subprocess.DEVNULL, stdout=out, stderr=err, timeout=max(0.001, run_limit - (time.monotonic_ns() - started_ns) / 1e9), check=False)
        state["wrapper_returncode"] = result.returncode
        state["disposition"] = "RECEIPT_ONLY_RECONCILIATION_REQUIRED"
    except (OSError, subprocess.TimeoutExpired) as exc:
        state["error_type"] = type(exc).__name__
    write_new(confined(root, "records/sequence_result.json", exists=False), state)
    return 0 if state["wrapper_returncode"] == 0 else 2


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (KeyError, OSError, TypeError, ValueError) as exc:
        sys.exit(f"STOP: {exc}")
