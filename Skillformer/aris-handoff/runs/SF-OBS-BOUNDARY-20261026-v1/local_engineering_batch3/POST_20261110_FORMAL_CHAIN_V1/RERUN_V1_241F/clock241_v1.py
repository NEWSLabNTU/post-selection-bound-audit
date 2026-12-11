# -*- coding: utf-8 -*-
"""Server clock measurement on 241 (site profile; one SSH call, read-only).

The measurement is the byte-pinned `measure()` of tools/server_clock_measure_v2.py (remote command
`/usr/bin/date -u +%s.%N`, round trip <= 10 s, midpoint offset), run over this folder's 241 transport (loaded by path
and SHA). Records: CLOCKS241/<label>/{clock_measurement.json, CLOCK_RECORD.json}. `verify` is the executor's check.
usage: python -I -B clock241_v1.py <label>
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOLS = HERE.parents[4] / "tools"
MEASURE = TOOLS / "server_clock_measure_v2.py"
TRANSPORT = HERE / "first_d0_server_request_runner_v3.py"
ROOT = HERE / "CLOCKS241"
LABEL = re.compile(r"[A-Za-z0-9][A-Za-z0-9_-]{0,63}")
SCHEMA = "skillformer_site241_clock_record_v1"
PINNED_MEASURE_SHA = "c671beef189a070a87a94aa1d6e6020a382a3b941da7160e154868904f5b5286"  # tools/server_clock_measure_v2.py as reviewed


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def load(path, name, expected):
    if sha(path) != expected:
        raise ValueError("%s differs from its pinned SHA" % Path(path).name)
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def transport_sha():
    if str(HERE) not in sys.path:  # run as a script under -I: this folder is not on sys.path
        sys.path.insert(0, str(HERE))
    import a4_action_common_v24 as c  # this folder's common: the pinned 241 transport SHA
    return c.TRANSPORT_SHA


def main(label):
    if not LABEL.fullmatch(label):
        raise SystemExit("label must be a plain name")
    measure = load(MEASURE, "_clock_measure_v2", PINNED_MEASURE_SHA)
    transport = load(TRANSPORT, "_site241_transport", transport_sha())
    transport.validate_runtime()
    argv = [str(x) for x in transport.ssh_argv(measure.REMOTE_COMMAND)]
    folder = ROOT / label
    folder.mkdir(parents=True, exist_ok=False)

    def run_ssh():
        done = subprocess.run(argv, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                              shell=False, timeout=measure.SSH_TIMEOUT_SECONDS)
        return done.returncode, done.stdout, done.stderr
    record = measure.measure(run_ssh)
    raw = measure.canonical(record)
    (folder / "clock_measurement.json").write_bytes(raw)
    (folder / "CLOCK_RECORD.json").write_bytes(measure.canonical({
        "schema": SCHEMA, "label": label, "host": transport.HOST, "argv": argv, "connections": 1, "retry": False,
        "tool_sha256": sha(__file__), "measure_sha256": PINNED_MEASURE_SHA, "transport_sha256": transport_sha(),
        "measurement_sha256": hashlib.sha256(raw).hexdigest(), "finished_at_utc": datetime.now(timezone.utc).isoformat()}))
    print(raw.decode("ascii"))
    return 0


def verify(folder, label):
    """The executor's clock check: a record of this tool, of this label, with the pinned measurement code and 241
    transport, the exact argv and a measurement whose SHA it binds. Returns the measurement pin."""
    record = json.loads((Path(folder) / "CLOCK_RECORD.json").read_bytes())
    raw = (Path(folder) / "clock_measurement.json").read_bytes()
    measure = load(MEASURE, "_clock_measure_v2", PINNED_MEASURE_SHA)
    transport = load(TRANSPORT, "_site241_transport", transport_sha())
    argv = [str(x) for x in transport.ssh_argv(measure.REMOTE_COMMAND)]
    if not (record.get("schema") == SCHEMA and record.get("label") == label and record.get("argv") == argv
            and record.get("tool_sha256") == sha(__file__) and record.get("measure_sha256") == PINNED_MEASURE_SHA
            and record.get("transport_sha256") == transport_sha() and record.get("host") == transport.HOST
            and record.get("measurement_sha256") == hashlib.sha256(raw).hexdigest()
            and json.loads(raw).get("schema") == measure.SCHEMA):
        raise ValueError("clock record is not a 241 measurement of the pinned code for this label")
    return {"path": str((Path(folder) / "clock_measurement.json").resolve()), "sha256": hashlib.sha256(raw).hexdigest()}


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1]))
