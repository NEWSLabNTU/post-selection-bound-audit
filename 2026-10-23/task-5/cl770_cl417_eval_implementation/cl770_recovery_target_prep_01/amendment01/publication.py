"""Emit one decision bit after verifying the persisted trigger and seal."""

from contextlib import redirect_stderr, redirect_stdout
from dataclasses import asdict
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import subprocess
import sys

import numpy as np

from .common import IntegrityError, digest, load, object_digest, require, write_once
from .evidence import ARITHMETIC, pair_receipt_identity, verify_pair
from .trigger import decide


PUBLIC_STATES = {"pending", "integrity_stop", "pass", "fail"}


def status(value):
    require(value in PUBLIC_STATES, "unexpected public status")
    return {"status": value}


def publish(root, decision_pin, seal_pin, expected_binding):
    root = Path(root).resolve(strict=True)
    decision = root / decision_pin["path"]
    seal = root / seal_pin["path"]
    require(all(p.resolve().is_relative_to(root) and not p.is_symlink() for p in (decision, seal)), "invalid trigger files")
    require(digest(decision) == decision_pin["sha256"] and digest(seal) == seal_pin["sha256"], "trigger or seal pin changed")
    record, confirmation = load(decision), load(seal)
    require(record.get("schema") == "cl417-trigger-v1" and record.get("state") == "decided"
            and type(record.get("append")) is bool, "unverified trigger outcome")
    require(record.get("binding_sha256") == expected_binding and record.get("arithmetic") == ARITHMETIC
            and record.get("numpy") == np.__version__, "trigger provenance differs")
    require(confirmation == {"state": "sealed", "payload_sha256": decision_pin["sha256"],
                             "binding_sha256": expected_binding}, "trigger seal differs")
    # This is the entire pre-terminal scientific publication schema.
    return {"append": record["append"]}


def evaluate(root, candidates, pins, implementation_sha256, inputs_sha256, intervals_pin, seal_writer,
             *, experiment_binding=None, first_pair_index=None):
    """Invoke a trusted seal writer; return a public status or the verified one-bit decision."""
    root = Path(root).resolve(strict=True)
    control = root / "trigger_control"
    control.mkdir()
    try:
        with (control / "stdout.txt").open("x", encoding="utf-8") as stdout, \
                (control / "stderr.txt").open("x", encoding="utf-8") as stderr, \
                redirect_stdout(stdout), redirect_stderr(stderr):
            gates = verify_pair(root, candidates, pins, implementation_sha256, inputs_sha256)
            if gates.state != "ready":
                write_once(control / "disposition.json", asdict(gates))
                return status(gates.state)
            source = root / intervals_pin["path"]
            require(source.resolve().is_relative_to(root) and not source.is_symlink()
                    and digest(source) == intervals_pin["sha256"], "interval input pin differs")
            intervals = load(source)
            decision = decide(intervals, gates.state)
            if decision["state"] != "decided":
                write_once(control / "disposition.json", decision)
                return status(decision["state"])
            binding = object_digest({"gates": pair_receipt_identity(gates),
                                     "implementation_sha256": implementation_sha256,
                                     "inputs_sha256": inputs_sha256, "intervals_sha256": intervals_pin["sha256"],
                                     "experiment_binding": experiment_binding, "first_pair_index": first_pair_index})
            record = dict(decision, schema="cl417-trigger-v1", binding_sha256=binding,
                          gate_receipts=gates.references, numpy=np.__version__, arithmetic=ARITHMETIC,
                          intervals_pin=intervals_pin,
                          implementation_sha256=implementation_sha256, inputs_sha256=inputs_sha256,
                          experiment_binding=experiment_binding, first_pair_index=first_pair_index,
                          created_at=datetime.now(timezone.utc).isoformat())
            decision_path = control / "decision.json"
            value_sha = write_once(decision_path, record)
            seal_path = control / "seal.json"
            seal_writer(seal_path, {"state": "sealed", "payload_sha256": value_sha, "binding_sha256": binding})
            return publish(root, {"path": str(decision_path.relative_to(root)), "sha256": value_sha},
                           {"path": str(seal_path.relative_to(root)), "sha256": digest(seal_path)}, binding)
    except Exception:
        # The exception text and child scientific streams stay inside the restricted run.
        import traceback

        with (control / "failure.txt").open("x", encoding="utf-8") as output:
            traceback.print_exc(file=output)
        return status("integrity_stop")


def run_restricted_child(root, command, *, live=False):
    """Capture raw third-party stdout/stderr, including tracebacks, before publishing status."""
    root = Path(root)
    root.mkdir(mode=0o700)
    if live:
        require(os.name == "posix" and root.stat().st_mode & 0o777 == 0o700, "live restricted root privacy unverified")
    try:
        with (root / "stdout.txt").open("xb") as out, (root / "stderr.txt").open("xb") as err:
            proc = subprocess.run(command, stdout=out, stderr=err, stdin=subprocess.DEVNULL,
                                  cwd=root, close_fds=True)
        write_once(root / "process.json", {"rc": proc.returncode, "stdout_sha256": digest(root / "stdout.txt"),
                                          "stderr_sha256": digest(root / "stderr.txt")})
        return status("pass" if proc.returncode == 0 else "fail")
    except Exception:
        return status("integrity_stop")


def main():
    """The public executable has one format, regardless of private trigger reason."""
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("request", type=Path)
    args = parser.parse_args()
    try:
        request = load(args.request)
        output = evaluate(Path(request["root"]), request["candidates"], request["pins"],
                          request["implementation_sha256"], request["inputs_sha256"], request["intervals_pin"],
                          write_once)
    except Exception:
        output = status("integrity_stop")
    print(json.dumps(output, sort_keys=True))
    return 2 if output.get("status") in {"integrity_stop", "fail"} else 0


if __name__ == "__main__":
    sys.exit(main())
