"""Pin the post-v0b05 remaining normal V0 set without generating a bundle."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
BATCHES = HERE.parent / "SCALEOUT_BATCHES_20261031"
LEDGER = BATCHES / "ledgers" / "V0" / "ledger_revision_000136.json"
OUTPUT = HERE / "V0_REMAINING_NORMAL_SELECTION_V1.json"
EXPECTED_LEDGER_SHA = "bfc7fb8929b2693a181f16e17ce71d067579b83a87e0adb74606278fc94f41d0"


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def canonical(value):
    return (json.dumps(value, sort_keys=True, separators=(",", ":"),
                       ensure_ascii=True) + "\n").encode("ascii")


def main():
    raw = LEDGER.read_bytes()
    if sha(raw) != EXPECTED_LEDGER_SHA:
        raise RuntimeError("V0 ledger revision 136 SHA differs")
    ledger = json.loads(raw)
    not_started = sorted(row["parent_log"] for row in ledger["entries"]
                         if row["state"] == "NOT_STARTED")
    failed = sorted(row["parent_log"] for row in ledger["entries"]
                    if row["state"] == "FAILED_PRESERVED")
    required_failed = ["2021.07.22.17.54.22_veh-17", "2021.07.23.00.10.00_veh-47"]
    if failed != required_failed:
        raise RuntimeError("FAILED_PRESERVED set differs from the two deferred retries")
    value = {
        "schema": "skillformer_v0_remaining_normal_selection_v1",
        "contract_id": "SF-OBS-BOUNDARY-20261026-v1",
        "ledger": {"path": str(LEDGER.resolve()), "sha256": EXPECTED_LEDGER_SHA, "revision": 136},
        "normal_not_started_count": len(not_started),
        "normal_not_started_parents": not_started,
        "deferred_failed_preserved_retries": failed,
        "bundle_generated": False,
        "bundle_blockers": [
            "the receipt-v6 tool directory has not been uploaded or accepted",
            "no user-approved runtime window/start deadline/mainline action/expiry was supplied",
        ],
    }
    encoded = canonical(value)
    with open(OUTPUT, "xb") as handle:
        handle.write(encoded)
    print(json.dumps({"not_started": len(not_started), "failed_retries": len(failed),
                      "output_sha256": sha(encoded)}, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

