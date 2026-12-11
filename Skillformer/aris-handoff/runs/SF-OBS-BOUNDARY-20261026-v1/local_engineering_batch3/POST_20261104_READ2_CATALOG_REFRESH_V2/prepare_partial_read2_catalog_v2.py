"""Create an explicitly incomplete read2 receipt catalog from pinned metadata."""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

CONTRACT = "SF-OBS-BOUNDARY-20261026-v1"
SOURCE_SCHEMA = "skillformer_partial_read2_catalog_sources_v2"
UNFINISHED = frozenset({"NOT_STARTED", "RUNNING", "FAILED_PRESERVED"})


def require(ok, message):
    if not ok:
        raise ValueError(message)


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def canonical(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=True,
                       separators=(",", ":")) + "\n").encode()


def read_pin(entry, cap=16 << 20):
    path = Path(entry["path"])
    require(path.is_absolute() and path.is_file() and not path.is_symlink()
            and path.suffix == ".json" and path.stat().st_size <= cap,
            "local metadata path/cap differs")
    raw = path.read_bytes()
    require(len(raw) <= cap and digest(raw) == entry["sha256"],
            "metadata SHA differs")
    return json.loads(raw)


def build(sources):
    require(sources.get("schema") == SOURCE_SCHEMA, "source schema differs")
    frozen = read_pin(sources["frozen_scope"])["parents"]
    expected = {(row["role"], row["parent_log"]) for row in frozen}
    require(len(expected) == len(frozen)
            and all(row["role"] in {"D0", "V0", "A"} for row in frozen),
            "scope duplicated or contains B")
    parents, receipts, missing, a_states, summary = [], [], [], [], {}
    for role in ("D0", "V0", "A"):
        ledger = read_pin(sources["ledgers"][role])
        require(ledger["role"] == role and ledger["contract_id"] == CONTRACT,
                "ledger identity differs")
        rows = ledger["entries"]
        require(len({row["parent_log"] for row in rows}) == len(rows),
                "ledger duplicate parent")
        require({(role, row["parent_log"]) for row in rows}
                == {key for key in expected if key[0] == role},
                "ledger frozen scope differs")
        accepted = 0
        state_counts = {}
        for row in sorted(rows, key=lambda item: item["parent_log"]):
            parent, state = row["parent_log"], row["state"]
            state_counts[state] = state_counts.get(state, 0) + 1
            require(state == "ENGINEERING_ACCEPTED" or state in UNFINISHED,
                    "unrecognized ledger state; do not infer acceptance")
            item = {"role": role, "parent_log": parent,
                    "path": None, "sha256": None}
            if state == "ENGINEERING_ACCEPTED":
                terminal = row["attempt_history"][-1]["terminal_record"]
                require(terminal["kind"] == "parent_receipt",
                        "accepted terminal kind differs")
                pin = {key: terminal[key] for key in ("path", "sha256")}
                receipt = read_pin(pin, 4 << 20)
                require(receipt.get("schema") == "skillformer_parent_engineering_receipt_v2"
                        and receipt.get("status") == "ENGINEERING_ACCEPTED"
                        and receipt.get("contract_id") == CONTRACT
                        and receipt.get("role") == role
                        and receipt.get("parent_log") == parent
                        and receipt.get("numeric_arrays_read_by_receipt") is False,
                        "receipt identity/status differs")
                item.update(pin)
                accepted += 1
            else:
                missing.append({"role": role, "parent_log": parent,
                                "ledger_state": state,
                                "status": "UNFINISHED_NOT_EXECUTABLE"})
            if role == "A":
                a_states.append({
                    "parent_log": parent,
                    "status": ("ENGINEERING_ACCEPTED" if state == "ENGINEERING_ACCEPTED"
                               else "NOT_YET_ACCEPTED"),
                })
            if role != "A" or state == "ENGINEERING_ACCEPTED":
                parents.append({"role": role, "parent_log": parent})
                receipts.append(item)
        summary[role] = {"total": len(rows), "accepted": accepted,
                         "unfinished": len(rows) - accepted,
                         "ledger_state_counts": state_counts}
    parents.sort(key=lambda row: (row["role"], row["parent_log"]))
    receipts.sort(key=lambda row: (row["role"], row["parent_log"]))
    missing.sort(key=lambda row: (row["role"], row["parent_log"]))
    catalog = {
        "schema": "skillformer_read2_receipt_catalog_v1",
        "parents": parents,
        "receipts": receipts,
        "A_acceptance_snapshot": {
            "schema": "skillformer_read2_A_acceptance_snapshot_v1",
            "parents": a_states,
            "as_of_utc": sources["snapshot_at_utc"],
            "source_description": (
                "Pinned local D0/V0/A ledger snapshots and authenticated terminal "
                "parent receipts; no server or numeric-array access."),
        },
    }
    status = {
        "schema": "skillformer_partial_read2_catalog_status_v2",
        "status": "UNFINISHED_NOT_EXECUTABLE",
        "executable": False,
        "summary": summary,
        "missing": missing,
        "source_pins": sources,
        "reason": ("Historical first D0 and both preserved-failure V0 parents must be "
                   "engineering-accepted and independently approved before read2."),
    }
    return catalog, status


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--sources", required=True)
    parser.add_argument("--sources-sha256", required=True)
    parser.add_argument("--out", required=True)
    args = parser.parse_args(argv)
    try:
        sources = read_pin({"path": args.sources,
                            "sha256": args.sources_sha256})
        catalog, status = build(sources)
        output = Path(args.out)
        require(output.is_absolute(), "output must be absolute")
        output.mkdir(parents=True, exist_ok=False)
        catalog_raw = canonical(catalog)
        status["catalog_sha256"] = digest(catalog_raw)
        (output / "READ2_PARTIAL_CATALOG_NOT_EXECUTABLE_V2.json").write_bytes(
            catalog_raw)
        (output / "CATALOG_STATUS_V2.json").write_bytes(canonical(status))
        print(json.dumps(status["summary"], sort_keys=True))
        return 0
    except (OSError, ValueError, KeyError, TypeError, IndexError) as exc:
        print(str(exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
