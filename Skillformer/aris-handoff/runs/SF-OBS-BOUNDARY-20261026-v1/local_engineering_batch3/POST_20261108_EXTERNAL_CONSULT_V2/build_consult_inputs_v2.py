# -*- coding: utf-8 -*-
"""Build the derived inputs for the 2026-11-08 cross-family consultation (read-only on the sources).

- PREREG_EXCERPT_V2.json: the current preregistration's locked heads, the confirmatory C1 delta rule, the search grid,
  training/optimizer/scheduler/nonfinite/initialization/U/validation rules, retry and A4 pilot notes.
- R3_LOSS_COMPACT_V1.csv: run 3 per-update loss and LR, every 10th update plus every update from 5,600 on.
- R2_ZEROED_EXCERPT_V1.jsonl: run 2 overflow (zeroed) events, the first 30, every 50th and the last 30.
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
BATCH = HERE.parent
pre = json.loads((ROOT / "config/preregistration.json").read_bytes())
u = pre["unresolved"]
excerpt = {
    "source": "aris-handoff/config/preregistration.json (current SHA-256 0fa06289...)",
    "locked_core.heads": pre["locked_core"]["heads"], "locked_core.q": pre["locked_core"]["q"],
    "search_grid_each_head_and_equal_budget": u["search_grid_each_head_and_equal_budget"],
    "training_updates_optimizer_scheduler_precision": u["training_updates_optimizer_scheduler_precision"],
    "formal_compute_job_time_storage_retry_limits": u["formal_compute_job_time_storage_retry_limits"],
    "reduced_q_confirmatory_contrasts_and_multiplicity": u["reduced_q_confirmatory_contrasts_and_multiplicity"],
    "codec_ids_and_replication_design": u["codec_ids_and_replication_design"],
}
for k, v in pre.items():
    if isinstance(v, dict) and "A4_calibration_pilot" in v:
        excerpt[k + ".A4_calibration_pilot"] = v["A4_calibration_pilot"]
(HERE / "PREREG_EXCERPT_V2.json").write_bytes(json.dumps(excerpt, indent=1, ensure_ascii=False).encode("utf-8"))

R3 = BATCH / "POST_20261108_STABILIZED_DEPLOY_V1/A4_ACTIONS/a4_raw_readback_20261108_v1/ATTEMPT1/RETURNED"
fail = json.loads((R3 / "training/prefix/failure_record.json").read_bytes())
lines = ["update,loss,learning_rate_used"]
for x in fail["losses"]:
    if x["update"] % 10 == 0 or x["update"] >= 5600:
        lines.append("%d,%.6g,%.6g" % (x["update"], x["loss"], x["learning_rate_used"]))
(HERE / "R3_LOSS_COMPACT_V1.csv").write_bytes(("\n".join(lines) + "\n").encode("utf-8"))

R2 = BATCH / "POST_20261107_RAW_REPLAY_DIAG_V1/A4_ACTIONS/a4_raw_readback_20261107_v1/ATTEMPT2/RETURNED"
rows = (R2 / "training/gradient_norm_zeroed.jsonl").read_text(encoding="utf-8").splitlines()
keep = [r for i, r in enumerate(rows) if i < 30 or i >= len(rows) - 30 or i % 50 == 0]
(HERE / "R2_ZEROED_EXCERPT_V1.jsonl").write_bytes(("\n".join(keep) + "\n").encode("utf-8"))
print(len(lines) - 1, len(keep))
