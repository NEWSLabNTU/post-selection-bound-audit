# -*- coding: utf-8 -*-
"""Export one run's certified V0 prefix curve from the ORIGINAL diagnostic readback, for compute_u_v3 (step 2,
2026-11-13; local only: no SSH, no policy write; writes exactly one new output file).

Why a separate process: the original readback a4_diagb_readback_1109 belongs to the v23 chain (243 site) and is
classified in this original-site folder in its own process (classify_attempt_v1.original_in_own_process, round 3
item 1). Its outcome is UNRESOLVED; amendment v5.4 certifies its completion (original_certification_v1). This helper
runs exactly the reviewed path that amended_state's classification of the original readback runs:
  classify_attempt_v1.reverify(policy, original readback)  (re-runs the runner's acceptor on the saved stdout.bin and
  requires RETURNED/ to equal the verified artifact set), then, when the outcome is not COMPLETE,
  original_certification_v1.certified_acceptance(ctx)  (raises unless every certification condition holds).
It reads nothing else and decides nothing: it exports the run's verified row, its returned prefix_curve.json bytes,
the run's authenticated training request fields, and the original readback's pre-registered selection (the
"original 6 h screening" result kept for side-by-side disclosure, amendment v5 section 5.1).
usage: python -I -B u_original_curve_v1.py <policy json> <run id> <output json (new file)>
       (run from this folder only; called by compute_u_v3, which pins this file's SHA-256)
"""
from __future__ import annotations

import base64
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
SCHEMA = "skillformer_u_original_curve_export_v1"


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def main(argv):
    if len(argv) != 3:
        raise SystemExit(__doc__)
    policy_path, run_id, output = Path(argv[0]).resolve(), argv[1], Path(argv[2])
    if output.exists():
        raise SystemExit("output exists; choose a new file")
    import classify_attempt_v1 as classify
    if Path(classify.__file__).resolve().parent != HERE or HERE != classify.ORIGINAL_SITE.resolve():
        raise SystemExit("this helper runs only in the original-site folder with its own classifier")
    classify._IN_ORIGINAL_PROCESS = True  # the original-site process itself (as classify's own --original mode)
    entry = classify.READBACK_ORIGINAL
    ctx = classify.reverify(policy_path, entry)
    verified, artifacts, certified, record_sha = ctx["verified"], dict(ctx["artifacts"]), False, None
    if verified.get("outcome") != "COMPLETE":
        import original_certification_v1 as certification
        if certification.load_record() is None:
            raise SystemExit("the original readback is not COMPLETE and has no certification record")
        verified, files = certification.certified_acceptance(ctx)  # raises when any condition fails
        artifacts.update(files)
        certified, record_sha = True, sha(certification.RECORD.read_bytes())
    if verified.get("outcome") != "COMPLETE":
        raise SystemExit("the original readback is not an accepted or certified COMPLETE")
    row = (verified.get("runs") or {}).get(run_id)
    if not isinstance(row, dict):
        raise SystemExit("run not in the verified original readback: " + run_id)
    curve = artifacts.get(run_id + "/prefix_curve.json")
    if curve is None:
        raise SystemExit("no returned prefix curve for " + run_id)
    _, requests, _ = ctx["c"].task_config(ctx["target"])
    training = (requests.get(run_id) or {}).get("training") or {}
    out = {
        "schema": SCHEMA, "readback_entry": entry,
        "readback_summary_sha256": ctx["policy"][entry]["result_summary_sha256"],
        "readback_plan_sha256": ctx["policy"][entry]["plan"]["sha256"],
        "raw_outcome": ctx["verified"].get("outcome"), "outcome": verified["outcome"],
        "certified": certified, "certification_record_sha256": record_sha,
        "original_selection": verified.get("selection"), "eligible_for_u_as_accepted": verified.get("eligible_for_u"),
        "run_id": run_id,
        "row": {k: row.get(k) for k in ("class", "gate", "validations", "evidence_sha256")},
        "row_has_evidence_failure": "evidence_failure" in row,
        "curve_sha256": sha(curve), "curve_b64": base64.b64encode(curve).decode("ascii"),
        "request_training": {k: training.get(k) for k in ("diagnostic_variant", "head", "seed", "learning_rate")},
        "helper_sha256": sha(Path(__file__).resolve().read_bytes()),
    }
    with open(output, "xb") as stream:
        stream.write((json.dumps(out, sort_keys=True, separators=(",", ":"), ensure_ascii=True, allow_nan=False)
                      + "\n").encode("ascii"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
