"""Synthetic acceptance/refusal checks for partial read2 catalog V2."""
from __future__ import annotations

import copy
import hashlib
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "test-evidence" / "RC2_V1"
CONTRACT = "SF-OBS-BOUNDARY-20261026-v1"


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def write(path, value):
    Path(path).write_bytes((json.dumps(value, sort_keys=True,
                                      separators=(",", ":")) + "\n").encode())
    return {"path": str(Path(path).resolve()), "sha256": digest(path)}


def main():
    if OUT.exists():
        raise RuntimeError("test evidence target already exists")
    OUT.mkdir(parents=True)
    frozen, ledgers = [], {}
    for role in ("D0", "V0", "A"):
        parent = role + "_synthetic_parent"
        frozen.append({"role": role, "parent_log": parent})
        state = "NOT_STARTED" if role == "D0" else (
            "FAILED_PRESERVED" if role == "V0" else "ENGINEERING_ACCEPTED")
        history = []
        if state == "ENGINEERING_ACCEPTED":
            receipt = write(OUT / (role + "_receipt.json"), {
                "schema": "skillformer_parent_engineering_receipt_v2",
                "contract_id": CONTRACT, "status": "ENGINEERING_ACCEPTED",
                "role": role, "parent_log": parent,
                "numeric_arrays_read_by_receipt": False,
            })
            history = [{"terminal_record": {**receipt, "kind": "parent_receipt"}}]
        elif state == "FAILED_PRESERVED":
            history = [{"terminal_record": {"kind": "failure_record"}}]
        ledgers[role] = write(OUT / (role + "_ledger.json"), {
            "role": role, "contract_id": CONTRACT,
            "entries": [{"parent_log": parent, "state": state,
                         "attempt_history": history}],
        })
    sources = {
        "schema": "skillformer_partial_read2_catalog_sources_v2",
        "snapshot_at_utc": "2026-11-04T00:00:00+00:00",
        "frozen_scope": write(OUT / "scope.json", {"parents": frozen}),
        "ledgers": ledgers,
    }
    cases = []
    for name in ("positive_failed_preserved", "unknown_state", "B_scope"):
        candidate = copy.deepcopy(sources)
        if name == "unknown_state":
            value = json.loads(Path(ledgers["V0"]["path"]).read_bytes())
            value["entries"][0]["state"] = "UNKNOWN"
            candidate["ledgers"]["V0"] = write(OUT / "unknown_ledger.json", value)
        elif name == "B_scope":
            candidate["frozen_scope"] = write(
                OUT / "B_scope.json", {"parents": frozen + [
                    {"role": "B", "parent_log": "forbidden"}]})
        pin = write(OUT / (name + "_sources.json"), candidate)
        target = OUT / (name + "_output")
        proc = subprocess.run([
            sys.executable, "-I", "-B", str(HERE / "prepare_partial_read2_catalog_v2.py"),
            "--sources", pin["path"], "--sources-sha256", pin["sha256"],
            "--out", str(target.resolve()),
        ], capture_output=True, timeout=30)
        (OUT / (name + ".stdout")).write_bytes(proc.stdout)
        (OUT / (name + ".stderr")).write_bytes(proc.stderr)
        expected = 0 if name == "positive_failed_preserved" else 2
        if proc.returncode != expected:
            raise AssertionError((name, proc.returncode, proc.stderr))
        if name == "positive_failed_preserved":
            status = json.loads((target / "CATALOG_STATUS_V2.json").read_bytes())
            missing = {(row["role"], row["ledger_state"])
                       for row in status["missing"]}
            if missing != {("D0", "NOT_STARTED"), ("V0", "FAILED_PRESERVED")}:
                raise AssertionError("unfinished-state disclosure differs")
        elif target.exists():
            raise AssertionError("refusal created output")
        cases.append({"name": name, "exit_code": proc.returncode})
    result = {"schema": "skillformer_partial_read2_catalog_test_v2",
              "status": "PASS_LOCAL_ONLY", "cases": cases,
              "server_connected": False, "real_data_arrays_read": False,
              "real_policy_modified": False}
    write(OUT / "TEST_RESULT_V2.json", result)
    print(json.dumps(result, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
