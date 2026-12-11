import hashlib, json, sys
from pathlib import Path
STEP2 = Path(r"D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261113_STEP2_V1")
sys.path[:0] = [str(STEP2 / "P2D"), str(STEP2), str(STEP2.parent / "POST_20261110_FORMAL_CHAIN_V1")]
import s2_paths_v1
s2_paths_v1.setup()
from formal_data_boundary_v3 import canonical
import e_attempt_schema_v1t as sch
b1 = json.loads((STEP2 / "CAL_B1" / "config.json").read_bytes())
def pin(p):
    p = Path(p)
    return {"path": str(p), "sha256": hashlib.sha256(p.read_bytes()).hexdigest()}
o = sch.ORIGINAL
ext = {"schema": sch.SCHEMA_EXTENSION, "attempt_id": o["attempt_id"], "failure_record_sha256": o["failure_record_sha256"],
       "amendment_excerpt_sha256": sch.V62_EXCERPT_SHA256, "user_decision_verbatim": sch.V62_DECISION_VERBATIM,
       "decided_at_utc": "2026-11-15T02:40:00Z"}
config = dict(b1, entry="a4_s2u_ce286e9e_b2", expires_at="2026-11-19T04:00:00+00:00",
              limits=dict(b1["limits"], seconds=36000),
              continuation={"ledger_root": str(STEP2 / "LEDGER_S2"),
                            "rows": ["ucal_out_1001", "ucal_out_1002", "ucal_out_1003"],
                            "rulings": {"ucal_out_1001": {o["attempt_id"]: ext}}},
              v62=pin(STEP2 / "AMENDMENT_V62_TIMELIMIT_DRAFT_V2.md"), entries_root=str(STEP2 / "ENTRIES_S2"))
out = STEP2 / "CAL_B2" / "config.json"
with out.open("xb") as h:
    h.write(canonical(config))
print(hashlib.sha256(out.read_bytes()).hexdigest())
