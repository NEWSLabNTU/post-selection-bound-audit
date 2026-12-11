# -*- coding: utf-8 -*-
"""accept_evidence_v2j (chain s2ej: amendment v6.4 cap; package 2j, 2026-11-19; PACKAGE2J_V64_CAP_DESIGN_V3.md section 3, design PASS CODEX_REVIEW_ATTEMPT64).
Derived from the frozen accept_evidence_v2i (19075342...) by P2J_BUILD_PARTS/derive_chain_s2ej.py.
Changes: chain s2ej names in the code body (common/gate/runner v26j, accept v17j, accept_evidence v2j, bindings v2j, executor v16j, finisher v1j, prepare_step2_v2d); supervisor v17i and remote v18i are byte copies under their own names; provenance comments unchanged; nothing else.
Predecessor text follows.

accept_evidence_v2i (chain s2ei: watchdog receipt budget; package 2i, 2026-11-17; PACKAGE2I_RECEIPT_BUDGET_DESIGN_V2.md section 2, design PASS CODEX_REVIEW_ATTEMPT57).
Derived from the frozen accept_evidence_v2f (e9abe2da...) by P2I_BUILD_PARTS/derive_chain_s2ei.py.
Changes: chain s2ei names in the code body (common/gate/runner v26i, accept v17i, accept_evidence v2i, bindings v2i, remote v18i, supervisor v17i, executor v16i, finisher v1i); provenance comments unchanged; nothing else.
Predecessor text follows.

accept_evidence_v2f (chain s2ef: batch-E launch fix; package 2f, 2026-11-16; PACKAGE2F_LAUNCH_FIX_DESIGN_V3.md section 2, design PASS CODEX_REVIEW_ATTEMPT42).
Derived from the frozen accept_evidence_v2c (104fd385..., chain s2ec, frozen) by P2F_BUILD_PARTS/derive_chain_s2ef.py.
Changes: chain s2ef names in the code body (common/gate/runner v26f, accept v17f, accept_evidence_v2f, executor v16f, bindings_s2_v2f, remote v18f); supervisor v17 unchanged (byte-identical copy beside this file); nothing else.
Predecessor text follows.

accept_evidence_v2c (chain s2ec: batch E under amendment v6.3; package 2e, 2026-11-16; PACKAGE2E_RUNCAP_DESIGN_V2.md section 3.2, design PASS CODEX_REVIEW_ATTEMPT40).
Derived from the frozen accept_evidence_v2 (6abff846..., chain s2e, frozen) by P2E_BUILD_PARTS/derive_chain_s2ec.py.
Changes: chain s2ec names in the code body (common/gate/runner v26c, accept v17c, accept_evidence_v2c, executor v16c, bindings_s2_v2c, prepare_step2_v2c); supervisor v17 and remote v18 unchanged (byte-identical copies beside this file); nothing else.
Predecessor text follows.

accept_evidence_v2 (chain s2e, batch E; package 2b, 2026-11-14; PACKAGE2B_DESIGN_ADDENDUM_V3.md section 7, design PASS CODEX_REVIEW_ATTEMPT20).
Derived from the frozen accept_evidence_v1 (53cdf02f..., chain s2, still serving the pre-U calibration batch) by
P2B_BUILD_PARTS/derive_chain_s2e.py. Changes: imports common v26 and remote v18; nothing else.
Predecessor text follows.

Local acceptance of the C7 evidence readback (package 2a; PACKAGE2_DESIGN_ADDENDUM_V2 section 3.3, design PASS
CODEX_REVIEW_ATTEMPT14; carry-forward items 4, 7).

verify_wire (runner v25): the remote v17 `task-evidence-readback` envelope must be canonical and name this plan, its
target batch, the terminal result SHA and launch SHA the plan pins; every returned file is decoded under its cap
(gzip, size-limited) and must equal the plan's stage-1 pin (size and SHA), for exactly the requested runs and paths
(artifacts v8 RETURNED_PATHS only). Transport success is never promoted to evidence acceptance.

write_entry (gate v25, after the policy write): per run, the content is judged by artifacts v8 alone:
- stage-1 COMPLETE -> complete_run_evidence(returned, spec, prereg, attempt, codec, checkpoint_sha256 = the stage-1
  observed SHA): ACCEPTED -> COMPLETE_ACCEPTED with its verified gate_inputs;
- stage-1 FAILED -> failed_run_evidence(returned, ..., with_recorder=True, checkpoint = the stage-1 observation, the SHA
  or None when observed absent, prefix_names = the stage-1 listing): ACCEPTED -> FAILED_ACCEPTED with its verified
  failure projection;
- anything else -> EVIDENCE_INCOMPLETE with the verifier's reason (one reread allowed; never a retrain).
The returned bytes, the summary (step2_entries_v1 SCHEMA_EVIDENCE) and the per-run verdicts are written once into
<entries>/<evidence entry>/; the gate then calls the ledger's stage2 transition with exactly these projections.
"""
from __future__ import annotations

import base64
import json
import zlib
from pathlib import Path

import a4_action_common_v26j as c
import a4_detached_remote_v18i as remote
from a4_action_wire_v3 import canonical, digest, instant, require

ACCEPT_STATUS = {"COMPLETE": "COMPLETE_ACCEPTED", "FAILED": "FAILED_ACCEPTED"}


