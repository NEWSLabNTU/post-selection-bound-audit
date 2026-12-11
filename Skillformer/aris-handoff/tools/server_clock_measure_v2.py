"""Measure the server clock offset once, for a batch plan's clock record.

One SSH runs ``date`` and nothing else: it reads no data and writes nothing on the
server.  Local time brackets the call on the monotonic clock.  The offset is server
minus local at the midpoint.  The true offset lies within half a round trip of the
midpoint estimate; the floor makes the integer value at most 1 second too slow, which
is the conservative direction.  The driver budget subtracts a full round trip.

A policy entry must authorize this one tool.  No retry; a failure writes no record.
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import math
import re
import subprocess
import sys
import time
from datetime import datetime, timedelta, timezone
from fractions import Fraction
from pathlib import Path


CONTRACT = "SF-OBS-BOUNDARY-20261026-v1"
SCHEMA = "skillformer_server_clock_offset_measurement_v1"
TOOLS = Path(__file__).resolve().parent
TRANSPORT = TOOLS / "first_d0_server_request_runner_v3.py"
TRANSPORT_SHA256 = "2b38c1edd6a266435cbd6ffeab93ab65f34ee325cd6a069b894e910826250b87"
REMOTE_COMMAND = "/usr/bin/date -u +%s.%N"
SERVER_TIME = re.compile(rb"([0-9]{9,11})\.([0-9]{9})\r?\n")
MAX_ROUND_TRIP_SECONDS = 10
SSH_TIMEOUT_SECONDS = 30


class Refused(ValueError):
    pass


def require(condition, message):
    if not condition:
        raise Refused(message)


def sha256_file(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def canonical(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=True, allow_nan=False,
                       separators=(",", ":")) + "\n").encode("utf-8")


def load_transport():
    require(sha256_file(TRANSPORT) == TRANSPORT_SHA256, "frozen transport SHA-256 differs")
    spec = importlib.util.spec_from_file_location("skillformer_clock_transport_v3", TRANSPORT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def require_policy(policy_path, policy_sha, entry_name):
    raw = Path(policy_path).read_bytes()
    require(hashlib.sha256(raw).hexdigest() == policy_sha, "policy changed or SHA-256 differs")
    entry = json.loads(raw).get(entry_name, {})
    require(entry.get("server_clock_measurement_authorized") is True
            and entry.get("execution_forbidden") is False,
            "clock measurement policy switch is closed")
    require(entry.get("approved_tool_sha256") == sha256_file(__file__),
            "policy does not bind this tool")


def measure(run_fn, now_fn=None, mono_fn=None):
    """``run_fn`` performs the single SSH and returns (returncode, stdout, stderr)."""
    now_fn = now_fn or (lambda: datetime.now(timezone.utc))
    mono_fn = mono_fn or time.monotonic
    local_before, mono_before = now_fn(), mono_fn()
    returncode, stdout, stderr = run_fn()
    round_trip = mono_fn() - mono_before
    require(returncode == 0, "ssh returned %s" % returncode)
    require(stderr == b"", "ssh stderr was not empty")
    match = SERVER_TIME.fullmatch(stdout)
    require(match is not None, "server time output differs")
    require(0 <= round_trip <= MAX_ROUND_TRIP_SECONDS, "round trip is too long")
    midpoint = local_before + timedelta(seconds=round_trip / 2)
    server = Fraction(int(match.group(1))) + Fraction(int(match.group(2)), 10 ** 9)
    epoch = datetime(1970, 1, 1, tzinfo=timezone.utc)
    local = Fraction((midpoint - epoch) // timedelta(microseconds=1), 10 ** 6)
    return {"schema": SCHEMA, "contract_id": CONTRACT,
            "server_clock_offset_seconds": math.floor(server - local),
            "round_trip_seconds": round_trip, "measured_at_utc": midpoint.isoformat(),
            "server_output": stdout.decode("ascii").strip(),
            "local_before_utc": local_before.isoformat()}


def write_record(output, record):
    output = Path(output)
    require(output.is_absolute() and output.parent.is_dir(), "output must be an absolute new file")
    with open(output, "xb") as handle:
        handle.write(canonical(record))


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    try:
        require(len(argv) == 4, "usage: server_clock_measure_v2.py POLICY POLICY_SHA ENTRY OUTPUT")
        policy, policy_sha, entry, output = argv
        require_policy(policy, policy_sha, entry)
        transport = load_transport()
        transport.validate_runtime()

        def run_ssh():
            done = subprocess.run(transport.ssh_argv(REMOTE_COMMAND), stdin=subprocess.DEVNULL,
                                  stdout=subprocess.PIPE, stderr=subprocess.PIPE, shell=False,
                                  timeout=SSH_TIMEOUT_SECONDS)
            return done.returncode, done.stdout, done.stderr

        record = measure(run_ssh)
        write_record(output, record)
        print(json.dumps(record, sort_keys=True))
        return 0
    except (Refused, OSError, ValueError, KeyError, TypeError, subprocess.TimeoutExpired,
            json.JSONDecodeError) as exc:
        print("REFUSED: %s: %s" % (type(exc).__name__, exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
