# -*- coding: utf-8 -*-
"""Write E_B3/config.json: the batch-E Q1c batch b3 (1e-4 coverage, user decision 2026-11-14 "补 1e-4 覆盖"; after the
Q-a lock), on chain s2ei (package 2i; amendment v6.3: 36,000 s, v63 pin), prepare_step2_v2c schema. Derived from
E_B2/make_config_e_b2.py: chain s2ei path, the common v26i import, entry b3, segment Q1c, output E_B3/config.json;
nothing else."""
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
rows = sorted(plan["segments"]["Q1c"]["rows"], key=lambda r: (r["role"] == "joint", -r["learning_rate"], r["q"], r["seed"],
                                                              r["role"], r["head"]))
expiry = (datetime.now(timezone.utc) + timedelta(hours=96)).replace(microsecond=0)
config = {"schema": prep.CONFIG_SCHEMA, "template": b1["template"], "work_root": b1["work_root"],
          "entry": "a4_s2e_%s_b3" % hashlib.sha256(plan_path.read_bytes()).hexdigest()[:8],
          "limits": {"seconds": 36000, "output_bytes": c.RUN_OUTPUT_BYTES, "gpu_memory_cap_mib": 8192},
          "expires_at": expiry.isoformat(), "poll_seconds": 60, "max_admissions": 5, "max_parallel": 1,
          "plan": pin(plan_path),
          "u_local": {k: {"path": v["local_path"], "sha256": v["sha256"]} for k, v in mk_cfg["u_sources"].items()},
          "segment": "Q1c", "rows": [r["run_id"] for r in rows], "ledger_root": str(STEP2 / "LEDGER_S2"),
          "rulings": None, "joint_decision": None, "edet_inputs": None, "q1c_proceed": [],
          "v63": pin(STEP2 / "AMENDMENT_V63_E_RUNCAP_DRAFT_V2.md")}
out = STEP2 / "E_B3" / "config.json"
with out.open("xb") as h:
    h.write(canonical(config))
print(config["entry"], config["rows"], config["expires_at"], hashlib.sha256(out.read_bytes()).hexdigest())
