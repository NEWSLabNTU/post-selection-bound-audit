"""Bounded byte transport and shared serialization for the A4 action chain."""
from __future__ import annotations

import hashlib
import json
import subprocess
import threading
import time
from datetime import datetime, timezone
from pathlib import Path

WORK = "/mnt/disk1/thsxw/skillformer_obs_boundary_v1"
REMOTE_PYTHON = WORK + "/env/sf_server_cu128/bin/python"
CONTRACT = "SF-OBS-BOUNDARY-20261026-v1"
FILE_CAP = 8 << 20
PACKAGE_CAP = 128 << 20
SCRIPT_CAP = 8 << 20
WIRE_CAP = 64 << 20
STDERR_CAP = 1 << 20


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def canonical(value):
    return (json.dumps(value, ensure_ascii=True, sort_keys=True, allow_nan=False,
                       separators=(",", ":")) + "\n").encode("ascii")


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def now():
    return datetime.now(timezone.utc)


def instant(text):
    value = datetime.fromisoformat(text)
    require(value.tzinfo is not None, "timezone missing")
    return value


def read_file(path, cap=FILE_CAP):
    path = Path(path)
    require(path.is_absolute() and path.resolve() == path and path.is_file(), "plain file required: " + path.name)
    require(0 < path.stat().st_size <= cap, "file exceeds byte limit: " + path.name)
    with path.open("rb") as stream:
        raw = stream.read(cap + 1)
    require(0 < len(raw) <= cap, "file exceeds byte limit: " + path.name)
    return raw


def new_file(path, raw):
    with Path(path).open("xb") as stream:
        stream.write(raw)


def transport_once(argv, *, payload, timeout, record, stdout_cap, stderr_cap,
                   popen=subprocess.Popen, cwd=None, env=None):
    """Spawn once, retain bounded streams, and terminate the owned child on failure."""
    deadline = time.monotonic() + timeout
    process = popen(argv, stdin=subprocess.PIPE if payload is not None else subprocess.DEVNULL,
                    stdout=subprocess.PIPE, stderr=subprocess.PIPE, shell=False, cwd=cwd, env=env)
    errors = []

    def stop():
        try:
            process.kill()
        except OSError:
            pass  # The owned process may already have exited.

    def receive(source, output, cap):
        remaining = cap
        try:
            with output.open("xb") as stream:
                while True:
                    data = source.read(min(65536, remaining + 1))
                    if not data:
                        return
                    stream.write(data[:remaining])
                    remaining -= len(data)
                    if remaining < 0:
                        raise ValueError(output.name + " exceeds cap")
        except (OSError, ValueError) as exc:
            errors.append(str(exc))
            stop()
        finally:
            source.close()

    def send():
        try:
            with process.stdin as stream:
                stream.write(payload)
        except (OSError, ValueError) as exc:
            errors.append("stdin: " + str(exc))
            stop()

    threads = [
        threading.Thread(target=receive, daemon=True,
                         args=(process.stdout, record / "stdout.bin", stdout_cap)),
        threading.Thread(target=receive, daemon=True,
                         args=(process.stderr, record / "stderr.bin", stderr_cap)),
    ]
    if payload is not None:
        threads.append(threading.Thread(target=send, daemon=True))
    for thread in threads:
        thread.start()
    try:
        code = process.wait(timeout=max(0, deadline - time.monotonic() - 5))
    except subprocess.TimeoutExpired:
        errors.append("process timeout; no retry")
        stop()
        code = process.wait(timeout=max(0, deadline - time.monotonic()))
    for thread in threads:
        thread.join(timeout=max(0, deadline - time.monotonic()))
    require(not any(thread.is_alive() for thread in threads), "transport streams did not close")
    return code, errors
