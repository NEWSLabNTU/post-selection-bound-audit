"""One-attempt local lab entry, held until a site and an approval are separately bound."""
import argparse
import datetime as dt
import os
import pwd
import shutil
import socket
import subprocess
import sys
from pathlib import Path

from lab_common import approved_lock, confined, digest, exact_bytes, write_new


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("lab_root", type=Path)
    parser.add_argument("--lock-sha256", required=True)
    parser.add_argument("--approval-sha256", required=True)
    args = parser.parse_args()
    root = args.lab_root
    lock = approved_lock(root, args.lock_sha256, args.approval_sha256)
    site = lock["site"]
    who = (socket.gethostname(), pwd.getpwuid(os.geteuid()).pw_name)
    if who != (site["host"], site["account"]):
        raise ValueError("bound host/account mismatch")
    for namespace in ("pid", "mnt", "net"):
        if os.readlink(f"/proc/self/ns/{namespace}") != site["namespaces"][namespace]:
            raise ValueError(f"namespace {namespace} is not bound")
    if Path("/proc/self/cgroup").read_text(encoding="ascii") != site["cgroup_record"]:
        raise ValueError("cgroup does not match the binding")
    runtime = confined(root, "runtime")
    records = confined(root, "records")
    if not records.is_dir() or not runtime.is_dir():
        raise ValueError("lab record/runtime directories are missing")
    if shutil.disk_usage(runtime).free < 154294967296:
        raise ValueError("candidate start space condition is not met on runtime filesystem")
    if shutil.disk_usage(records).free < 268435456:
        raise ValueError("exit receipt space is not available")
    now = dt.datetime.now(dt.timezone.utc)
    begin = dt.datetime.fromisoformat(site["slot_start"])
    end = dt.datetime.fromisoformat(site["slot_end"])
    if begin.tzinfo is None or end.tzinfo is None or not begin <= now < end:
        raise ValueError("outside the approved time slot")
    run_limit = lock["run_limit_seconds"]
    if type(run_limit) is not int or not 0 < run_limit <= 2580 or (end - now).total_seconds() < run_limit + 120:
        raise ValueError("run and reserved exit time do not fit the approved slot")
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
    receipt = confined(root, "records/attempt_started.json", exists=False)
    write_new(receipt, {"attempt_id": lock["attempt_id"], "lock_sha256": args.lock_sha256,
                        "approval_sha256": args.approval_sha256, "sequence_sha256": command["sha256"],
                        "site": site["host"], "uid": os.geteuid(), "utc": now.isoformat()})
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
                                    stdin=subprocess.DEVNULL, stdout=out, stderr=err, timeout=run_limit, check=False)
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
