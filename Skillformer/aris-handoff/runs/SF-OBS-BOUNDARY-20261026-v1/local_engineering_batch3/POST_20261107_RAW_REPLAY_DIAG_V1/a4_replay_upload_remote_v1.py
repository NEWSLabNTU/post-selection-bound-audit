"""One upload and fixed-source snapshot attestation within the same SSH action."""
import hashlib
import math
import os
import stat
import sys
import time

from a4_action_remote_v7 import FAILURE, RESULT_SCHEMA, own_root, package, write_files
from a4_action_wire_v3 import canonical, instant, now, require, timeouts
from raw_replay_scope_v2 import SNAPSHOT, SNAPSHOT_CAP, validate_snapshot


def snapshot_evidence(path, deadline):
    require(path == SNAPSHOT, "snapshot scope differs")
    fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
    try:
        before = os.fstat(fd)
        require(stat.S_ISREG(before.st_mode) and 0 < before.st_size <= SNAPSHOT_CAP, "snapshot stat differs")
        hasher = hashlib.sha256()
        count = 0
        with os.fdopen(fd, "rb", closefd=False) as stream:
            while True:
                require(time.monotonic() < deadline, "snapshot hash deadline exceeded")
                chunk = stream.read(min(1 << 20, before.st_size - count + 1))
                if not chunk:
                    break
                count += len(chunk)
                require(count <= before.st_size, "snapshot grew while hashing")
                hasher.update(chunk)
        after = os.fstat(fd)
        require(count == before.st_size == after.st_size and before.st_ino == after.st_ino
                and before.st_mtime_ns == after.st_mtime_ns and before.st_ctime_ns == after.st_ctime_ns
                and time.monotonic() < deadline, "snapshot changed or timed out during upload read")
        return validate_snapshot({"path": path, "size_bytes": count,
                                  "mtime_ns": before.st_mtime_ns, "sha256": hasher.hexdigest()})
    finally:
        os.close(fd)


def run(config):
    started = now().isoformat()
    result = {"schema": RESULT_SCHEMA, "entry": config["entry"], "action": config["action"],
              "plan_sha256": config["plan_sha256"], "remote_root": config["remote_root"],
              "server_started_at": started, "server_finished_at": None, "child_started_at": None,
              "child_finished_at": None, "child_exit": None, "status": FAILURE, "error": None,
              "details": None, "verified_files": {}, "artifacts": {}, "task_stderr": None,
              "snapshot_evidence": None}
    try:
        require(config["action"] == "upload" and config["snapshot_source"] == SNAPSHOT, "upload snapshot scope differs")
        origin = float(os.environ["SF_A4_MONOTONIC_ORIGIN"])
        limits = timeouts(config["limits"])
        require(math.isfinite(origin) and origin <= time.monotonic() and config["timeouts"] == limits,
                "remote timeout anchor differs")
        cutoff = instant(config["cutoff"])
        require((cutoff - now()).total_seconds() > limits["remote_hard"],
                "server authorization remaining time insufficient")
        root = own_root(config["remote_root"])
        result["verified_files"] = write_files(root, package(config), config["files"])
        proof = snapshot_evidence(config["snapshot_source"], origin + limits["inner"])
        require(now() < cutoff, "server authorization expired")
        result.update(status="UPLOAD_VERIFIED", snapshot_evidence=proof)
    except (OSError, ValueError, KeyError, TypeError, RuntimeError) as exc:
        result["error"] = (str(exc) or type(exc).__name__)[:4096]
    result["server_finished_at"] = now().isoformat()
    wire = canonical(result)
    if len(wire) > config["limits"]["return_bytes"]:
        result.update(status=FAILURE, error="remote return exceeds byte cap", verified_files={}, snapshot_evidence=None)
        wire = canonical(result)
    require(len(wire) <= config["limits"]["return_bytes"], "return envelope itself exceeds cap")
    sys.stdout.buffer.write(wire)
    return 2 if result["status"] == FAILURE else 0