def decode_gz(items, pins):
    """gzip evidence: exactly the pinned paths, size-limited decompression, original size and SHA equal to the pin."""
    require(isinstance(items, dict) and set(items) == set(pins), "returned evidence paths differ from the request")
    raw = {}
    for name, item in items.items():
        cap = remote.EVIDENCE_CAPS[name]
        c.exact(item, {"size_bytes", "sha256", "gzip_b64"}, "evidence pin")
        size = item["size_bytes"]
        require(type(size) is int and 0 <= size <= cap and size == pins[name]["size_bytes"]
                and item["sha256"] == pins[name]["sha256"], "evidence size/SHA differs from the stage-1 pin: " + name)
        inflater = zlib.decompressobj(16 + zlib.MAX_WBITS)
        data = inflater.decompress(base64.b64decode(item["gzip_b64"], validate=True), size + 1)
        require(inflater.eof and not inflater.unconsumed_tail and len(data) == size and digest(data) == item["sha256"],
                "evidence SHA, size or stream differs: " + name)
        raw[name] = data
    return raw


def verify_wire(raw, plan, plan_sha, target, target_plan, ssh_exit):
    value = json.loads(raw)
    require(raw == canonical(value) and value["schema"] == remote.WIRE_SCHEMA
            and value["entry"] == plan["entry"] and value["action"] == "task-evidence-readback"
            and value["plan_sha256"] == plan_sha and value["target"] == target, "evidence return identity differs")
    require(0 <= (instant(value["finished_at_utc"]) - instant(value["started_at_utc"])).total_seconds()
            <= c.transport_seconds(plan), "evidence transport interval differs")
    require(ssh_exit == 0 and value.get("outcome") == "EVIDENCE_RETURNED"
            and value.get("evidence_schema") == remote.EVIDENCE_SCHEMA, "evidence readback did not return evidence")
    payload = plan["payload"]
    require(value["terminal_sha256"] == payload["terminal_sha256"] and value["launch_sha256"] == payload["launch_sha256"],
            "evidence came from another terminal or launch")
    request = payload["evidence_files"]
    runs = value["run_evidence"]
    require(isinstance(runs, dict) and set(runs) == set(request), "evidence rows differ from the request")
    artifacts = {}
    for rid, items in runs.items():
        for name, data in decode_gz(items, request[rid]).items():
            artifacts[rid + "/" + name] = data
    return {"outcome": "EVIDENCE_RETURNED", "terminal_sha256": value["terminal_sha256"],
            "rows": sorted(runs)}, artifacts


def judge(rid, stage1_run, request, returned):
    """(status, failure, gate_inputs, reason) of one run from artifacts v8 alone."""
    import stabilization_artifacts_v8 as art
    spec, prereg, attempt, codec = (request["training"], request["preregistration_sha256"], request["attempt_id"],
                                    request.get("codec"))
    ckpt = stage1_run["checkpoint"]
    require(isinstance(ckpt, dict), rid + ": no stage-1 checkpoint observation (never hand-filled)")
    observed = ckpt["sha256"] if ckpt["present"] else None
    if stage1_run["status"] == "COMPLETE":
        result = art.complete_run_evidence(returned, spec, prereg, attempt, codec, checkpoint_sha256=observed)
        if result["status"] == "ACCEPTED":
            return "COMPLETE_ACCEPTED", None, result["gate_inputs"], None
    else:
        require(stage1_run["status"] == "FAILED", rid + ": evidence only for COMPLETE or FAILED")
        result = art.failed_run_evidence(returned, spec, prereg, attempt, codec, with_recorder=True,
                                         checkpoint=observed, prefix_names=stage1_run["prefix_names"])
        if result["status"] == "ACCEPTED":
            return "FAILED_ACCEPTED", result["failure"], None, None
    return "EVIDENCE_INCOMPLETE", None, None, result.get("reason")


def write_entry(evidence_result, plan, target_plan, name, entries_root, record, reread):
    """Write the evidence entry once and return {summary_sha256, runs {rid: {status, failure, gate_inputs}}}."""
    import step2_entries_v1 as E
    payload = plan["payload"]
    spec, requests, _ = c.task_config(target_plan)
    stage1, _, _ = E.load_stage1(entries_root, payload["stage1_entry"])
    folder = Path(entries_root) / name
    require(type(reread) is bool, "reread flag malformed")
    runs, verdicts = {}, {}
    for rid, pins in sorted(payload["evidence_files"].items()):
        returned = {}
        for path, pin in pins.items():
            data = (Path(record) / "RETURNED" / rid / path).read_bytes()
            require(len(data) == pin["size_bytes"] and digest(data) == pin["sha256"], "saved evidence differs: " + rid)
            returned[path] = data
            E.write_new(E.returned_path(folder, rid, path), data)
        status, failure, gate, reason = judge(rid, stage1["runs"][rid], requests[rid], returned)
        runs[rid] = {"attempt_id": requests[rid]["attempt_id"], "request_sha256": stage1["runs"][rid]["request_sha256"],
                     "status": status, "reason": reason, "returned": {p: v["sha256"] for p, v in pins.items()}}
        verdicts[rid] = {"status": status, "failure": failure, "gate_inputs": gate}
    summary = {"schema": E.SCHEMA_EVIDENCE, "entry": name, "stage1_entry": payload["stage1_entry"],
               "plan_sha256": stage1["plan_sha256"], "reread": reread, "runs": runs}
    s_sha = E.write_new(folder / E.EVIDENCE_NAME, E.dumps(E.check_evidence(summary)))
    E.write_new(folder / "VERDICTS.json", canonical(verdicts))
    return {"summary_sha256": s_sha, "runs": verdicts}
