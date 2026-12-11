# -*- coding: utf-8 -*-
"""Shared helpers for the package-2d tests (test only; 2026-11-15).

restore(root): rebuilds, under a new folder, the nested layout of the flat FIXTURES_P2D copies (each file checked
against FIXTURE_MANIFEST.json): root/ledger/ce286e9e/<row>/{h,t}<n>.json (the real calibration ledger), root/entries/
(the r1 stage-1 summary, the e1 evidence summary and the out_1001 failure record), root/plan/ (the real calibration
plan and its excerpt) and root/AMENDMENT_V62_TIMELIMIT_DRAFT_V2.md.
extension(**change): the time-limit extension record of amendment v6.2 (fields per e_attempt_schema_v1t).
real_attempt(): the real ORIGINAL attempt of ucal_out_1001 from the copied ledger (h3).
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
STEP2 = HERE.parent
FIX = STEP2 / "FIXTURES_P2D"
PLAN_SHA = "ce286e9e0736f684f5e6c3a8886abeab97a8dde6c52fb4862713ae868e03e2f2"
V62_NAME = "AMENDMENT_V62_TIMELIMIT_DRAFT_V2.md"


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def manifest():
    return json.loads((FIX / "FIXTURE_MANIFEST.json").read_bytes())


def restore(root):
    root = Path(root)
    out = {}
    for flat, item in manifest().items():
        raw = (FIX / flat).read_bytes()
        assert sha(raw) == item["sha256"], flat
        kind, rest = flat.split("__", 1)
        if kind == "ledger":
            path = root / "ledger" / Path(*rest.split("__"))
        elif kind == "entries":
            path = root / "entries" / Path(*rest.split("__"))
        elif kind == "plan":
            path = root / "plan" / rest
        else:
            path = root / rest
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(raw)
        out[item["source"]] = path
    return {"ledger": root / "ledger", "entries": root / "entries", "plan": root / "plan" / "ucal_plan.json",
            "excerpt": root / "plan" / "AMENDMENT_V6_ENTRY_EXCERPT_V2.md", "v62": root / V62_NAME,
            "failure": root / "entries" / "a4_s2u_ce286e9e_b1_e1" / "returned" / "ucal_out_1001" / "training"
                       / "prefix" / "failure_record.json", "root": root}


def extension(**change):
    import e_attempt_schema_v1t as sch
    o = sch.ORIGINAL
    record = {"schema": sch.SCHEMA_EXTENSION, "attempt_id": o["attempt_id"],
              "failure_record_sha256": o["failure_record_sha256"],
              "amendment_excerpt_sha256": sch.V62_EXCERPT_SHA256,
              "user_decision_verbatim": sch.V62_DECISION_VERBATIM, "decided_at_utc": "2026-11-15T07:41:00Z"}
    record.update(change)
    return record


def real_history(row_id="ucal_out_1001"):
    folder = FIX
    names = sorted((n for n in manifest() if n.startswith("ledger__ce286e9e__%s__h" % row_id)),
                   key=lambda n: int(n.rsplit("__h", 1)[1].split(".")[0]))
    return json.loads((folder / names[-1]).read_bytes())


def real_attempt():
    history = real_history()
    assert len(history["attempts"]) == 1
    return history["attempts"][0]


def plan_rows():
    plan = json.loads((FIX / "plan__ucal_plan.json").read_bytes())
    return {row["run_id"]: row for row in plan["rows"]}
