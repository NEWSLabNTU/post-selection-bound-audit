#!/usr/bin/env python3
"""Read-only verification of the single successful residual close."""

from __future__ import annotations

import hashlib
import json
import os
import sqlite3
import sys
import time
from pathlib import Path


ROOT = Path("/mnt/disk1/thsxw/unitraj_av2_v1")
SERVICE = ROOT / "code/task_C_cross_stage_ledger_v1_2"
CONFIG = ROOT / "configs/task_C_cross_stage_ledger_v1_0/production.json"
BACKUP = ROOT / "isolation/task_D_autobot_close_and_rehearsal_v0_18_20261024/postclose_live_backup/ledger.sqlite3"
OUTPUT = ROOT / "data/h5/train-s02-batch-0001-autobot-sample-gate-recovery-v0-12"
RESULT = ROOT / "isolation/task_D_autobot_close_and_rehearsal_v0_18_20261024/POSTCLOSE_VERIFY.json"
NEW_TOKEN = "c7544df5afc64bd6982c8eba301bb34e"
OLD_TOKEN = "973eb53b534e4845af2ae608751484f2"
ARTIFACT = "10d63081cf9a4e118d51ec793bedb5a0"
H5_SHA = "9c7f32f9d11fb28e2911414d308fc75b2bca640a39723d9f318cd7624cb41c80"


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    sys.path.insert(0, str(SERVICE))
    from cross_stage_ledger import _tree_state
    from ledger_client import LedgerClient

    raw = json.loads(CONFIG.read_text(encoding="utf-8"))
    status = LedgerClient(raw["endpoint"]).status()
    by_token = {row["token"]: row for row in status["reservations"]}
    unsettled = [row for row in status["reservations"] if row["state"] in ("ACTIVE", "HELD")]
    connection = sqlite3.connect(f"file:{BACKUP.resolve()}?mode=ro", uri=True)
    connection.row_factory = sqlite3.Row
    integrity = connection.execute("PRAGMA integrity_check").fetchone()[0]
    new_row = dict(connection.execute("SELECT * FROM reservations WHERE token=?", (NEW_TOKEN,)).fetchone())
    old_row = dict(connection.execute("SELECT * FROM reservations WHERE token=?", (OLD_TOKEN,)).fetchone())
    artifact = dict(connection.execute("SELECT * FROM artifacts WHERE artifact_id=?", (ARTIFACT,)).fetchone())
    events = [dict(row) for row in connection.execute(
        "SELECT * FROM events WHERE payload_json LIKE ? ORDER BY sequence", (f"%{NEW_TOKEN}%",)
    )]
    connection.close()
    tree = _tree_state(OUTPUT)
    h5_hash = sha256(OUTPUT / "0.h5")
    checks = {
        "backup_integrity": integrity == "ok",
        "live_new_state": by_token[NEW_TOKEN]["state"] == "CLOSED_RESIDUAL",
        "live_new_actual": int(by_token[NEW_TOKEN]["actual_written_bytes"]) == 200314880,
        "only_old_unsettled": [row["token"] for row in unsettled] == [OLD_TOKEN],
        "old_held_unchanged": old_row["state"] == "HELD" and int(old_row["reserved_bytes"]) == 1073741824 and int(old_row["actual_written_bytes"]) == 0,
        "new_backup_state": new_row["state"] == "CLOSED_RESIDUAL" and int(new_row["actual_written_bytes"]) == 200314880,
        "artifact_exact": artifact["source"] == "HELD_RESIDUAL_COMMIT" and int(artifact["actual_allocated_bytes"]) == 200314880,
        "one_close_event": sum(row["kind"] == "held_reservation_closed" for row in events) == 1,
        "tree_allocation": int(tree["actual_allocated_bytes"]) == 200314880,
        "h5_hash": h5_hash == H5_SHA,
    }
    result = {
        "schema": "task-d-v0.18-postclose-verify-v0.1",
        "status": "PASS" if all(checks.values()) else "FAIL",
        "observed_at_epoch": time.time(),
        "checks": checks,
        "new_reservation": new_row,
        "old_reservation": old_row,
        "artifact": artifact,
        "new_token_event_kinds": [row["kind"] for row in events],
        "new_token_event_sequences": [row["sequence"] for row in events],
        "tree": tree,
        "h5_sha256": h5_hash,
        "unsettled_tokens": [row["token"] for row in unsettled],
        "wayformer_started": False,
        "batch_0002_started": False,
    }
    with RESULT.open("x", encoding="utf-8") as handle:
        json.dump(result, handle, indent=2, sort_keys=True)
        handle.write("\n")
        handle.flush()
        os.fsync(handle.fileno())
    print(json.dumps({"status": result["status"], "checks": checks}, sort_keys=True))
    return 0 if result["status"] == "PASS" else 2


if __name__ == "__main__":
    raise SystemExit(main())
