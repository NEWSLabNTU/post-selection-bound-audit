# -*- coding: utf-8 -*-
"""Write E_B5/config.json: the batch-E E-det solo batch b5 (segment Edet_Qa, the locked path of the Q-a lock; row
edet_solo alone at max_parallel 1, the composition rule of e_roster_v2.check_edet_batch), on the frozen chain s2ei
with prepare_step2_v2c, after the pair batch b4 ended (r1 READBACK_PASS, both rows stage 1). E-det is outside amendments v6.3 and v6.4: limits.seconds 21,600 (the
general cap, the most the rule allows), v63 null. PACKAGE2B_DESIGN_ADDENDUM_V3 stage-2 order: the pair batch first,
then the solo batch (b5, generated after the pair), then C7 for all three, then the triple state.
Derived from E_B4/make_config_e_b4.py: entry b5, the solo row, max_parallel 1, output E_B5/config.json; nothing else.
(E_B4 text above: derived from E_B3/make_config_e_b3.py: entry b4, segment Edet_Qa, the two pair rows, max_parallel 2,
21,600 s, v63 null.)"""
import hashlib, json, sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
STEP2 = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(STEP2 / "CHAIN_S2EI"), str(STEP2 / "P2E"), str(STEP2 / "P2B"), str(STEP2),
                str(STEP2.parent / "POST_20261110_FORMAL_CHAIN_V1")]
import s2_paths_v1
s2_paths_v1.setup()
import a4_action_common_v26i as c
import prepare_step2_v2c as prep
from formal_data_boundary_v3 import canonical
pin = lambda p: {"path": str(Path(p).resolve()), "sha256": hashlib.sha256(Path(p).read_bytes()).hexdigest()}
b1 = json.loads((STEP2 / "CAL_B1" / "config.json").read_bytes())
plan_path = STEP2 / "E_PLAN_20261116" / "plan_out" / "e_plan.json"
plan = json.loads(plan_path.read_bytes())
mk_cfg = json.loads((STEP2 / "E_PLAN_20261116" / "make_e_plan_config.json").read_bytes())
roles = {r["role"]: r for r in plan["segments"]["Edet_Qa"]["rows"]}
rows = [roles["edet_solo"]]
expiry = (datetime.now(timezone.utc) + timedelta(hours=96)).replace(microsecond=0)
config = {"schema": prep.CONFIG_SCHEMA, "template": b1["template"], "work_root": b1["work_root"],
          "entry": "a4_s2e_%s_b5" % hashlib.sha256(plan_path.read_bytes()).hexdigest()[:8],
          "limits": {"seconds": 21600, "output_bytes": c.RUN_OUTPUT_BYTES, "gpu_memory_cap_mib": 8192},
          "expires_at": expiry.isoformat(), "poll_seconds": 60, "max_admissions": 5, "max_parallel": 1,
          "plan": pin(plan_path),
          "u_local": {k: {"path": v["local_path"], "sha256": v["sha256"]} for k, v in mk_cfg["u_sources"].items()},
          "segment": "Edet_Qa", "rows": [r["run_id"] for r in rows], "ledger_root": str(STEP2 / "LEDGER_S2"),
          "rulings": None, "joint_decision": None, "edet_inputs": None, "q1c_proceed": [],
          "v63": None}
out = STEP2 / "E_B5" / "config.json"
with out.open("xb") as h:
    h.write(canonical(config))
print(config["entry"], config["rows"], config["expires_at"], hashlib.sha256(out.read_bytes()).hexdigest())
