# -*- coding: utf-8 -*-
"""Build FIXTURES_P2D (flat; the test runner uploads one folder level, files <= 4 MiB): byte copies of the real
calibration ledger ce286e9e, the r1 stage-1 summary, the e1 evidence summary and the out_1001 failure record, the real
calibration plan and its excerpt, and the confirmed amendment v6.2 V2 text; FIXTURE_MANIFEST.json maps each flat name
to its original relative path and SHA-256. Tests rebuild the nested layout in a temporary folder."""
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
STEP2 = HERE.parent
OUT = STEP2 / "FIXTURES_P2D"
SOURCES = {"plan__ucal_plan.json": "CAL_B1/bindings/PREP/plan/ucal_plan.json",
           "plan__AMENDMENT_V6_ENTRY_EXCERPT_V2.md": "CAL_B1/bindings/PREP/plan/AMENDMENT_V6_ENTRY_EXCERPT_V2.md",
           "v62__AMENDMENT_V62_TIMELIMIT_DRAFT_V2.md": "AMENDMENT_V62_TIMELIMIT_DRAFT_V2.md",
           "entries__a4_s2u_ce286e9e_b1_r1__STAGE1_SUMMARY.json":
               "ENTRIES_S2/a4_s2u_ce286e9e_b1_r1/STAGE1_SUMMARY.json",
           "entries__a4_s2u_ce286e9e_b1_e1__EVIDENCE_SUMMARY.json":
               "ENTRIES_S2/a4_s2u_ce286e9e_b1_e1/EVIDENCE_SUMMARY.json",
           "entries__a4_s2u_ce286e9e_b1_e1__returned__ucal_out_1001__training__prefix__failure_record.json":
               "ENTRIES_S2/a4_s2u_ce286e9e_b1_e1/returned/ucal_out_1001/training/prefix/failure_record.json"}
for path in sorted((STEP2 / "LEDGER_S2" / "ce286e9e").rglob("*.json")):
    rel = path.relative_to(STEP2).as_posix()
    SOURCES["ledger__" + "__".join(path.relative_to(STEP2 / "LEDGER_S2").parts)] = rel
if OUT.exists():
    sys.exit("FIXTURES_P2D exists already")
OUT.mkdir()
manifest = {}
for flat, rel in sorted(SOURCES.items()):
    raw = (STEP2 / rel).read_bytes()
    assert len(raw) <= 4 << 20, rel
    (OUT / flat).write_bytes(raw)
    manifest[flat] = {"source": rel, "sha256": hashlib.sha256(raw).hexdigest()}
(OUT / "FIXTURE_MANIFEST.json").write_bytes(json.dumps(manifest, sort_keys=True, indent=1).encode() + b"\n")
print(len(manifest), "files")
