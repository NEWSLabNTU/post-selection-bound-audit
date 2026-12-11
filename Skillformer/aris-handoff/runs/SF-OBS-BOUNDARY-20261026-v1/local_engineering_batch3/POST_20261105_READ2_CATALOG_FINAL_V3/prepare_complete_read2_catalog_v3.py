"""Build a complete, still-unapproved read2 receipt catalog from pinned ledgers."""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path


CONTRACT = "SF-OBS-BOUNDARY-20261026-v1"
SOURCE_SCHEMA = "skillformer_complete_read2_catalog_sources_v3"
EXPECTED_COUNTS = {"D0": 174, "V0": 133, "A": 45}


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
    require(len(expected) == len(frozen), "frozen scope contains duplicates")
    require(all(row["role"] in EXPECTED_COUNTS for row in frozen),
            "frozen scope contains B or an unknown role")
    for role, count in EXPECTED_COUNTS.items():
        require(sum(row["role"] == role for row in frozen) == count,
                "frozen role count differs")

    parents, receipts, a_states, summary = [], [], [], {}
    for role in ("D0", "V0", "A"):
        ledger = read_pin(sources["ledgers"][role])
        require(ledger["role"] == role and ledger["contract_id"] == CONTRACT,
                "ledger identity differs")
        rows = ledger["entries"]
        require(len(rows) == EXPECTED_COUNTS[role], "ledger role count differs")
        require(len({row["parent_log"] for row in rows}) == len(rows),
                "ledger duplicate parent")
        require({(role, row["parent_log"]) for row in rows}
                == {key for key in expected if key[0] == role},
                "ledger frozen scope differs")
        for row in sorted(rows, key=lambda item: item["parent_log"]):
            parent = row["parent_log"]
            require(row["state"] == "ENGINEERING_ACCEPTED",
                    "all frozen parents must be ENGINEERING_ACCEPTED")
            require(row.get("active_attempt_id") is None,
                    "accepted parent still has an active attempt")
            history = row.get("attempt_history")
            require(isinstance(history, list) and history,
                    "accepted parent lacks attempt history")
            terminal = history[-1]["terminal_record"]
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
            parents.append({"role": role, "parent_log": parent})
            receipts.append({"role": role, "parent_log": parent, **pin})
            if role == "A":
                a_states.append({"parent_log": parent,
                                 "status": "ENGINEERING_ACCEPTED"})
        summary[role] = {
            "total": len(rows),
            "accepted": len(rows),
            "unfinished": 0,
            "ledger_revision": ledger["revision"],
            "ledger_sha256": sources["ledgers"][role]["sha256"],
        }

    parents.sort(key=lambda row: (row["role"], row["parent_log"]))
    receipts.sort(key=lambda row: (row["role"], row["parent_log"]))
    catalog = {
        "schema": "skillformer_read2_receipt_catalog_v1",
        "parents": parents,
        "receipts": receipts,
        "A_acceptance_snapshot": {
            "schema": "skillformer_read2_A_acceptance_snapshot_v1",
            "parents": a_states,
            "as_of_utc": sources["snapshot_at_utc"],
            "source_description": (
                "Pinned local D0/V0/A ledger revisions and authenticated terminal "
                "parent receipts; no server or numeric-array access."),
        },
    }
    require(len(parents) == 352 and len(receipts) == 352,
            "complete catalog cardinality differs")
    status = {
        "schema": "skillformer_complete_read2_catalog_status_v3",
        "status": "COMPLETE_LOCAL_METADATA_REVIEW_REQUIRED_NOT_AUTHORIZED",
        "catalog_complete": True,
        "execution_authorized": False,
        "summary": summary,
        "missing": [],
        "source_pins": sources,
        "reason": (
            "All frozen D0/V0/A parents have authenticated engineering receipts. "
            "Cross-family review, a concrete runtime bundle, user approval, policy "
            "gates, and server resource checks remain mandatory."),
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
        require(output.is_absolute() and not output.exists(),
                "output must be a new absolute path")
        output.mkdir(parents=True)
        catalog_raw = canonical(catalog)
        status["catalog_sha256"] = digest(catalog_raw)
        (output / "READ2_COMPLETE_CATALOG_V3.json").write_bytes(catalog_raw)
        (output / "CATALOG_STATUS_V3.json").write_bytes(canonical(status))
        print(json.dumps(status["summary"], sort_keys=True))
        return 0
    except (OSError, ValueError, KeyError, TypeError, IndexError) as exc:
        print(str(exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
