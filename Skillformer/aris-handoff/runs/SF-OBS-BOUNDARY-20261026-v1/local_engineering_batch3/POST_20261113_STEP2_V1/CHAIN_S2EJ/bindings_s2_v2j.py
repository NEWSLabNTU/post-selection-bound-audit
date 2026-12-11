# -*- coding: utf-8 -*-
"""bindings_s2_v2j (chain s2ej: amendment v6.4 cap; package 2j, 2026-11-19; PACKAGE2J_V64_CAP_DESIGN_V3.md section 3, design PASS CODEX_REVIEW_ATTEMPT64).
Derived from the frozen bindings_s2_v2i (f4afa672...) by P2J_BUILD_PARTS/derive_chain_s2ej.py.
Changes: imports prepare_step2_v2d (design V2 NB2); chain s2ej names in the code body (common/gate/runner v26j, accept v17j, accept_evidence v2j, bindings v2j, executor v16j, finisher v1j, prepare_step2_v2d); supervisor v17i and remote v18i are byte copies under their own names; provenance comments unchanged; nothing else.
Predecessor text follows.

bindings_s2_v2i (chain s2ei: watchdog receipt budget; package 2i, 2026-11-17; PACKAGE2I_RECEIPT_BUDGET_DESIGN_V2.md section 2, design PASS CODEX_REVIEW_ATTEMPT57).
Derived from the frozen bindings_s2_v2f (56200d4b...) by P2I_BUILD_PARTS/derive_chain_s2ei.py.
Changes: chain s2ei names in the code body (common/gate/runner v26i, accept v17i, accept_evidence v2i, bindings v2i, remote v18i, supervisor v17i, executor v16i, finisher v1i); provenance comments unchanged; nothing else.
Predecessor text follows.

bindings_s2_v2f (chain s2ef: batch-E launch fix; package 2f, 2026-11-16; PACKAGE2F_LAUNCH_FIX_DESIGN_V3.md section 2, design PASS CODEX_REVIEW_ATTEMPT42).
Derived from the frozen bindings_s2_v2c (46f6ea8c..., chain s2ec, frozen) by P2F_BUILD_PARTS/derive_chain_s2ef.py.
Changes: chain s2ef names in the code body (common/gate/runner v26f, accept v17f, accept_evidence_v2f, executor v16f, bindings_s2_v2f, remote v18f); supervisor v17 unchanged (byte-identical copy beside this file); nothing else.
Predecessor text follows.

bindings_s2_v2c (chain s2ec: batch E under amendment v6.3; package 2e, 2026-11-16; PACKAGE2E_RUNCAP_DESIGN_V2.md section 3.2, design PASS CODEX_REVIEW_ATTEMPT40).
Derived from the frozen bindings_s2_v2 (f3d8f937..., chain s2e, frozen) by P2E_BUILD_PARTS/derive_chain_s2ec.py.
Changes: chain s2ec names in the code body (common/gate/runner v26c, accept v17c, accept_evidence_v2c, executor v16c, bindings_s2_v2c, prepare_step2_v2c); supervisor v17 and remote v18 unchanged (byte-identical copies beside this file); nothing else.
Predecessor text follows.

bindings_s2_v2 (chain s2e, batch E; package 2b, 2026-11-14; PACKAGE2B_DESIGN_ADDENDUM_V3.md section 7, design PASS CODEX_REVIEW_ATTEMPT20).
Derived from the frozen bindings_s2_v1 (2240fc66..., chain s2, still serving the pre-U calibration batch) by
P2B_BUILD_PARTS/derive_chain_s2e.py. Changes: common v26 and prepare_step2_v2 (a batch-E batch of one segment); the plan folder kind a4_s2e_plan; the launch request names the segment and max_parallel; nothing else.
Predecessor text follows.

Generate the bindings of one step-2 calibration batch (package 2a; design V2 sections 3.4, 3.5). Local only.

From a prepare config (prepare_step2_v1) and the batch window, writes into a NEW folder:
- PREP/: the generated files (plan folder, launch controls, PREPARE_MANIFEST.json, requests by SHA), byte-identical to
  prepare_step2_v1.build(config) (task_config re-runs it and compares);
- UPLOAD_PLAN_FINAL.json (a4_s2u_plan), UPLOAD_BUNDLE_FINAL.json (<entry>_bundle), LAUNCH_FINAL.json,
  READBACK_R1..R3_FINAL.json; every plan validated by common v25 validate_plan;
- one request document per action (*_REQUEST.md): the plan SHA, the required scopes word for word, limits and
  storage, and the reply instruction whose token binds the whole body (common v25 approval_token);
- the evidence plans (EVIDENCE_E<j>_FINAL.json) are made later by `evidence`, from the registered stage-1 entry: the
  terminal and launch SHAs, the stage-1 entry, and the stage-1 pins of the RETURNED_PATHS files of the listed runs.
No server action, no policy write, no approval record: the user approves each action separately.
usage: python -I -B bindings_s2_v1.py batch <config.json> <W_seconds> <out folder>
       python -I -B bindings_s2_v1.py evidence <bindings folder> <j> <stage1 entry> <run_id,...>
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import a4_action_common_v26j as c  # noqa: E402
from a4_action_wire_v3 import canonical, digest, new_file, require  # noqa: E402

UPLOAD_LIMITS = {"action_seconds": 120, "gate_overhead_seconds": 60, "output_bytes": None, "return_bytes": 2097152}
READBACK_LIMITS = {"action_seconds": 1800, "gate_overhead_seconds": 60, "output_bytes": None,
                   "return_bytes": c.BATCH_READBACK_MIN}
LAUNCH_RETURN = 62914560  # the reviewed 241 launch plans' return cap
EVIDENCE_LIMITS = {"action_seconds": 1800, "gate_overhead_seconds": 60, "output_bytes": None,
                   "return_bytes": c.EVIDENCE_WIRE_CAP}


def pin(path):
    path = Path(path).resolve()
    return {"path": str(path), "sha256": digest(path.read_bytes())}


def save(path, value):
    new_file(path, canonical(value) if not isinstance(value, bytes) else value)
    return pin(path)


def plan_doc(entry, action, root, limits, payload):
    return {"schema": c.PLAN_SCHEMA, "contract_id": c.CONTRACT, "status": "READY_FOR_SEPARATE_USER_APPROVAL",
            "entry": entry, "action": action, "remote_root": root, "chain_sha256": c.chain_pins(), "limits": limits,
            "payload": payload}


def request_doc(path, plan_pin, plan, scopes, extra):
    body = ["# Step-2 action request (one server action; contract %s)" % c.CONTRACT, "",
            "- entry: %s" % plan["entry"], "- action: %s" % plan["action"], "- plan SHA-256: %s" % plan_pin["sha256"],
            "- limits: %s" % json.dumps(plan["limits"], sort_keys=True), *("- " + line for line in extra), "",
            "Scopes (word for word):", *("- " + s for s in scopes), "",
            "Review: REVIEW_RESPONSE_SHA256 / REVIEW_REQUEST_SHA256 are filled in after the per-action review."]
    new_file(path, ("\n".join(body) + "\n").encode("utf-8"))
    return pin(path)


def batch(config_path, w_seconds, out):
    out = Path(out)
    require(not out.exists(), "the bindings folder exists already")
    import prepare_step2_v2d as prep
    config = json.loads(Path(config_path).read_bytes())
    files = prep.build(config)
    prep.write(files, out / "PREP")
    manifest = json.loads(files["PREPARE_MANIFEST.json"])
    entry = manifest["entry"]
    identity = c.task_identity(entry)
    config_pin = pin(config_path)
    plan_files = {name[5:]: {"path": str((out / "PREP" / name).resolve()), "sha256": digest(raw)}
                  for name, raw in files.items() if name.startswith("plan/")}
    task_files = {name[5:]: {"path": str((out / "PREP" / name).resolve()), "sha256": digest(raw)}
                  for name, raw in files.items() if name.startswith("task/")}
    bundle = c.bundle_files()
    up_plan = plan_doc(c.PLAN_ENTRY, "upload", c.path_for(c.WORK, c.PLAN_ENTRY), UPLOAD_LIMITS,
                       {"kind": "a4_s2e_plan", "files": plan_files})
    up_bundle = plan_doc(identity["bundle_entry"], "upload", identity["bundle_root"], UPLOAD_LIMITS,
                         {"kind": "a4_bundle", "files": bundle})
    spec = json.loads(files["task/task_spec.json"])
    runs = len(spec["runs"])
    t_max = max(json.loads(files["task/request_%s.json" % r["run_id"]])["limits"]["seconds"] for r in spec["runs"])
    template = c.template_launch()["payload"]
    launch = plan_doc(entry, "task-launch", identity["task_root"],
                      {"action_seconds": runs * (t_max + c.stage_guard()) + int(w_seconds),
                       "gate_overhead_seconds": 60, "output_bytes": c.batch_output_bytes(runs),
                       "return_bytes": LAUNCH_RETURN},
                      {"stage": c.STAGE, "bundle": {"entry": identity["bundle_entry"], "root": identity["bundle_root"],
                                                    "files": bundle},
                       "plan_folder": {"entry": c.PLAN_ENTRY, "root": c.path_for(c.WORK, c.PLAN_ENTRY),
                                       "files": plan_files},
                       "prepare": {"config": config_pin, "manifest_sha256": digest(files["PREPARE_MANIFEST.json"])},
                       "role_stores": template["role_stores"], "codec_task": template["codec_task"],
                       "files": task_files})
    pins = {}
    for name, plan in (("UPLOAD_PLAN", up_plan), ("UPLOAD_BUNDLE", up_bundle), ("LAUNCH", launch)):
        pins[name] = save(out / (name + "_FINAL.json"), plan)
        c.validate_plan(plan)
    for i in (1, 2, 3):
        rb = plan_doc(identity["readbacks"][i - 1], "task-readback", identity["task_root"], READBACK_LIMITS,
                      {"target_plan": pins["LAUNCH"], "target_entry": entry,
                       "target_plan_sha256": pins["LAUNCH"]["sha256"], "legacy": False, "proc_scope": c.PROC_SCOPE})
        pins["READBACK_R%d" % i] = save(out / ("READBACK_R%d_FINAL.json" % i), rb)
        c.validate_plan(rb)
    for name, pin_ in pins.items():
        plan = json.loads(Path(pin_["path"]).read_bytes())
        extra = []
        if name == "LAUNCH":
            extra = ["runs: %s" % ", ".join(r["run_id"] for r in spec["runs"]),
                     "segment %s; max_parallel %d; prepare manifest %s" % (manifest["segment"], spec["max_parallel"],
                                                                            digest(files["PREPARE_MANIFEST.json"]))]
        request_doc(out / (name + "_REQUEST.md"), pin_, plan, c.required_scopes(plan), extra)
    new_file(out / "BINDINGS_MANIFEST.json", canonical({"entry": entry, "plans": pins, "W_seconds": int(w_seconds),
                                                        "prepare_manifest_sha256": digest(files["PREPARE_MANIFEST.json"])}))
    return pins


def evidence(bindings, j, stage1_entry, run_ids, policy_path=None, entries_root=None):
    """EVIDENCE_E<j>_FINAL.json from the policy-registered stage-1 readback (terminal and launch SHAs) and its entry
    (stage-1 pins of the RETURNED_PATHS files of the listed runs)."""
    import step2_entries_v1 as E
    from stabilization_artifacts_v8 import RETURNED_PATHS
    bindings = Path(bindings)
    launch_pin = pin(bindings / "LAUNCH_FINAL.json")
    launch = json.loads(Path(launch_pin["path"]).read_bytes())
    identity = c.task_identity(launch["entry"])
    row = c.read_policy(Path(policy_path or c.LIVE_POLICY))[0].get(launch["entry"], {})
    terminal = row.get("terminal_by_readback") or {}
    require(terminal.get("readback_entry") == stage1_entry and terminal.get("outcome") == "COMPLETE",
            "the stage-1 readback is not registered as the batch's COMPLETE terminal")
    summary, _, _ = E.load_stage1(entries_root or c.ENTRIES_ROOT, stage1_entry)
    request = {}
    for rid in run_ids:
        pins = summary["runs"][rid]["pins"]
        request[rid] = {p: {"size_bytes": v["bytes"], "sha256": v["sha256"]} for p, v in pins.items()
                        if p in RETURNED_PATHS}
    plan = plan_doc(identity["evidence"][j - 1], "task-evidence-readback", identity["task_root"], EVIDENCE_LIMITS,
                    {"target_plan": launch_pin, "target_entry": launch["entry"],
                     "target_plan_sha256": launch_pin["sha256"], "stage1_entry": stage1_entry,
                     "terminal_sha256": terminal["terminal_sha256"],
                     "launch_sha256": (row.get("launch_result") or {})["launch_sha256"], "evidence_files": request})
    out = save(bindings / ("EVIDENCE_E%d_FINAL.json" % j), plan)
    c.validate_plan(plan)
    request_doc(bindings / ("EVIDENCE_E%d_REQUEST.md" % j), out, plan, c.required_scopes(plan), [])
    return out


def main(argv):
    if argv[:1] == ["batch"] and len(argv) == 4:
        print(json.dumps(batch(argv[1], int(argv[2]), argv[3]), indent=1))
        return 0
    if argv[:1] == ["evidence"] and len(argv) == 5:
        print(json.dumps(evidence(argv[1], int(argv[2]), argv[3], argv[4].split(",")), indent=1))
        return 0
    raise SystemExit(__doc__)


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
