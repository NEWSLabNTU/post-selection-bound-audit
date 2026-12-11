# -*- coding: utf-8 -*-
"""Write E_B6/config.json: the first batch-E Q2a batch b6 on the frozen chain s2ej (package 2j; amendment v6.4 V2
e4c19638..., confirmed "确认 v6.4 e4c19638e528"), prepare_step2_v2d schema:
- rows: the first eight main rows of Q2a in DD5 D6 order (four head pairs; PACKAGE2J_V64_CAP_DESIGN_V3 section 5:
  eight main rows, then four main rows in two pairs followed by the three joint rows in a second batch);
- limits.seconds 64,800 with the `v64` pin (the v6.4 rule for 38,400-update non-E-det rows); max_parallel 1 (user
  decision 2026-11-14; the E-det release is 1, so two lanes are refused anyway);
- q1c_proceed: the user's proceed record for q1c_r_f_1e4_1003 (E_B3/Q1C_PROCEED_q1c_r_f_1e4_1003.json, 681e0aa9...);
- edet_inputs: the pinned Edet_Qa evidence (E_DET_QA/edet_inputs.json, the inputs that gave COMPLETE_VALID);
- expires_at: now + 167 h, inside the expiry band of P2J_SELF_CHECK_V1.md section 6 (later than launch + local hard
  538,655 s; the approval expiry = this + margin stays within 7 days of the approval reply).
Derived from E_B5/make_config_e_b5.py: chain s2ej and prepare v2d; nothing else of the b1-b5 template changes."""
import hashlib, json, sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
STEP2 = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(STEP2 / "CHAIN_S2EJ"), str(STEP2 / "P2J"), str(STEP2 / "P2B"), str(STEP2),
                str(STEP2.parent / "POST_20261110_FORMAL_CHAIN_V1")]
import s2_paths_v1
s2_paths_v1.setup()
import a4_action_common_v26j as c
import prepare_step2_v2d as prep
from formal_data_boundary_v3 import canonical
pin = lambda p: {"path": str(Path(p).resolve()), "sha256": hashlib.sha256(Path(p).read_bytes()).hexdigest()}
b5 = json.loads((STEP2 / "E_B5" / "config.json").read_bytes())
plan_path = Path(b5["plan"]["path"])
plan = json.loads(plan_path.read_bytes())
rows = sorted(plan["segments"]["Q2a"]["rows"], key=lambda r: (r["role"] == "joint", -r["learning_rate"], r["q"], r["seed"],
                                                              r["role"], r["head"]))[:8]
assert all(r["role"] != "joint" for r in rows)
edet_inputs = json.loads((STEP2 / "E_DET_QA" / "edet_inputs.json").read_bytes())
expiry = (datetime.now(timezone.utc) + timedelta(hours=167)).replace(microsecond=0)
config = {"schema": prep.CONFIG_SCHEMA, "template": b5["template"], "work_root": b5["work_root"],
          "entry": "a4_s2e_%s_b6" % hashlib.sha256(plan_path.read_bytes()).hexdigest()[:8],
          "limits": {"seconds": 64800, "output_bytes": c.RUN_OUTPUT_BYTES, "gpu_memory_cap_mib": 8192},
          "expires_at": expiry.isoformat(), "poll_seconds": 60, "max_admissions": 5, "max_parallel": 1,
          "plan": b5["plan"], "u_local": b5["u_local"],
          "segment": "Q2a", "rows": [r["run_id"] for r in rows], "ledger_root": b5["ledger_root"],
          "rulings": None, "joint_decision": None, "edet_inputs": edet_inputs,
          "q1c_proceed": [pin(STEP2 / "E_B3" / "Q1C_PROCEED_q1c_r_f_1e4_1003.json")],
          "v64": pin(STEP2 / "AMENDMENT_V64_E_RUNCAP_DRAFT_V2.md")}
assert set(config) == prep.CONFIG_KEYS and config["v64"]["sha256"] == c.V64_EXCERPT_SHA256
out = STEP2 / "E_B6" / "config.json"
with out.open("xb") as h:
    h.write(canonical(config))
print(config["entry"], config["rows"], config["expires_at"], hashlib.sha256(out.read_bytes()).hexdigest())
