"""Local preparer-v6 smoke test for the receipt-v6 batch source pin."""
from __future__ import annotations

import hashlib
import importlib.util
import json
import shutil
import tempfile
from datetime import datetime, timedelta, timezone
from pathlib import Path


HERE = Path(__file__).resolve().parent
HANDOFF = HERE.parents[3]
TOOLS = HANDOFF / "tools"
BATCHES = HERE.parent / "SCALEOUT_BATCHES_20261031"
SOURCES = BATCHES / "batch_sources_v5.json"
LEDGER = BATCHES / "ledgers" / "V0" / "ledger_revision_000136.json"
REAL_CLOCK = (HERE.parent / "CLOCK_GENERIC_V1" / "scaleout_clock_remeasure_wk1103b" /
              "CLOCK_MEASURE_ATTEMPT1" / "clock_measurement.json")
PARENT = "2021.07.23.01.57.53_veh-47"
RECEIPT_SHA = "03d37853e80be5528a71c34dc318bc37da4cc516b8d1db3aa29b5d592448d191"


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def canonical(value):
    return (json.dumps(value, sort_keys=True, separators=(",", ":"),
                       ensure_ascii=True) + "\n").encode("ascii")


def main():
    preparer = load("receipt_v6_preparer_v6_smoke", TOOLS / "prepare_scaleout_batch_v6.py")
    root = Path(tempfile.mkdtemp(prefix="receipt_v6_preparer_", dir=HERE))
    try:
        ledger_dir = root / "ledgers" / "V0"
        ledger_dir.mkdir(parents=True)
        shutil.copyfile(LEDGER, ledger_dir / LEDGER.name)
        ledger = json.loads(LEDGER.read_bytes())
        state = next(row["state"] for row in ledger["entries"] if row["parent_log"] == PARENT)
        assert state == "NOT_STARTED"
        now = datetime.now(timezone.utc)
        clock = root / "clock.json"
        clock_value = json.loads(REAL_CLOCK.read_bytes())
        old = datetime.fromisoformat(clock_value["measured_at_utc"])
        shift = int((now - timedelta(minutes=1) - old).total_seconds())
        for field in ("measured_at_utc", "local_before_utc"):
            clock_value[field] = (datetime.fromisoformat(clock_value[field])
                                  + timedelta(seconds=shift)).isoformat()
        seconds, nanos = clock_value["server_output"].split(".")
        clock_value["server_output"] = "%d.%s" % (int(seconds) + shift, nanos)
        clock.write_bytes(canonical(clock_value))
        request = {
            "schema": "skillformer_scaleout_batch_request_spec_v1",
            "batch_id": "receiptv6smoke", "role": "V0", "parents": [PARENT],
            "clock_offset_measurement": {"path": str(clock), "sha256": sha(clock)},
            "true_start_deadline_utc": (now + timedelta(hours=2)).isoformat(),
            "true_next_mainline_action_utc": (now + timedelta(hours=4)).isoformat(),
            "mainline_time_clock_basis": "local",
            "policy_expires_at": (now + timedelta(hours=5)).isoformat(),
        }
        sources = json.loads(SOURCES.read_bytes())
        preparer.prepare(request, sources, root=root, created_at=now.isoformat())
        worker_request = json.loads((root / "receiptv6smoke" / "bundle" / PARENT /
                                     "worker_request.json").read_bytes())
        receipt = worker_request["parent_receipt_tool"]
        assert receipt["path"].endswith("/scaleout_rchar_v5_v2/formal_parent_receipt_v6.py")
        assert receipt["sha256"] == RECEIPT_SHA
        assert worker_request["supervisor_tool"]["path"].endswith(
            "/scaleout_rchar_v5_v2/proc_io_supervisor_v11.py")
        assert worker_request["extraction_argv"][0:3] == ["/usr/bin/nice", "-n", "19"]
        print(json.dumps({"status": "PASS", "parent": PARENT,
                          "receipt_path": receipt["path"],
                          "receipt_sha256": receipt["sha256"]}, sort_keys=True))
    finally:
        shutil.rmtree(root)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

