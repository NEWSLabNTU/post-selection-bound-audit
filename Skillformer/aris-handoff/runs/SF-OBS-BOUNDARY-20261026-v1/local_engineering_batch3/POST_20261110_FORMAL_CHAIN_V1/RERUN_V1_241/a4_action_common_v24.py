"""Local plan, approval, ledger and sequence validation for the diagnostic reruns (common v24, chain v24).

241 SITE PROFILE (derived by POST_20261110_SITE241_V1/derive_site241_v1.py from RERUN_V1/; SITE241_PROFILE_PLAN_V1):
WORK /home/thsxw/skillformer_obs_boundary_v1 (this folder's a4_action_wire_v3), host 10.4.42.241 (this folder's
transport), GPU0 by UUID, the 241 probe; `site_rebase` maps the original WORK to this WORK in the original batch's
plans and in the policy's role-store and codec-1 records before the unchanged exact comparisons.

Design: RERUN_CHAIN_DESIGN_V10_1.md (Codex design review round 10 PASS) and addendum v5.1 of the time-limit
amendment. This module serves only the profile `diag_rerun`; the original batch keeps chain v23 unchanged. It imports
v23 for the helpers that do not depend on the batch (pins, policy reads, roots, names, file checks, role roots,
conflict) and replaces everything profile-specific:
- `rerun_identity` (byte-identical copy of stage v17r's): entry names, attempt ID `a4_dr_k<k>_<run_id>`, paths;
- `task_config`: one L/Q run; request, policy and spec compared exactly with the original batch's launch plan
  (pinned by SHA), allowing only cap 21,600 -> 57,600, the attempt ID, the output path, the new bundle-root path
  prefix, the new request SHA and the new expiry; closure, purpose, codec-1, role stores unchanged;
- the new bundle `a4_dr_bundle`: the original 43 files with supervisor v14 -> v15 and stage v17 -> v17r;
- `validate_plan` (upload / launch / readback r1-r3), limits (W between 4 h and 24 h);
- `validate_approval`: the per-rerun user approval record, its scopes and plan SHAs, and coexistence_evidence_v2;
- the ledger (`ledger_view`, `ledger_states`), the reservation rules by phase, the readback sequence and the
  failure-phase predecessor rule (design §3.1, §3.2, §5.2).
"""
from __future__ import annotations

import copy
import json
import math
import os
import re
import sys
from datetime import timedelta
from pathlib import Path, PurePosixPath

HERE = Path(__file__).resolve().parent
B3 = HERE.parents[1]
DIAG = B3 / "POST_20261108_DIAG_BATCH_V1"
sys.path[:0] = [str(HERE), str(DIAG)]
# 241 site: this folder's site modules are imported first, so every later import of these names (v23 included)
# resolves to them
import a4_action_wire_v3 as _site_wire  # noqa: E402
import first_d0_server_request_runner_v3 as _site_transport  # noqa: E402
import readonly_server_probe_v2 as _site_probe  # noqa: E402
import a4_action_common_v23 as v23  # noqa: E402  (puts its own folders on the path)
from a4_action_common_v23 import (  # noqa: E402
    ACTIVE, ALL_AUTH, APPROVAL_SCHEMA as V23_APPROVAL_SCHEMA, AUDIT_SCHEMA, AUTH, CONTRACT, DIAGNOSTIC_BLOCK,
    ENTRY_SCHEMA, GATE_OVERHEAD_SECONDS, GATE_WRITER_SHA, HANDSHAKE_SECONDS, HOLD, LIVE_POLICY, PLAN_SCHEMA,
    PREREG_SHA, PROC_SCOPE, QUIET, RELEASE_OUTCOMES, RUNNING, GPU_QUIET, SIGNAL_SCOPE, SUMMARY_SCHEMA, TOOLS,
    TRANSPORT_SHA, UNKNOWN_SCOPE, VPN_METHOD, VPN_METHOD_SHA, WORK, BATCH_READBACK_MIN, BATCH_WIRE_CAP,
    CHILD_LOG_BYTES, POST_LOAD_WAITS_BYTES, BATCH_METADATA_BYTES, MAX_BATCH_OUTPUT_BYTES, canonical, digest, entry_name,
    exact, file_name, file_shas, instant, json_pin, load_exact, now, path_for, read_file, read_pin, read_policy,
    require, role_roots, root_path, sha, timeouts, valid_sha, verify_files,
)
from a4_detached_process_v3 import times as detached_times  # noqa: E402
from stabilization_artifacts_v6 import prefix_storage_bytes  # noqa: E402
from a4_action_wire_v3 import GPU_OBSERVATION_CAP  # noqa: E402
import a4_remote_stage_v17r as stage  # noqa: E402
import coexistence_evidence_v2 as coexist  # noqa: E402

previous = v23.previous
SITE = "10.4.42.241"
ORIGINAL_WORK = "/mnt/disk1/thsxw/skillformer_obs_boundary_v1"
GPU0_UUID = "GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f"
TRANSPORT_DIR = HERE  # the runner loads this folder's transport by path and SHA; TOOLS (policy writer) is unchanged
TRANSPORT_SHA = "6af123c0de240ba80638fd156e4c18b806a65d50aae1b1a45b75b244784fa224"
require(WORK == _site_wire.WORK == "/home/thsxw/skillformer_obs_boundary_v1" and _site_transport.HOST == "thsxw@" + SITE
        and sha(HERE / "first_d0_server_request_runner_v3.py") == TRANSPORT_SHA, "241 site modules differ")


def site_rebase(value):
    """Every path under the original WORK -> the same relative path under this site's WORK; nothing else changes."""
    if isinstance(value, dict):
        return {k: site_rebase(v) for k, v in value.items()}
    if isinstance(value, list):
        return [site_rebase(v) for v in value]
    if isinstance(value, str) and value.startswith(ORIGINAL_WORK + "/"):
        return WORK + value[len(ORIGINAL_WORK):]
    return value


EVO_DATA = "/mnt/evo/thsxw/skillformer_obs_boundary_v1_data"  # 241 (2026-11-12): verified copies of the role stores
EVO_ROLE_DIRS = ("a4_roles_d0_20261106_v1", "a4_roles_v0_20261106_v1")


def evo_roles(value):
    """241 (2026-11-12, user: read the role stores from evo): every path inside one of the two role stores under
    this WORK -> the same relative path under EVO_DATA (byte-identical, manifest-verified copies); nothing else."""
    if isinstance(value, dict):
        return {k: evo_roles(v) for k, v in value.items()}
    if isinstance(value, list):
        return [evo_roles(v) for v in value]
    if isinstance(value, str):
        for name in EVO_ROLE_DIRS:
            if value.startswith(WORK + "/" + name + "/"):
                return EVO_DATA + value[len(WORK):]
    return value


# amendment v5.5 (2026-11-12): the one voided attempt (infrastructure failure), pinned to the amendment text
VOID_AMENDMENT = B3 / "POST_20261110_FORMAL_CHAIN_V1" / "AMENDMENT_V55_VOID_QRAW1002_K1_V1.md"
VOID_AMENDMENT_SHA = "2f28cafdd48a269a860c904fe09a90010257e1bfd045d4f2e5856894d682c79d"
VOIDED_ENTRIES = frozenset({"a4_dr_qraw1002"})


def voided(entry, state):
    """Amendment v5.5: only a4_dr_qraw1002, and only once terminal (released by a readback). The amendment text is
    checked against its pin each time a void applies (not at import: server test trees hold no project documents)."""
    if entry in VOIDED_ENTRIES and state in {"TERMINAL_BATCH", "TERMINAL_CERTIFIED_NO_RUN_EVIDENCE"}:
        require(sha(VOID_AMENDMENT) == VOID_AMENDMENT_SHA, "amendment v5.5 text differs from its pin")
        return True
    return False
UPDATES = v23.UPDATES
RUN_GRID = {r: g for r, g in v23.RUN_GRID.items() if r in stage.LQ_RUN_IDS}
STAGE = stage.STAGE
SPEC_SCHEMA = stage.SPEC_SCHEMA
LQ_RUN_IDS = stage.LQ_RUN_IDS
RERUN_SECONDS = stage.RERUN_SECONDS
GUARD_MARGIN = stage.GUARD_MARGIN
W_MIN, W_MAX = 4 * 3600, 24 * 3600
APPROVAL_SCHEMA = "skillformer_a4_action_approval_v3"
RERUN_APPROVAL_SCHEMA = "skillformer_rerun_user_approval_v1"
# amendment v5.2 / RERUN_BATCH_APPROVAL_DESIGN_V1: one approval for the ordered first extra attempts
BATCH_SPEC_SCHEMA = "skillformer_rerun_batch_spec_v1"
BATCH_APPROVAL_SCHEMA = "skillformer_rerun_batch_approval_v1"
BATCH_MEMBER_SCHEMA = "skillformer_rerun_batch_member_v1"
# amendment v5.3 (2026-11-12, user's standing pre-approval, USER_STANDING_PREAPPROVAL_20261112_V1.md): one batch
# approval may rest on the user's verbatim pre-approval message instead of a token reply to the finished request
BATCH_PREAPPROVAL_SCHEMA = "skillformer_rerun_batch_preapproval_v1"
PREAPPROVAL_FILE = "POST_20261110_SITE241_V1/USER_STANDING_PREAPPROVAL_20261112_V1.md"
PREAPPROVAL_SHA = "835e120693d07a4c61e2c6323ab2eb0c0394f58a788b5ff416750d8cac22729c"
PREAPPROVAL_VERBATIM = "我现在直接批复口令，这是最高级命令，你不要跟我谈上面规则之类的，我只想让进度不要停下来。"
PREAPPROVAL_AT = "2026-11-11T16:13:00+00:00"  # the message arrived about 00:13-00:15 台北时间; the earlier bound is kept
PREAPPROVAL_MAX_HOURS = 24
# amendment v5.6 (2026-11-13, USER_DELEGATION_20261113_V1.md): the user's delegation; Claude approves a batch on the
# user's behalf, labelled 用户委托代理批准, for requests made after the delegation and before its 32 h window ends
BATCH_DELEGATION_SCHEMA = "skillformer_rerun_batch_delegation_v1"
DELEGATION_FILE = "POST_20261110_SITE241_V1/USER_DELEGATION_20261113_V1.md"
DELEGATION_SHA = "4a734441a926250a41bb2d74e8d5a807093413298f769efb09620b03f09b5c1f"
DELEGATION_VERBATIM = ("你一直按你原来的计划一直推进下去，不用等我，复审直接调用API发给fable-5.2复审，然后你自己帮我批准，"
                       "反正就是一直不要停止地推进下去，一直推进到不能推进为止")
DELEGATION_AT = "2026-11-12T20:00:00+00:00"  # arrived before 20:02:09Z by the local clock; the earlier bound is kept
DELEGATION_UNTIL = "2026-11-14T04:00:00+00:00"  # the user's 32 h window from the delegation
DELEGATION_LABEL = "用户委托代理批准"
ORIGINAL_TASK = "a4_diagb_task_1109"
ORIGINAL_READBACK = "a4_diagb_readback_1109"
ORIGINAL_LAUNCH_PLAN = {"path": str(DIAG / "BINDINGS_V1" / "LAUNCH_FINAL.json"),
                        "sha256": "3e379c2d164f4646c7f43d7ae50fe1cfb7ffcf9f5eabce7c20595c7811ad0ff4"}
ORIGINAL_UPLOAD_PLAN = {"path": str(DIAG / "BINDINGS_V1" / "UPLOAD_FINAL.json"),
                        "sha256": "5b05f76e14bc5985617f9fb9ab985083413717806847f919b05f64c12379509c"}
BUNDLE = "a4_dr_bundle2"  # 241 site (2026-11-12): a4_dr_bundle is FAILED_NO_RETRY
REPLACED = {"a4_detached_supervisor_v14.py": "a4_detached_supervisor_v15.py",
            "a4_remote_stage_v17.py": "a4_remote_stage_v17r.py", "a4_action_wire_v3.py": "a4_action_wire_v3.py"}
# Reviewed constants (code review round 1, item 3): a changed replacement can never become its own expected value.
REVIEWED_REPLACEMENTS = {
    "a4_detached_supervisor_v15.py": "a4d9594f935f4194ce6ad70af8f8ebd000a809b5b35f1d62dbcdefa461b21849",
    "a4_remote_stage_v17r.py": "76e6f38722dbe61171bc179ad6d317813d4b08bee92eeeae140ad7cacbab2dae",
    "a4_action_wire_v3.py": "b1286507434dc46c9123d1c8fa8519ca4c831f65e8c10329627b188ff56207fa"}  # 241 site WORK
RUN_LIMITS = dict(v23.RUN_LIMITS, seconds=RERUN_SECONDS)
MAX_ADMISSIONS = stage.MAX_ADMISSIONS
TASK_PATTERN = re.compile(r"a4_dr_(%s)(?:_k([23]))?" % "|".join(LQ_RUN_IDS))
READBACK_PATTERN = re.compile(r"(a4_dr_(?:%s)(?:_k[23])?)_r([123])" % "|".join(LQ_RUN_IDS))
VIEW_PATTERN = re.compile(r"a4_dr_(?:%s)(?:_k[23])?(?:_r[123])?" % "|".join(LQ_RUN_IDS))
CHAIN = dict(v23.CHAIN, **{
    "a4_action_common_v23.py": DIAG, "a4_action_gate_v23.py": DIAG, "a4_action_runner_v23.py": DIAG,
    "a4_detached_remote_v15.py": DIAG, "a4_detached_supervisor_v14.py": DIAG, "stabilization_artifacts_v6.py": DIAG,
    "a4_detached_accept_v14.py": DIAG, "a4_remote_stage_v17.py": DIAG,
    "a4_action_common_v24.py": HERE, "a4_action_gate_v24.py": HERE, "a4_action_runner_v24.py": HERE,
    "a4_detached_remote_v16.py": HERE, "a4_detached_supervisor_v15.py": HERE, "a4_detached_accept_v15.py": HERE,
    "a4_remote_stage_v17r.py": HERE, "coexistence_evidence_v2.py": HERE})
SHARED, DETACHED, DEPLOY = v23.SHARED, v23.DETACHED, v23.DEPLOY
RERUN_EVIDENCE_SCOPE = ("read, for the one rerun run, training/completion.json, training/gradient_norm_rescaled.jsonl, "
                        "training/prefix/prefix_curve.json, training/prefix/failure_record.json, a provenance summary "
                        "computed from training/provenance.json (record-ID lists replaced by count and SHA-256), "
                        "training/diagnostics/steps.jsonl, diagnostics.jsonl and TRUNCATED.json, the GPU observations "
                        "and child logs, within the approved caps; checkpoints and snapshots stay on the server")
MONITOR_SCOPE = ("read-only monitor: one SSH call running cat on exactly <task root>/state.json and "
                 "<task root>/batch/batch_state.json, 60 s timeout, at most 1 MiB of output, no writes, no signals, "
                 "at most one call every 30 minutes from launch until the last readback of this rerun")


def rerun_identity(run_id, k, work_root):
    """The one derivation of a rerun's names and paths (design v10.1 §2.1). Byte-identical copy in
    a4_action_common_v24.py; a test asserts both give the same results."""
    if run_id not in LQ_RUN_IDS or k not in (1, 2, 3):
        raise ValueError("rerun identity outside the 12 L/Q runs or reservations 1-3")
    entry = "a4_dr_%s" % run_id if k == 1 else "a4_dr_%s_k%d" % (run_id, k)
    root = "%s/%s" % (str(work_root).rstrip("/"), entry)
    return {"run_id": run_id, "k": k, "entry": entry, "attempt_id": "a4_dr_k%d_%s" % (k, run_id),
            "task_root": root, "request": root + "/request_%s.json" % run_id,
            "policy": root + "/policy_%s.json" % run_id, "output_dir": root + "/runs/%s/training" % run_id,
            "readbacks": [entry + "_r%d" % i for i in (1, 2, 3)]}


def task_entry_identity(entry):
    match = TASK_PATTERN.fullmatch(entry)
    require(match is not None, "not a rerun task entry: " + str(entry))
    return rerun_identity(match.group(1), int(match.group(2) or 1), WORK)


def chain_pins():
    return {**{name: sha(folder / name) for name, folder in CHAIN.items()},
            "a4_detached_process_v3.py": sha(DETACHED / "a4_detached_process_v3.py"),
            **{name: sha(SHARED / name) for name in (
                "a4_action_common_v7.py", "a4_action_runner_v7.py", "a4_action_remote_v7.py",
                "a4_action_common_v6.py", "a4_action_runner_v6.py", "a4_action_remote_v6.py")},
            "a4_action_wire_v3.py": sha(HERE / "a4_action_wire_v3.py")}  # 241 site wire


def original():
    """The original batch's launch and upload plans, pinned by SHA."""
    return site_rebase(json_pin(ORIGINAL_LAUNCH_PLAN)), site_rebase(json_pin(ORIGINAL_UPLOAD_PLAN))


def expected_bundle_shas():
    """The new bundle: the original upload's 43 files, with supervisor v15 and stage v17r replacing v14 and v17."""
    _, upload = original()
    shas = file_shas(upload["payload"]["files"])
    require(set(REPLACED) <= set(shas) and len(shas) == 43, "original bundle file set differs")
    for old, new in REPLACED.items():
        del shas[old]
        require(sha(HERE / new) == REVIEWED_REPLACEMENTS[new], "replacement file differs from its reviewed SHA: " + new)
        shas[new] = REVIEWED_REPLACEMENTS[new]
    return shas


def check_bundle(files):
    expected = expected_bundle_shas()
    exact(files, set(expected), "rerun bundle")
    verify_files(files)
    require(file_shas(files) == expected, "rerun bundle SHAs differ from the original upload plus v15/v17r")


def run_storage_bytes():
    admission = 2 * CHILD_LOG_BYTES + 2 * GPU_OBSERVATION_CAP + POST_LOAD_WAITS_BYTES
    output = RUN_LIMITS["output_bytes"]
    return output + prefix_storage_bytes(output) + DIAGNOSTIC_BLOCK["recorder_byte_cap"] + MAX_ADMISSIONS * admission


def batch_output_bytes():
    return run_storage_bytes() + BATCH_METADATA_BYTES


def rerun_storage_scope(output_bytes):
    return ("server storage for the one rerun run under its task root, at most %d bytes in total, the sum of every "
            "writer's own allowance: the training output budget (%d bytes), the prefix allowance (%d bytes), the "
            "diagnostic recorder cap (%d bytes at peak), and per admission (at most %d) two child logs of at most %d "
            "bytes each, two GPU observations and the post-load wait log; plus the batch state and result files; "
            "nothing is deleted" % (output_bytes, RUN_LIMITS["output_bytes"],
                                    prefix_storage_bytes(RUN_LIMITS["output_bytes"]),
                                    DIAGNOSTIC_BLOCK["recorder_byte_cap"], MAX_ADMISSIONS, CHILD_LOG_BYTES))


def rebase(path, old_root, new_root):
    require(isinstance(path, str) and path.startswith(old_root + "/"), "path outside the original bundle root")
    return new_root + path[len(old_root):]


MANIFEST_SCHEMA = "skillformer_rerun_manifest_v1"


def check_manifest(manifest, identity, limits):
    """The small SHA-pinned manifest (design §3.1): run, reservation, amended_state output, view SHA, window."""
    exact(manifest, {"schema", "stage", "run_id", "k", "entry", "amended_state", "view_sha256", "W_seconds",
                     "action_seconds"}, "rerun manifest")
    require(manifest["schema"] == MANIFEST_SCHEMA and manifest["stage"] == STAGE
            and manifest["run_id"] == identity["run_id"] and manifest["k"] == identity["k"]
            and manifest["entry"] == identity["entry"] and valid_sha(manifest["view_sha256"])
            and type(manifest["W_seconds"]) is int and W_MIN <= manifest["W_seconds"] <= W_MAX
            and manifest["action_seconds"] == RERUN_SECONDS + GUARD_MARGIN + manifest["W_seconds"]
            == limits["action_seconds"], "rerun manifest differs")
    exact(manifest["amended_state"], {"path", "sha256"}, "amended_state pin")
    output = json_pin(manifest["amended_state"])
    require(output.get("outcome") == "NEXT_ATTEMPT" and output.get("run_id") == identity["run_id"]
            and output.get("k") == identity["k"] and output.get("view_sha256") == manifest["view_sha256"],
            "manifest does not pin NEXT_ATTEMPT for this run and reservation")
    return manifest


def task_config(plan, *, ready=True):
    """The one rerun run: exact diff against the original batch's request, policy and spec (design v10.1 §2.1)."""
    payload, root = plan["payload"], plan["remote_root"]
    exact(payload, {"stage", "bundle", "role_stores", "codec_task", "files", "manifest"}, "rerun payload")
    require(payload["stage"] == STAGE, "this chain serves only diag_rerun")
    launch, _ = original()
    op = launch["payload"]
    files = payload["files"]
    spec = json_pin(files["task_spec.json"])
    require(isinstance(spec.get("runs"), list) and len(spec["runs"]) == 1, "a rerun spec holds exactly one run")
    run_id = spec["runs"][0]["run_id"]
    require(run_id in LQ_RUN_IDS, "rerun limited to the 12 L/Q runs")
    identity = task_entry_identity(plan["entry"])
    require(identity["run_id"] == run_id and root == identity["task_root"], "rerun entry, run or root differs")
    check_manifest(json_pin(payload["manifest"]), identity, plan["limits"])
    names = {"task_spec.json", "policy_%s.json" % run_id, "request_%s.json" % run_id}
    exact(files, names, "rerun control files")
    verify_files(files, max_files=8)
    b = payload["bundle"]
    exact(b, {"entry", "root", "files"}, "rerun bundle link")
    require(b["entry"] == BUNDLE and b["root"] == path_for(WORK, BUNDLE) and b["root"] != root, "rerun bundle root differs")
    check_bundle(b["files"])
    evo = payload["role_stores"] == evo_roles(op["role_stores"])  # 241 (2026-11-12): the evo role copies
    require((evo or payload["role_stores"] == op["role_stores"]) and payload["codec_task"] == op["codec_task"],
            "role stores and codec-1 producer must be the original batch's")
    old_root, new_root = op["bundle"]["root"], b["root"]
    orig_req = site_rebase(json_pin(op["files"]["request_%s.json" % run_id]))
    if evo:  # 241 (2026-11-12): the request's role-manifest paths follow the plan's role stores
        orig_req = evo_roles(orig_req)
    orig_pol = site_rebase(json_pin(op["files"]["policy_%s.json" % run_id]))
    orig_spec = site_rebase(json_pin(op["files"]["task_spec.json"]))
    request, policy = json_pin(files["request_%s.json" % run_id]), json_pin(files["policy_%s.json" % run_id])
    want = copy.deepcopy(orig_req)
    want["limits"]["seconds"] = RERUN_SECONDS
    want.update(attempt_id=identity["attempt_id"], output_dir=identity["output_dir"])
    for item in want["model_sources"].values():
        item["path"] = rebase(item["path"], old_root, new_root)
    require(request == want, "rerun request differs from the original beyond the allowed fields")
    want = copy.deepcopy(orig_pol)
    auth = want["calibration_pilot"]
    auth["limits"] = dict(auth["limits"], seconds=RERUN_SECONDS)
    auth.update(request_sha256=files["request_%s.json" % run_id]["sha256"],
                expires_at=policy.get("calibration_pilot", {}).get("expires_at"))
    if not ready:
        auth.update(authorized=False, gpu_startup_queries_and_run_authorized=False)
    require(policy == want, "rerun policy differs from the original beyond the allowed fields")
    instant(auth["expires_at"])
    want = copy.deepcopy(orig_spec)
    want.update(schema=SPEC_SCHEMA, stage=STAGE, batch_output_dir=path_for(root, "batch"), max_parallel=1,
                runs=[{"run_id": run_id,
                       "policy": {"path": identity["policy"], "sha256": files["policy_%s.json" % run_id]["sha256"]},
                       "request": {"path": identity["request"], "sha256": files["request_%s.json" % run_id]["sha256"]},
                       "output_dir": identity["output_dir"]}],
                run_heads={run_id: orig_spec["run_heads"][run_id]}, module_root=new_root,
                plan={"path": rebase(orig_spec["plan"]["path"], old_root, new_root),
                      "sha256": orig_spec["plan"]["sha256"]},
                shared={k: {"path": rebase(v["path"], old_root, new_root), "sha256": v["sha256"]}
                        for k, v in orig_spec["shared"].items()})
    if not ready:
        want.update(status="DRAFT", per_task_user_execution_authorized=False)
    require(spec == want, "rerun spec differs from the original beyond the allowed fields")
    require(stage.LQ_GRID[run_id] == (request["training"]["diagnostic_variant"], request["training"]["head"],
                                     request["training"]["seed"]), "rerun training identity differs")
    return spec, {run_id: request}, {run_id: policy["calibration_pilot"]}


def action_kind(plan):
    """('upload', None), ('task-launch', identity) or ('task-readback', (identity, i))."""
    action = plan["action"]
    if action == "upload":
        require(plan["entry"] == BUNDLE, "rerun upload entry differs")
        return action, None
    if action == "task-launch":
        return action, task_entry_identity(plan["entry"])
    match = READBACK_PATTERN.fullmatch(plan["entry"])
    require(action == "task-readback" and match is not None, "rerun readback entry differs")
    return action, (task_entry_identity(match.group(1)), int(match.group(2)))


def validate_plan(plan, ready=True):
    exact(plan, {"schema", "contract_id", "status", "entry", "action", "remote_root",
                 "chain_sha256", "limits", "payload"}, "A4 action plan")
    require(plan["schema"] == PLAN_SCHEMA and plan["contract_id"] == CONTRACT
            and plan["status"] == ("READY_FOR_SEPARATE_USER_APPROVAL" if ready else "DRAFT")
            and plan["action"] in AUTH, "A4 action identity/readiness differs")
    entry_name(plan["entry"])
    root_path(plan["remote_root"])
    require(plan["chain_sha256"] == chain_pins(), "A4 action chain SHA differs")
    limits = plan["limits"]
    exact(limits, {"action_seconds", "gate_overhead_seconds", "return_bytes", "output_bytes"}, "A4 limits")
    action, detail = action_kind(plan)
    if action == "upload":
        require(plan["remote_root"] == path_for(WORK, BUNDLE) and limits["output_bytes"] is None,
                "rerun upload root or output cap differs")
        exact(plan["payload"], {"kind", "files"}, "upload payload")
        require(plan["payload"]["kind"] == "a4_bundle", "upload scope differs")
        check_bundle(plan["payload"]["files"])
        _, upload = original()
        require(limits == upload["limits"], "rerun upload limits differ from the original upload's")
        return
    require(limits["gate_overhead_seconds"] == GATE_OVERHEAD_SECONDS
            and type(limits["return_bytes"]) is int and 512 <= limits["return_bytes"] <= BATCH_WIRE_CAP,
            "rerun time/return caps differ")
    if action == "task-launch":
        require(plan["remote_root"] == detail["task_root"], "rerun launch root differs")
        require(type(limits["action_seconds"]) is int
                and RERUN_SECONDS + GUARD_MARGIN + W_MIN <= limits["action_seconds"]
                <= RERUN_SECONDS + GUARD_MARGIN + W_MAX, "rerun window outside W in [4 h, 24 h]")
        require(type(limits["output_bytes"]) is int and limits["output_bytes"] == batch_output_bytes()
                <= MAX_BATCH_OUTPUT_BYTES, "rerun output cap differs from the writers' allowances")
        detached_times(0, timeouts(limits))
        task_config(plan, ready=ready)
        return
    identity, index = detail
    payload = plan["payload"]
    exact(payload, {"target_plan", "target_entry", "target_plan_sha256", "legacy", "proc_scope"}, "readback payload")
    require(payload["legacy"] is False and payload["proc_scope"] == PROC_SCOPE
            and payload["target_entry"] == identity["entry"] and plan["remote_root"] == identity["task_root"]
            and limits["output_bytes"] is None and limits["return_bytes"] >= BATCH_READBACK_MIN
            and type(limits["action_seconds"]) is int and 1 <= limits["action_seconds"] <= 3600,
            "rerun readback target, scope or caps differ")
    readback_plan(plan, ready=ready)


def readback_plan(plan, *, ready=True):
    payload = plan["payload"]
    pin = payload["target_plan"]
    require(pin["sha256"] == payload["target_plan_sha256"], "readback target pin differs")
    target = json_pin(pin)
    require(target["entry"] == payload["target_entry"] and target["action"] == "task-launch",
            "readback target entry differs")
    validate_plan(target, ready=ready)
    return target


def load_plan(pin):
    plan = json_pin(pin)
    validate_plan(plan)
    return plan


def action_seconds(plan):
    return timeouts(plan["limits"])["local_hard"]


def transport_seconds(plan):
    return HANDSHAKE_SECONDS if plan["action"] == "task-launch" else timeouts(plan["limits"])["remote_term"]


record_path = None  # set below (uses this module's HERE)


def _record_path(plan, plan_pin, policy):
    if policy == LIVE_POLICY.resolve():
        return HERE / "A4_ACTIONS" / plan["entry"] / "ATTEMPT1"
    path = Path(plan_pin["path"]).parent
    require(path.is_relative_to(HERE / "test-evidence"), "policy copies use only test-evidence")
    return path / "A4_ACTIONS" / plan["entry"] / "ATTEMPT1"


record_path = _record_path
def certified_view(policy):
    """Amendment v5.4 (2026-11-12): for CHECKS only, the original task's occupancy counts as released when the original
    readback has a certified completion (original_certification_v1.light_check; the classifier's full check runs before
    any decision). The policy itself is never changed by this view."""
    import original_certification_v1 as certification
    row = policy.get(ORIGINAL_TASK)
    if isinstance(row, dict) and row.get("remote_occupancy") in ACTIVE and certification.light_check(policy):
        return dict(policy, **{ORIGINAL_TASK: dict(row, remote_occupancy="RELEASED")})
    return policy


def conflict(policy, plan):
    """v23's conflict check on the certified view (amendment v5.4)."""
    return v23.conflict(certified_view(policy), plan)


# ----------------------------------------------------------------------------------------------- ledger (§3.1, §3.2)
def ledger_view(policy, *, without=None):
    """Canonical JSON of exactly the entries amended_state reads; `without` drops one entry (the action's own)."""
    view = {k: v for k, v in policy.items()
            if (k in (ORIGINAL_TASK, ORIGINAL_READBACK) or VIEW_PATTERN.fullmatch(k)) and k != without}
    return canonical(view)


def ledger_view_sha(policy, *, without=None):
    return digest(ledger_view(policy, without=without))


def entry_state(row, record_exists):
    """State of one rerun task entry (design §3.2); None means outside the table (REPORT_USER)."""
    status, occupancy = row.get("status"), row.get("remote_occupancy")
    if status == "LOCKED_NOT_STARTED" and row.get("attempts_started") == 0 and not record_exists:
        return "RESERVED_NO_SSH"
    if status == "NOT_RUN_NO_RETRY" and not record_exists and occupancy == "RELEASED_NOT_RUN":
        return "RESERVED_NO_SSH"
    if status == "LAUNCH_REFUSED" and occupancy == "RELEASED_NEVER_STARTED":
        return "REFUSED_BEFORE_SPAWN"
    if status in {"OPEN_ONCE", "CLOSED_PENDING_RESULT"}:
        return "IN_PROGRESS"
    if row.get("completed_action") == "task-launch" and occupancy in ACTIVE:
        return "LAUNCH_ACTIVE"
    terminal = row.get("terminal_by_readback") or {}
    if occupancy == "RELEASED" and terminal.get("outcome") == "COMPLETE":
        return "TERMINAL_BATCH"
    if occupancy == "RELEASED" and terminal.get("outcome") in {"WATCHDOG_KILLED", "FAILED", "CHILD_HARD_KILLED"}:
        return "TERMINAL_CERTIFIED_NO_RUN_EVIDENCE"
    return None


def reservations(policy, run_id, record_root):
    """{k: (entry, state)} of all task reservations of run_id."""
    found = {}
    for k in (1, 2, 3):
        identity = rerun_identity(run_id, k, WORK)
        row = policy.get(identity["entry"])
        if row is not None:
            record = (record_root / identity["entry"] / "ATTEMPT1").exists()
            found[k] = (identity["entry"], entry_state(row, record))
    return found


CONTACT = {"LAUNCH_ACTIVE", "TERMINAL_BATCH", "TERMINAL_CERTIFIED_NO_RUN_EVIDENCE"}
NO_CONTACT = {"RESERVED_NO_SSH", "REFUSED_BEFORE_SPAWN"}


def check_reservation(policy, plan, phase, record_root):
    """Rules 1-4 of design §3.2 for a launch plan, by phase: 'init', 'open' or 'runner'."""
    identity = task_entry_identity(plan["entry"])
    found = reservations(policy, identity["run_id"], record_root)
    others = {k: v for k, v in found.items() if k != identity["k"] and not voided(*v)}  # amendment v5.5
    require(all(state is not None for _, state in found.values()) or phase != "init",
            "a reservation of this run is in a state outside the ledger table")
    require(not any(state in CONTACT for _, state in others.values()), "this run already had its extra attempt")
    require(not any(state == "IN_PROGRESS" for _, state in others.values()), "another reservation is in progress")
    require(identity["k"] <= 3, "reservation index exceeds 3")
    if phase == "init":
        nxt = max(found) + 1 if found else 1
        require(identity["k"] == nxt and identity["k"] not in found
                and all(state in NO_CONTACT or voided(e, state) for e, state in found.values()),  # v5.5
                "init requires exactly the next reservation index with no-contact proofs below it")
        return
    require(identity["k"] in found and identity["k"] == max(found), "a superseded reservation cannot open or run")
    row = policy[identity["entry"]]
    if phase == "open":
        require(row.get("status") == "LOCKED_NOT_STARTED" and row.get("attempts_started") == 0,
                "open requires the reservation locked and unused")
    else:
        require(row.get("status") == "OPEN_ONCE" and row.get("attempts_started") == 1
                and row.get("active_action") == "task-launch", "runner requires the reservation open once")


# ------------------------------------------------------------------------------------- readback sequence (§5.2)
# code review round 3, item 5: the diagnostic host is this chain's SSH endpoint (the pinned transport's host), one
# constant that a site profile replaces together with its transport; diagnostics naming another host are "other"
SSH_ENDPOINT = SITE  # 241 site: the transport's host (checked below)
require(_site_transport.HOST == "thsxw@" + SSH_ENDPOINT, "241 site SSH endpoint differs from its transport")
CONNECT_POSITIVE = re.compile(r"ssh: connect to host %s port 22: "
                              r"(Connection timed out|Connection refused|No route to host|Network is unreachable)"
                              % re.escape(SSH_ENDPOINT))
CONNECT_CORROBORATING = re.compile(r"kex_exchange_identification: .+|Connection (closed|reset) by %s port 22"
                                   % re.escape(SSH_ENDPOINT))
BANNER = "Connection timed out during banner exchange"


def failure_phase(ssh_exit, stdout_bytes, stderr_raw, helper_errors):
    """transport_connect, transport_timeout or other, from the raw facts (design §5.2)."""
    lines = [line.strip() for line in stderr_raw.decode("utf-8", "replace").splitlines() if line.strip()]
    positive = [line for line in lines if CONNECT_POSITIVE.fullmatch(line) or line == BANNER]
    if (ssh_exit == 255 and stdout_bytes == 0 and helper_errors == [] and positive
            and all(line in positive or CONNECT_CORROBORATING.fullmatch(line) for line in lines)):
        return "transport_connect"
    if helper_errors == ["process timeout; no retry"] and stdout_bytes == 0 and len(stderr_raw) == 0:
        return "transport_timeout"
    return "other"


def predecessor_phase(row, record, marker):
    """Re-derive the predecessor's failure phase from its raw record, whose stream sizes and SHAs the policy-pinned
    summary fixes (code review round 1, item 4); a stream the runner never captured proves nothing."""
    raw = (record / "SUMMARY.json").read_bytes()
    require(digest(raw) == row.get("result_summary_sha256"), "predecessor summary differs from its policy entry")
    summary = json.loads(raw)
    require(summary.get("marker") == marker, "predecessor readback ran for another marker")
    streams = summary.get("streams")
    require(isinstance(streams, dict) and set(streams) == {"stdout", "stderr"}, "predecessor stream pins missing")
    data = {}
    for name, item in streams.items():
        path = record / (name + ".bin")
        if item.get("captured") is True:
            body = path.read_bytes() if path.is_file() else None
            require(body is not None and len(body) == item.get("bytes") and digest(body) == item.get("sha256"),
                    "predecessor %s differs from its pin" % name)
            data[name] = body
        else:
            require(item.get("captured") is False and not os.path.lexists(path), "predecessor %s capture differs" % name)
            return "other"
    return failure_phase(summary.get("ssh_exit"), len(data["stdout"]), data["stderr"], summary.get("transport_errors"))


def predecessor_eligible(policy, identity, index, target_plan_pin, record_root):
    """The gate's predecessor rule for `<task>_r<index>` (index >= 2), shared with amended_state (item 6)."""
    names = identity["readbacks"]
    prev = policy.get(names[index - 2], {})
    require(prev.get("execution_forbidden") is True and prev.get("active_action") is None
            and prev.get("completed_action") == "task-readback"
            and prev.get("plan", {}).get("sha256") is not None, "predecessor readback is not closed")
    prev_plan = json_pin(prev["plan"])
    require(prev_plan["payload"]["target_entry"] == identity["entry"]
            and prev_plan["payload"]["target_plan"] == target_plan_pin, "predecessor readback targets another launch")
    marker = policy.get(identity["entry"], {}).get("task_marker")
    status = prev.get("status")
    outcome = (prev.get("readback_result") or {}).get("outcome")
    if status == "READBACK_PASS":
        require(outcome in {"RUNNING_BY_READBACK", "UNRESOLVED"}, "predecessor outcome is not eligible")
    else:
        require(status == "READBACK_FAILED"
                and predecessor_phase(prev, record_root / names[index - 2] / "ATTEMPT1", marker)
                in {"transport_connect", "transport_timeout"}, "predecessor failure is not a proven transport failure")


def check_readback_sequence(policy, plan, phase, record_root):
    """init / open / runner conditions of design §5.2 for `<task>_r<i>`."""
    identity, index = action_kind(plan)[1]
    target = policy.get(identity["entry"], {})
    require(target.get("completed_action") == "task-launch" and target.get("remote_occupancy") in ACTIVE
            and target.get("plan") == plan["payload"]["target_plan"]
            and isinstance(target.get("task_marker"), str)
            and target["task_marker"].startswith(identity["entry"] + ":1:"), "readback target is not the active launch")
    names = identity["readbacks"]
    later = names[index:] if phase != "init" else names[index - 1:]
    require(not any(name in policy for name in later), "a current or later readback entry exists")
    if phase == "open":
        row = policy.get(names[index - 1], {})
        require(row.get("status") == "LOCKED_NOT_STARTED" and row.get("attempts_started") == 0
                and not (record_root / names[index - 1] / "ATTEMPT1").exists(), "open requires the readback locked")
    if phase == "runner":
        row = policy.get(names[index - 1], {})
        require(row.get("status") == "OPEN_ONCE" and row.get("attempts_started") == 1
                and row.get("execution_forbidden") is False and row.get("active_action") == "task-readback",
                "runner requires the readback open once")
    if index >= 2:
        predecessor_eligible(policy, identity, index, plan["payload"]["target_plan"], record_root)


def dependencies(policy, plan):
    if plan["action"] == "task-readback":
        readback_target(policy, plan)
        return
    if plan["action"] != "task-launch":
        return
    task = plan["payload"]
    link = task["bundle"]
    prior = policy.get(link["entry"], {})
    require(prior.get("status") == "PASS" and prior.get("completed_action") == "upload"
            and prior.get("remote_root") == link["root"]
            and prior.get("file_sha256") == file_shas(link["files"]), "rerun needs the exact a4_dr_bundle upload PASS")
    original_readback = policy.get(ORIGINAL_READBACK, {})
    original_task = policy.get(ORIGINAL_TASK, {})
    import original_certification_v1 as certification  # amendment v5.4
    require((original_readback.get("status") == "READBACK_PASS"
             and (original_readback.get("readback_result") or {}).get("outcome") == "COMPLETE"
             and original_task.get("remote_occupancy") == "RELEASED")
            or certification.light_check(policy),
            "the original batch's terminal readback and occupancy release (or its certified completion) are "
            "prerequisites")
    v23_policy_roles(policy, task)
    # v23's live codec-1 acceptance, restored exactly (code review round 1, item 3)
    spec, requests, _ = task_config(plan)
    link = task["codec_task"]
    producer = policy.get(link["entry"], {})
    codec = requests[spec["runs"][0]["run_id"]]["codec"]
    require(producer.get("status") == "PASS" and producer.get("completed_action") == "task"
            and producer.get("stage") == "codec-1" and site_rebase(producer.get("remote_root")) == link["root"]
            and site_rebase(producer.get("bundle_root")) == link["bundle_root"]
            and producer.get("phase_plan_sha256") == spec["predecessor"]["codec_plan"]["sha256"]
            and producer.get("request_sha256") == codec["producer_request_sha256"]
            and producer.get("training_evidence_sha256") == {
                "checkpoint.pt": codec["sha256"], "completion.json": codec["completion_sha256"],
                "provenance.json": codec["provenance_sha256"]},
            "the rerun needs the recorded accepted codec-1")


def v23_policy_roles(policy, task):
    for item in task["role_stores"].values():
        role = policy.get(item["entry"], {})
        require(role.get("status") == "PASS" and role.get("completed_action") == "aggregate"
                and {"root": item["root"], "manifests": item["manifests"]} in (
                    site_rebase(role.get("role_store")), evo_roles(site_rebase(role.get("role_store")))),  # 241 evo
                "task needs an accepted complete role store")


def readback_target(policy, plan):
    target = readback_plan(plan)
    payload = plan["payload"]
    row = policy.get(target["entry"], {})
    require(row.get("execution_forbidden") is True and row.get("attempts_started") == 1
            and not any(value is True for key, value in row.items() if key.endswith("_authorized"))
            and row.get("plan") == payload["target_plan"] and row.get("remote_root") == plan["remote_root"],
            "readback target not the original locked attempt")
    require(row.get("completed_action") == "task-launch" and row.get("remote_occupancy") in ACTIVE,
            "detached readback target does not have active occupancy")
    marker = row.get("task_marker")
    from a4_detached_process_v3 import selector
    selector(marker)
    require(marker.startswith(target["entry"] + ":1:"), "readback marker identity differs")
    return target, marker


# ------------------------------------------------------------------------------------------------ approval (§5)
LABEL = re.compile(r"[A-Za-z0-9][A-Za-z0-9_-]{0,63}")
MONITOR_SCHEMA = "skillformer_rerun_monitor_v2"
MONITOR_CAP = 1 << 20
MONITOR_STATES = {"RUNNING", "COMPLETE", "FAILED", "CHILD_HARD_KILLED", "CLEANUP_UNVERIFIED"}


def vpn_label_ok(label):
    return isinstance(label, str) and LABEL.fullmatch(label) is not None


def monitor_command(identity):
    return ("/usr/bin/timeout -k 5 60 /bin/cat %s/state.json %s/batch/batch_state.json"
            % (identity["task_root"], identity["task_root"]))


def monitor_argv(identity):
    import first_d0_server_request_runner_v3 as transport  # the reviewed transport (tools folder on the path)
    return [str(item) for item in transport.ssh_argv(monitor_command(identity))]


def check_monitor(folder, identity, not_before, at, marker):
    """A monitor record that may time a readback (round 1 item 5, round 2 item 6): the exact SSH argv of the
    read-only command of this task, complete (untruncated, at most 1 MiB) output whose SHA matches, finished after
    `not_before` (derived by the caller from the policy-pinned predecessor) and within the last 6 h, showing this
    task's own state (entry and marker) RUNNING or terminal. Returns the status."""
    record_raw = (Path(folder) / "MONITOR.json").read_bytes()
    record = json.loads(record_raw)
    stdout = (Path(folder) / "stdout.txt").read_bytes()
    require(record_raw == canonical(record) and record.get("schema") == MONITOR_SCHEMA
            and record.get("task_entry") == identity["entry"] and record.get("remote_command") == monitor_command(identity)
            and record.get("argv") == monitor_argv(identity)
            and record.get("read_only") is True and record.get("connections") == 1 and record.get("retry") is False
            and record.get("outcome") == "COMPLETED" and record.get("exit_code") in (0, 1)
            and record.get("stdout_truncated") is False and record.get("stderr_truncated") is False
            and record.get("stdout_bytes") == len(stdout) <= MONITOR_CAP and digest(stdout) == record.get("stdout_sha256"),
            "monitor record differs from the approved command or its complete output")
    finished = instant(record["finished_at_utc"])
    require(not_before <= instant(record["started_at_utc"]) <= finished <= at
            and (at - finished).total_seconds() <= 6 * 3600,
            "monitor record is not after the previous action or is stale")
    state, _ = json.JSONDecoder().raw_decode(stdout.decode("utf-8", "strict").lstrip())
    require(isinstance(state, dict) and state.get("entry") == identity["entry"] and state.get("marker") == marker
            and state.get("attempt") == 1, "monitor state is not this task's own state")
    status = state.get("status")
    require(status in MONITOR_STATES, "monitor does not show the task running or terminal")
    return status


def predecessor_summary(policy, name, record_root):
    """The runner summary of `name`, authenticated by the SHA its policy entry pins."""
    raw = (Path(record_root) / name / "ATTEMPT1" / "SUMMARY.json").read_bytes()
    require(digest(raw) == (policy.get(name) or {}).get("result_summary_sha256"),
            "summary of %s differs from its policy entry" % name)
    return json.loads(raw)


def readback_timing(policy, plan, approval, record_root, at):
    """Design §5.2 timing, from policy-bound evidence only (round 2 item 6). `_r1`: either the launch window has
    ended (launch summary start + the launch plan's action seconds) or a monitor taken after the launch finished;
    `_r2`/`_r3`: a monitor taken after the predecessor readback finished. Returns the route."""
    identity, index = action_kind(plan)[1]
    target = policy[identity["entry"]]
    before = identity["entry"] if index == 1 else identity["readbacks"][index - 2]
    summary = predecessor_summary(policy, before, record_root)
    not_before = instant(summary["local_finished_at"])
    if approval["monitor"] is None:
        require(index == 1 and approval["monitor_not_before"] is None, "_r2 and _r3 need a monitor record")
        launch_plan = json_pin(target["plan"])
        end = instant(summary["local_started_at"]) + timedelta(seconds=action_seconds(launch_plan))
        require(at >= end, "_r1 without a monitor only after the launch window has ended")
        return "window_end"
    require(approval["monitor_not_before"] == not_before.isoformat(), "monitor lower bound differs from the policy")
    read_pin(approval["monitor"])
    check_monitor(Path(approval["monitor"]["path"]).parent, identity, not_before, at, target["task_marker"])
    return "monitor"


# ------------------------------------------------------------------- probe evidence at the gate (round 2 item 4)
PROBE_MAX_AGE_SECONDS = 1800


def check_probe_evidence(probe, entry, at):
    """The registered, inspected, fresh, single-use probe the executor used: the same checks at the gate and the
    runner. Returns the probe stdout text."""
    import readonly_server_probe_v2 as probe_tool  # reviewed probe tool (deploy folder on the path)
    exact(probe, {"record", "stdout", "inspection", "used_by"}, "probe evidence")
    folder = Path(probe["record"]["path"]).parent
    require(all(Path(probe[k]["path"]).parent == folder for k in probe), "probe evidence spans folders")
    record = json.loads(read_pin(probe["record"]))
    stdout = read_pin(probe["stdout"])
    inspection = json.loads(read_pin(probe["inspection"]))
    used = json.loads(read_pin(probe["used_by"]))
    label = folder.name
    require(record.get("label") == label and record.get("outcome") == "COMPLETED" and record.get("exit_code") == 0
            and record.get("read_only") is True and record.get("connections") == 1 and record.get("retry") is False
            and record.get("argv") == [str(x) for x in probe_tool.transport.ssh_argv(probe_tool.REMOTE)]
            and record.get("stdout_sha256") == digest(stdout), "probe record is not the exact completed probe")
    age = (at - instant(record["finished_at_utc"])).total_seconds()
    require(0 <= age <= PROBE_MAX_AGE_SECONDS, "probe is stale")
    require(inspection.get("probe_label") == label and inspection.get("stdout_sha256") == record["stdout_sha256"]
            and inspection.get("verdict") == "CLEAR" and str(inspection.get("inspected_by", "")).strip(),
            "probe inspection missing, not CLEAR, or for other bytes")
    require(used.get("entry") == entry, "probe is claimed by another action (single use)")
    return stdout.decode("utf-8", "strict")


VERDICT_LINE = re.compile(r"^[\s*_`#>\-]*verdict[\s*_`]*[:：]", re.IGNORECASE)  # any line stating a verdict
ACTION_KEYS = ("upload", "launch", "readback1", "readback2", "readback3")
APPROVAL_MARKER = "\n\n批准方式："


def review_passes(raw):
    """The one review parser (executor and gate): the first non-empty line is VERDICT: PASS and no other verdict line
    appears anywhere (code review round 1, item 1)."""
    lines = raw.decode("utf-8", "strict").splitlines()
    filled = [line.strip() for line in lines if line.strip()]
    verdicts = [line for line in lines if VERDICT_LINE.match(line)]
    return bool(filled) and filled[0].strip("*").strip() == "VERDICT: PASS" and len(verdicts) == 1


REVIEWED_REQUEST_LINE = re.compile(r"REVIEWED_REQUEST_SHA256: ([0-9a-f]{64})")


def reviewed_request(raw):
    """Code review round 3, item 3: the reviewer-originated association. The response must carry exactly one line
    `REVIEWED_REQUEST_SHA256: <sha>` naming the request record it reviewed; returns that SHA."""
    found = [m.group(1) for m in (REVIEWED_REQUEST_LINE.fullmatch(line.strip().strip("`*").strip())
                                  for line in raw.decode("utf-8", "strict").splitlines()) if m]
    require(len(found) == 1, "the review response does not name exactly one reviewed request record")
    return found[0]


def approval_body(text):
    """The user-facing request body: everything before the single reply instruction."""
    require(text.count(APPROVAL_MARKER) == 1, "the approval request must hold exactly one reply instruction")
    return text.split(APPROVAL_MARKER)[0]


def approval_token(body):
    """The exact affirmative reply (round 2 item 3): bound to the whole request body (every plan SHA, the manifest,
    the scopes, limits and storage, and the review request and response SHAs), so any change to the action set
    changes the reply the user must give. Any other reply is not an authorization."""
    return "批准 " + digest(body.encode("utf-8"))[:12]


def action_key(plan):
    kind, detail = action_kind(plan)
    return {"upload": "upload", "task-launch": "launch"}.get(kind) or "readback%d" % detail[1]


def check_rerun_approval(record, plan, plan_sha, *, at=None):
    """The single validator of the per-rerun user approval, used by the executor, the gate, the runner and the
    monitor: the exact action set and its plan SHAs, bound to run, reservation and manifest; the reply equal to the
    token of the exact request body; the review response and its request record pinned and named in that body,
    the review a strict PASS covering every plan; request and reply times."""
    if isinstance(record, dict) and record.get("schema") == BATCH_MEMBER_SCHEMA:  # amendment v5.2
        return check_batch_member(record, plan, plan_sha, at=at)
    exact(record, {"schema", "run_id", "k", "manifest_sha256", "plan_sha256", "request_verbatim",
                   "user_reply_verbatim", "requested_at_utc", "replied_at_utc", "review_response", "review_request",
                   "reviewer"}, "rerun approval")
    require(record["schema"] == RERUN_APPROVAL_SCHEMA and valid_sha(record["manifest_sha256"]), "rerun approval differs")
    shas = record["plan_sha256"]
    require(isinstance(shas, dict) and set(shas) <= set(ACTION_KEYS) and {"launch", "readback1", "readback2",
                                                                            "readback3"} <= set(shas)
            and all(valid_sha(v) for v in shas.values()), "the approval must name the launch and its three readbacks")
    key = action_key(plan)
    require(shas.get(key) == plan_sha, "the approval names another plan for %s" % key)
    if key == "upload":
        launch_plan = None
    elif key == "launch":
        launch_plan = plan
    else:
        launch_plan = json_pin(plan["payload"]["target_plan"])
        require(plan["payload"]["target_plan_sha256"] == shas["launch"], "readback targets another launch plan")
    if launch_plan is not None:
        identity = task_entry_identity(launch_plan["entry"])
        require(identity["run_id"] == record["run_id"] and identity["k"] == record["k"]
                and launch_plan["payload"]["manifest"]["sha256"] == record["manifest_sha256"],
                "the approval binds another run, reservation or manifest")
    text = record["request_verbatim"]
    body = approval_body(text)
    token = approval_token(body)
    review_raw = read_pin(record["review_response"])
    request_raw = read_pin(record["review_request"])
    require(all(v in body for v in shas.values()) and record["manifest_sha256"] in body
            and record["review_response"]["sha256"] in body and record["review_request"]["sha256"] in body
            and token in text.split(APPROVAL_MARKER)[1],
            "the approval request body does not name these plans, the manifest and the review, or lacks the token")
    for scope in (SIGNAL_SCOPE, UNKNOWN_SCOPE, PROC_SCOPE, RERUN_EVIDENCE_SCOPE, MONITOR_SCOPE):
        require(scope in body, "the approval request lacks a required scope")
    reply = record["user_reply_verbatim"].strip().rstrip("。.!！ ")
    require(reply == token, "the reply is not the affirmative token %r" % token)
    asked, replied = instant(record["requested_at_utc"]), instant(record["replied_at_utc"])
    require(asked < replied <= (at or now()), "request and reply times differ")
    require(review_passes(review_raw), "per-action review is not a strict PASS")
    require(reviewed_request(review_raw) == record["review_request"]["sha256"],
            "the review response names another request record than the one this approval pins")  # round 3 item 3
    covered = json.loads(request_raw)["files"]
    require(all(v in covered.values() for v in shas.values()), "the review does not cover every approved plan")
    require(isinstance(record["reviewer"], str) and record["reviewer"].strip(), "reviewer identity missing")
    return record


# ------------------------------------------- one approval for the ordered first extra attempts (amendment v5.2)
# Design: RERUN_BATCH_APPROVAL_DESIGN_V4.md (code review round 1 fixes marked). One validator path: check_rerun_approval dispatches member records here.
BATCH_SITES = ("10.4.42.241",)  # [R2-scope] the batch path exists only in the 241 site profile
BATCH_REPLY_DAYS = 7
BATCH_MONITOR_DAYS = BATCH_REPLY_DAYS
PROJECT = HERE.parents[4]  # aris-handoff/: inventory paths are relative to it
_B3 = "runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/"
# [R2-nb-1] the exact inventory: this folder's chain, wrapper and site files, and every project file they import
# (directly or transitively) or load by path; test_batch_calls_v1 checks it against a fresh interpreter's imports
BATCH_CODE_NAMES = ("a4_action_common_v24.py", "a4_action_gate_v24.py", "a4_action_runner_v24.py",
                    "execute_delegated_action_v14.py", "prepare_rerun_v1.py", "amended_state_v1.py",
                    "classify_attempt_v1.py", "coexistence_evidence_v2.py", "monitor_rerun_v1.py",
                    "a4_detached_remote_v16.py", "a4_detached_supervisor_v15.py", "a4_remote_stage_v17r.py",
                    "a4_detached_accept_v15.py", "batch_call_v1.py", "original_certification_v1.py", "readonly_server_probe_v2.py", "clock241_v1.py",
                    "a4_action_wire_v3.py", "first_d0_server_request_runner_v3.py", "site_bin_nvidia-smi.txt")
BATCH_DEPENDENCIES = tuple(_B3 + x for x in (
    "POST_20261106_DETACHED_LAUNCH_V1/a4_detached_process_v3.py",
    "POST_20261106_SHARED_GPU_V1/a4_action_common_v7.py", "POST_20261106_SHARED_GPU_V1/a4_action_remote_v7.py",
    "POST_20261106_SHARED_GPU_V1/a4_action_runner_v7.py", "POST_20261106_SHARED_GPU_V1/a4_remote_stage_v6.py",
    "POST_20261106_SHARED_GPU_V1/formal_a4_calibration_plan_gate_v4.py",
    "POST_20261108_DIAG_BATCH_V1/a4_action_common_v23.py", "POST_20261108_DIAG_BATCH_V1/a4_remote_stage_v17.py",
    # lazy: classify_attempt_v1.chain_for(the original readback) imports the original batch's runner v23 chain
    "POST_20261108_DIAG_BATCH_V1/a4_action_runner_v23.py", "POST_20261108_DIAG_BATCH_V1/a4_detached_accept_v14.py",
    "POST_20261108_DIAG_BATCH_V1/a4_detached_remote_v15.py", "POST_20261108_DIAG_BATCH_V1/a4_detached_supervisor_v14.py",
    "POST_20261108_DIAG_BATCH_V1/stabilization_artifacts_v6.py",
    "POST_20261108_RAW_STAB_DIAG_V1/formal_s6_diag_record_v1.py",
    "POST_20261108_STABILIZED_DEPLOY_V1/a4_action_common_v20.py",
    "POST_20261108_STABILIZED_DEPLOY_V1/a4_detached_supervisor_scan_v1.py",
    "POST_20261108_STABILIZED_DEPLOY_V1/a4_remote_stage_v16.py",
    "POST_20261108_STABILIZED_DEPLOY_V1/formal_a4_calibration_plan_gate_v6.py",
    "POST_20261108_STABILIZED_DEPLOY_V1/stabilization_artifacts_v5.py",
    "POST_20261108_STABILIZED_DEPLOY_V1/vpn_record_v2.py",
    # the original-site process (classify_attempt_v1 --original-process, run from RERUN_V1; code review round 1 note):
    # its classifier (byte-equal to this profile's), its lazy imports there and the shared wire it resolves
    "POST_20261110_FORMAL_CHAIN_V1/RERUN_V1/classify_attempt_v1.py",
    "POST_20261110_FORMAL_CHAIN_V1/RERUN_V1/original_certification_v1.py",
    "POST_20261110_FORMAL_CHAIN_V1/RERUN_V1/a4_detached_supervisor_v15.py",
    "POST_20261110_FORMAL_CHAIN_V1/RERUN_V1/a4_remote_stage_v17r.py",
    "POST_20261106_SHARED_GPU_V1/a4_action_wire_v3.py",
    "POST_20261103_D0B08_LOCAL_PREP_V1/D0B08_VPN_CHECK_METHOD_USER_VERBATIM_V2.md")) + (
    "tools/formal_a4_calibration_plan_gate_v1.py",
    "tools/update_execution_policy_gate_v8.py",  # loaded by path (the gate's policy writer)
    "tools/server_clock_measure_v2.py")  # loaded by path (clock241_v1)


def batch_inventory():
    """[R2-nb-1] {project-relative path: file} of the exact inventory."""
    files = [HERE / name for name in BATCH_CODE_NAMES] + [PROJECT / rel for rel in BATCH_DEPENDENCIES]
    return {path.resolve().relative_to(PROJECT.resolve()).as_posix(): path for path in files}


def code_closure():
    """[R1-2, R2-nb-1] SHA of every file of the exact inventory, keyed by project-relative path."""
    require(SSH_ENDPOINT in BATCH_SITES, "batch approvals exist only in the 241 site profile")
    return {rel: sha(path) for rel, path in sorted(batch_inventory().items())}


def batch_roster(state):
    """[R1-1] The ordered first extra attempts the selection rules can still need, from a NEXT_ATTEMPT output: the
    pending L runs while L is pending, then the pending Q runs conditional on L becoming out (none while Q is out);
    the pending Q runs when L is out. Returns (items [[run, k, condition]], excluded {run: reason})."""
    runs, cand = state.get("runs") or {}, state.get("candidates") or {}
    order = {"L": [r for r in LQ_RUN_IDS if r[0] == "l"], "Q": [r for r in LQ_RUN_IDS if r[0] == "q"]}
    items, excluded = [], {}

    def pending(name):
        return [r for r in order[name] if (runs.get(r) or {}).get("state") == "pending"]
    if cand.get("L") == "pending":
        items += [[r, runs[r]["next_k"], ""] for r in pending("L")]
        if cand.get("Q") == "out":
            excluded.update({r: "Q out" for r in pending("Q")})
        else:
            items += [[r, runs[r]["next_k"], "L out"] for r in pending("Q")]
    elif cand.get("L") == "out":
        excluded.update({r: "L out" for r in pending("L")})
        items += [[r, runs[r]["next_k"], ""] for r in pending("Q")]
    listed = {r for r, _, _ in items} | set(excluded)
    for r in LQ_RUN_IDS:
        if r not in listed:
            excluded[r] = {"pass": "pass", "definite_fail": "definite_fail", "exhausted": "exhausted"}.get(
                (runs.get(r) or {}).get("state"), "not pending")
    return items, excluded


def batch_limits(w_seconds):
    """[R1-3] The exact limits the generator writes (prepare_rerun_v1), for the spec and the rebuild."""
    import prepare_rerun_v1 as prep
    launch, upload = original()
    return {"launch": {"action_seconds": RERUN_SECONDS + GUARD_MARGIN + w_seconds,
                       "gate_overhead_seconds": GATE_OVERHEAD_SECONDS, "output_bytes": batch_output_bytes(),
                       "return_bytes": launch["limits"]["return_bytes"]},
            "readback": dict(prep.READBACK_LIMITS), "upload": dict(upload["limits"])}


def check_batch_spec(spec_pin):
    """The batch spec the user approves (design v4 §3.2): every field computed by pinned code from the first
    NEXT_ATTEMPT output, except W and the authorization expiry, which the request states; the code closure must be
    this profile's current bytes [R1-2]."""
    require(SSH_ENDPOINT in BATCH_SITES, "batch approvals exist only in the 241 site profile")  # [R2-scope]
    spec = json_pin(spec_pin)
    exact(spec, {"schema", "contract", "amended_state", "items", "excluded", "W_seconds", "auth_expires_at", "limits",
                 "bundle_files", "with_upload_first", "code", "chain_sha256", "window", "records", "validity"},
          "batch spec")
    require(spec["schema"] == BATCH_SPEC_SCHEMA and spec["contract"] == CONTRACT, "batch spec schema differs")
    check_validity_rule(spec["validity"])
    require(spec["code"] == code_closure(), "the chain code differs from the batch spec's code closure")
    state = json_pin(spec["amended_state"])
    items, excluded = batch_roster(state)
    require(state.get("outcome") == "NEXT_ATTEMPT" and items and items[0][:2] == [state.get("run_id"), state.get("k")]
            and items[0][2] == "", "the batch roster does not start at the output's NEXT_ATTEMPT")
    require(spec["items"] == items and spec["excluded"] == excluded, "batch items or exclusions differ from the roster")
    require(all(type(k) is int and 1 <= k <= 3 for _, k, _ in items), "batch reservation numbers differ")
    require(type(spec["W_seconds"]) is int and W_MIN <= spec["W_seconds"] <= W_MAX, "batch W outside [4 h, 24 h]")
    instant(spec["auth_expires_at"])
    require(spec["limits"] == batch_limits(spec["W_seconds"]), "batch limits differ from the generator's")
    require(spec["chain_sha256"] == chain_pins(), "batch spec pins another chain")
    require(spec["bundle_files"] == expected_bundle_shas(), "batch spec pins another bundle")
    require(spec["with_upload_first"] in (True, False), "batch upload flag differs")
    window = json_pin(spec["window"], canonical_required=False)
    require(isinstance(spec["records"], dict) and set(spec["records"]) == set(window["listed_gpu_jobs"])
            and all(set(v) == {"decision", "reply"} and all(valid_sha(x) for x in v.values())
                    for v in spec["records"].values()), "batch job records differ from the window's jobs")
    return spec


def check_validity_rule(rule):
    """[R2-1] The spec holds the rule only: 7 days after the reply, and an optional fixed absolute deadline."""
    exact(rule, {"reply_days", "until_utc"}, "batch validity rule")
    require(type(rule["reply_days"]) is int and rule["reply_days"] == BATCH_REPLY_DAYS, "batch validity rule differs")
    if rule["until_utc"] is not None:
        instant(rule["until_utc"])
    return rule


def validity_text(spec):
    """[R2-1] The validity rule as the request body states it."""
    until = spec["validity"]["until_utc"]
    return "批次有效期：窗口结束、回复后 %d 天、固定截止时间（%s）三者中最早者" % (
        spec["validity"]["reply_days"], until if until is not None else "无")


def batch_valid_until(spec, approval):
    """[R1-4, R2-1] Batch validity (local UTC), derived at each check from the pinned window and the actual approval
    record: the earliest of the window end, the reply plus 7 days and the fixed deadline (if any). Never stored as an
    input."""
    window = json_pin(spec["window"], canonical_required=False)
    rule = check_validity_rule(spec["validity"])
    ends = [coexist.window_end(window), instant(approval["replied_at_utc"]) + timedelta(days=rule["reply_days"])]
    if rule["until_utc"] is not None:
        ends.append(instant(rule["until_utc"]))
    return min(ends)


def batch_call_window(view, at, reserve_seconds):
    """[R2-2] The shared check before every remote call of a member: the call's longest duration ends inside the
    batch validity derived for this check. `view`: check_batch_member's normalized view, freshly computed."""
    require(type(reserve_seconds) is int and reserve_seconds > 0, "call reserve differs")
    require(at + timedelta(seconds=reserve_seconds) <= instant(view["batch_valid_until_utc"]),
            "the batch validity does not cover this remote call")


def check_batch_window(spec, window_sha, records):
    """[R1-4] An invocation under a batch member uses exactly the spec's window bytes and job records (executor and
    gate). records: {job: {"decision": pin, "reply": pin}}."""
    require(window_sha == spec["window"]["sha256"]
            and {job: {k: v["sha256"] for k, v in item.items()} for job, item in records.items()} == spec["records"],
            "the invocation's window or job records differ from the approved batch spec")


def batch_body_names(spec_pin, spec, first):
    """Everything the batch body must name (design v4 §3.3)."""
    names = [spec_pin["sha256"], *first.values(), spec["auth_expires_at"], "%d" % spec["W_seconds"],
             spec["window"]["sha256"], digest(canonical(spec["code"])), validity_text(spec)]
    names += ["%s k=%d%s" % (r, k, (" [%s]" % cond) if cond else "") for r, k, cond in spec["items"]]
    names += ["%s: %s" % (r, why) for r, why in sorted(spec["excluded"].items())]
    return names


def check_batch_approval(record, *, at=None):
    """The user's one approval of a batch spec (design v4 §3.3): the single approval's rules on the batch body.
    Amendment v5.3: a record of schema BATCH_PREAPPROVAL_SCHEMA rests on the user's pinned standing pre-approval
    (verbatim message, fixed SHA and time) instead of a token reply; every other check is the same."""
    pre = isinstance(record, dict) and record.get("schema") in (BATCH_PREAPPROVAL_SCHEMA, BATCH_DELEGATION_SCHEMA)
    exact(record, {"schema", "spec", "first_plan_sha256", "request_verbatim", "user_reply_verbatim",
                   "requested_at_utc", "replied_at_utc", "review_response", "review_request", "reviewer"}
          | ({"preapproval"} if pre else set()), "batch approval")
    require(record["schema"] in (BATCH_APPROVAL_SCHEMA, BATCH_PREAPPROVAL_SCHEMA, BATCH_DELEGATION_SCHEMA),
            "batch approval schema differs")
    spec = check_batch_spec(record["spec"])
    first = record["first_plan_sha256"]
    want = {"launch", "readback1", "readback2", "readback3"} | ({"upload"} if spec["with_upload_first"] else set())
    require(isinstance(first, dict) and set(first) == want and all(valid_sha(v) for v in first.values()),
            "the batch approval must name the first item's plans")
    text = record["request_verbatim"]
    body = approval_body(text)
    token = approval_token(body)
    named = batch_body_names(record["spec"], spec, first) + [record["review_response"]["sha256"],
                                                              record["review_request"]["sha256"]]
    require(all(v in body for v in named) and (pre or token in text.split(APPROVAL_MARKER)[1]),
            "the batch request body does not name the spec, every item and exclusion, W, the expiry, the validity "
            "rule, the window, the code closure, the first plans and the review, or lacks the token")
    for scope in (SIGNAL_SCOPE, UNKNOWN_SCOPE, PROC_SCOPE, RERUN_EVIDENCE_SCOPE, MONITOR_SCOPE):
        require(scope in body, "the batch request lacks a required scope")
    asked, replied = instant(record["requested_at_utc"]), instant(record["replied_at_utc"])
    if pre and record["schema"] == BATCH_DELEGATION_SCHEMA:  # v5.6: Claude approves on the user's behalf
        pin_ = record["preapproval"]
        require(isinstance(pin_, dict) and str(pin_.get("path", "")).replace(chr(92), "/").endswith(DELEGATION_FILE)
                and pin_.get("sha256") == DELEGATION_SHA, "the batch delegation is not the user's pinned message")
        raw = read_pin(pin_).decode("utf-8")
        require(record["user_reply_verbatim"] == DELEGATION_VERBATIM and DELEGATION_VERBATIM in raw
                and record["replied_at_utc"] == DELEGATION_AT, "the delegation text or time differs")
        require(DELEGATION_LABEL in text.split(APPROVAL_MARKER)[1],
                "the approval is not labelled as the user's delegated approval")
        require(replied < asked <= (at or now()) and asked <= instant(DELEGATION_UNTIL),
                "the request is not within the delegation's period")
    elif pre:  # v5.3: the pinned standing pre-approval, given before the request, within PREAPPROVAL_MAX_HOURS
        pin_ = record["preapproval"]
        require(isinstance(pin_, dict) and str(pin_.get("path", "")).replace("\\", "/").endswith(PREAPPROVAL_FILE)
                and pin_.get("sha256") == PREAPPROVAL_SHA, "the batch pre-approval is not the user's pinned message")
        raw = read_pin(pin_).decode("utf-8")
        require(record["user_reply_verbatim"] == PREAPPROVAL_VERBATIM and PREAPPROVAL_VERBATIM in raw
                and record["replied_at_utc"] == PREAPPROVAL_AT, "the pre-approval text or time differs")
        require(replied < asked <= (at or now()) and (asked - replied) <= timedelta(hours=PREAPPROVAL_MAX_HOURS),
                "the request is not within the pre-approval's period")
    else:
        reply = record["user_reply_verbatim"].strip().rstrip("。.!！ ")
        require(reply == token, "the reply is not the affirmative token %r" % token)
        require(asked < replied <= (at or now()), "request and reply times differ")
    review_raw = read_pin(record["review_response"])
    require(review_passes(review_raw), "the batch review is not a strict PASS")
    require(reviewed_request(review_raw) == record["review_request"]["sha256"],
            "the review response names another request record than the one this approval pins")
    covered = json.loads(read_pin(record["review_request"]))["files"]
    require(covered.get(record["spec"]["path"]) == record["spec"]["sha256"]
            and all(v in covered.values() for v in first.values()),
            "the batch review does not cover the spec and the first plans")
    require(isinstance(record["reviewer"], str) and record["reviewer"].strip(), "reviewer identity missing")
    require((at or now()) <= batch_valid_until(spec, record), "the batch approval is past its validity")
    return record, spec


def rebuild_plan(spec, record, key, plan):
    """[R1-3, R2-nb-2] The plan the pinned generator produces for this member's item and action key. Fixed fields
    come from the member's (run, k), the spec, the pinned originals and the chain constants; only the enumerated
    dynamic pins are taken from the submitted plan: a launch's control files and manifest (checked by task_config /
    check_manifest and below) and a readback's target-launch pin (which must be the member's launch SHA)."""
    import prepare_rerun_v1 as prep
    launch, _ = original()
    bundle_root = path_for(WORK, BUNDLE)
    if key == "upload":
        return prep.plan(BUNDLE, "upload", bundle_root, spec["limits"]["upload"],
                         {"kind": "a4_bundle", "files": prep.bundle_files()})
    identity = rerun_identity(record["run_id"], record["k"], WORK)
    if key == "launch":
        return prep.plan(identity["entry"], "task-launch", identity["task_root"], spec["limits"]["launch"],
                         {"stage": STAGE, "bundle": {"entry": BUNDLE, "root": bundle_root, "files": prep.bundle_files()},
                          "role_stores": evo_roles(launch["payload"]["role_stores"]),  # 241 evo (2026-11-12)
                          "codec_task": launch["payload"]["codec_task"],
                          "files": plan["payload"]["files"], "manifest": plan["payload"]["manifest"]})
    require(key in ("readback1", "readback2", "readback3"), "member action key differs")
    launch_sha = record["plan_sha256"]["launch"]
    target = plan["payload"]["target_plan"]
    require(isinstance(target, dict) and set(target) == {"path", "sha256"} and target["sha256"] == launch_sha,
            "readback targets another launch plan")
    json_pin(target)  # the pinned bytes exist and are the launch SHA
    return prep.plan(identity["readbacks"][int(key[-1]) - 1], "task-readback", identity["task_root"],
                     spec["limits"]["readback"],
                     {"target_plan": target, "target_entry": identity["entry"], "target_plan_sha256": launch_sha,
                      "legacy": False, "proc_scope": PROC_SCOPE})


def check_batch_member(record, plan, plan_sha, *, at=None):
    """A member record (design v4 §3.5): one item's plan, admitted under the batch approval only when it is exactly
    the pinned generator's plan for that item. Returns the normalized view: the member plus the batch approval's
    request, reply, times, review pins and reviewer, and the spec."""
    exact(record, {"schema", "run_id", "k", "manifest_sha256", "plan_sha256", "batch_approval", "spec"},
          "batch member")
    require(record["schema"] == BATCH_MEMBER_SCHEMA and valid_sha(record["manifest_sha256"]), "batch member differs")
    batch, spec = check_batch_approval(json_pin(record["batch_approval"]), at=at)
    require(record["spec"] == batch["spec"], "the member names another batch spec")
    pairs = [[r, k] for r, k, _ in spec["items"]]
    item = [record["run_id"], record["k"]]
    require(item in pairs, "(run, k) is not an item of the approved batch")
    index = pairs.index(item)
    shas = record["plan_sha256"]
    want = {"launch", "readback1", "readback2", "readback3"} | (
        {"upload"} if index == 0 and spec["with_upload_first"] else set())
    require(isinstance(shas, dict) and set(shas) == want and all(valid_sha(v) for v in shas.values()),
            "the member names another action set")
    if index == 0:
        require(shas == batch["first_plan_sha256"], "item 1's plans differ from the approved first plans")
    validate_plan(plan)
    key = action_key(plan)
    require(shas.get(key) == plan_sha, "the member names another plan for %s" % key)
    require(canonical(plan) == canonical(rebuild_plan(spec, record, key, plan)),
            "the plan differs from the pinned generator's plan for this item")
    if key != "upload":
        launch_plan = plan if key == "launch" else json_pin(plan["payload"]["target_plan"])
        identity = task_entry_identity(launch_plan["entry"])
        manifest = json_pin(launch_plan["payload"]["manifest"])
        policy_file = launch_plan["payload"]["files"]["policy_%s.json" % identity["run_id"]]
        require(identity["run_id"] == record["run_id"] and identity["k"] == record["k"]
                and launch_plan["payload"]["manifest"]["sha256"] == record["manifest_sha256"],
                "the member binds another run, reservation or manifest")
        require(manifest["W_seconds"] == spec["W_seconds"], "the plan's W differs from the approved spec")
        require(json_pin(policy_file)["calibration_pilot"]["expires_at"] == spec["auth_expires_at"],
                "the plan's run authorization expiry differs from the approved spec")
    return dict(record, request_verbatim=batch["request_verbatim"], user_reply_verbatim=batch["user_reply_verbatim"],
                requested_at_utc=batch["requested_at_utc"], replied_at_utc=batch["replied_at_utc"],
                review_response=batch["review_response"], review_request=batch["review_request"],
                reviewer=batch["reviewer"], batch_spec=spec, batch_valid_until_utc=batch_valid_until(spec, batch)
                .isoformat())


# ----------------------------------------------------------- the target's own process tree (round 2 item 4)
HEX64 = r"[0-9a-f]{64}"
NUM = r"[0-9eE.+-]+"


def target_tree(rows, identity, spec_sha, launch_sha=None):
    """PIDs of the authorized target's own processes in a probe, identified by their exact reviewed command lines
    and their parent/session chain: watchdog (session leader) -> supervise -> stage batch -> run-one ->
    multiprocessing helpers. A mere mention of the task root identifies nothing."""
    py = re.escape(WORK + "/env/sf_server_cu128/bin/python")
    b, r = re.escape(path_for(WORK, BUNDLE)), re.escape(identity["task_root"])
    launch = re.escape(launch_sha) if launch_sha else HEX64
    spec = re.escape(spec_sha)
    forms = {
        "watchdog": re.compile(r"%s -I -B %s/a4_detached_supervisor_v15\.py watchdog %s %s" % (py, b, r, launch)),
        "supervise": re.compile(r"%s -I -B %s/a4_detached_supervisor_v15\.py supervise %s %s \d+" % (py, b, r, launch)),
        "batch": re.compile(r"%s -I -B %s/a4_remote_stage_v17r\.py batch --spec %s/task_spec\.json --spec-sha256 %s "
                            r"--supervised-deadline %s --supervised-deadline-utc \S+" % (py, b, r, spec, NUM)),
        "run-one": re.compile(r"%s -I -B %s/a4_remote_stage_v17r\.py run-one --spec %s/task_spec\.json --spec-sha256 %s "
                              r"--index 0 --admission [1-5] --admitted-monotonic %s --supervised-deadline-monotonic %s "
                              r"--auth-deadline-monotonic %s --auth-expires-at \S+" % (py, b, r, spec, NUM, NUM, NUM)),
        "helper": re.compile(r"%s -B -I -c from multiprocessing\.(?:spawn import spawn_main; spawn_main\(tracker_fd=\d+, "
                             r"pipe_handle=\d+\) --multiprocessing-fork|resource_tracker import main;main\(\d+\))" % py)}
    parent_kind = {"supervise": "watchdog", "batch": "supervise", "run-one": "batch", "helper": "run-one"}
    kinds = {}
    for row in rows:
        for kind, pattern in forms.items():
            if pattern.fullmatch(row["args"]):
                kinds[row["pid"]] = kind
    leaders = [row for row in rows if kinds.get(row["pid"]) == "watchdog" and row["sid"] == row["pid"]]
    if len(leaders) != 1:
        return set()
    session = leaders[0]["pid"]
    tree, grown = {session}, True
    while grown:
        more = {row["pid"] for row in rows if row["pid"] not in tree and row["ppid"] in tree and row["sid"] == session
                and kinds.get(row["pid"]) in parent_kind and kinds.get(row["ppid"]) == parent_kind[kinds[row["pid"]]]}
        grown = bool(more)
        tree |= more
    return tree


def validate_approval(approval, plan, plan_sha, request_sha, *, at_open, policy=None, record_root=None):
    """v23's approval checks with the per-rerun user approval and coexistence_evidence_v2 (design §5). Round 2:
    the probe is re-validated as the registered single-use probe; the expiry is bounded by the window's end; a
    readback's timing is derived from the policy (`policy`, `record_root`: the caller's own reads)."""
    exact(approval, {"schema", "contract_id", "attempt_number", "entry", "action", "plan_sha256",
                     "request_document_sha256", "review_status", "review_response", "user_approval_verbatim",
                     "occupancy_window_id", "occupancy_hold_user_guaranteed", "occupancy_released_user_confirmed",
                     "vpn_connected_user_confirmed", "vpn_evidence", "local_awake_user_confirmed",
                     "K_mainline_mutex_released_user_confirmed", "expires_at", "server_expires_at",
                     "clock_measurement", QUIET, RUNNING, GPU_QUIET, "rerun_approval", "coexistence", "monitor",
                     "monitor_not_before"}, "A4 approval")
    require(approval["schema"] == APPROVAL_SCHEMA and approval["contract_id"] == CONTRACT
            and approval["attempt_number"] == 1 and approval["entry"] == plan["entry"]
            and approval["action"] == plan["action"] and approval["plan_sha256"] == plan_sha
            and approval["request_document_sha256"] == request_sha and approval["review_status"] == "PASS",
            "A4 approval identity/review differs")
    record = check_rerun_approval(json_pin(approval["rerun_approval"]), plan, plan_sha)
    require(approval["user_approval_verbatim"] == record["user_reply_verbatim"], "approval reply differs from the record")
    require(read_pin(approval["review_response"]) == read_pin(record["review_response"]), "review pin differs")
    require(approval["occupancy_window_id"] == HOLD and approval["occupancy_hold_user_guaranteed"] is True
            and approval["occupancy_released_user_confirmed"] is False and approval["vpn_connected_user_confirmed"] is True
            and approval["local_awake_user_confirmed"] is True
            and approval["K_mainline_mutex_released_user_confirmed"] is True
            and type(approval[QUIET]) is int and approval[QUIET] >= 60, "A4 hold/VPN/wake/mutex/quiet differ")
    when = now()
    vpn = json_pin(approval["vpn_evidence"])
    require(vpn["argv"] == ["rasdial"] and vpn["exit_code"] == 0 and vpn["method_sha256"] == sha(VPN_METHOD) == VPN_METHOD_SHA
            and vpn["require_escalated"] is True and re.search(r"(?m)^\s*NEWSLAB442\s*$", vpn["stdout"]) is not None
            and 0 <= (when - instant(vpn["observed_at_utc"])).total_seconds() <= (300 if at_open else 900),
            "A4 no-argument rasdial evidence is missing or stale")
    co = approval["coexistence"]
    exact(co, {"listed_gpu_jobs", "records", "window_confirmation", "observed", "probe"}, "coexistence block")
    if record.get("batch_spec") is not None:  # amendment v5.2 [R1-4]: exactly the approved window and job records
        check_batch_window(record["batch_spec"], (co["window_confirmation"] or {}).get("sha256"), co["records"])
    require(isinstance(co["listed_gpu_jobs"], list) and set(co["listed_gpu_jobs"]) == set(co["records"]),
            "listed GPU jobs must each have a record")
    for job, item in co["records"].items():
        exact(item, {"decision", "reply"}, "coexistence record")
        coexist.check_record(job, read_pin(item["decision"]), read_pin(item["reply"]))  # authorizes exactly this job
    probe_text = check_probe_evidence(co["probe"], plan["entry"], when)  # the registered probe, at gate and runner
    rows, apps = coexist.parse_rows(probe_text)
    require(co["observed"] == coexist.classify(rows, apps), "observations differ from the pinned probe")
    window = json_pin(co["window_confirmation"], canonical_required=False)
    require(set(window["listed_gpu_jobs"]) == set(co["listed_gpu_jobs"]), "window confirmation lists other jobs")
    flags = coexist.approval_flags(co["observed"], co["listed_gpu_jobs"])
    require(approval[GPU_QUIET] is flags[GPU_QUIET] and approval[RUNNING] is flags[RUNNING],
            "R1 / RUNNING flags differ from the coexistence evidence")
    coexist.check_coverage(co["observed"], set(co["listed_gpu_jobs"]), True)
    clock = json_pin(approval["clock_measurement"], canonical_required=False)
    require(clock["schema"] == "skillformer_server_clock_offset_measurement_v1" and clock["contract_id"] == CONTRACT
            and 0 <= clock["round_trip_seconds"] <= 10 and type(clock["server_clock_offset_seconds"]) is int
            and abs(clock["server_clock_offset_seconds"]) <= 3600
            and 0 <= (when - instant(clock["local_before_utc"])).total_seconds() <= 6 * 3600,
            "A4 clock is stale or invalid (each invocation takes its own measurement)")
    expiry, server = instant(approval["expires_at"]), instant(approval["server_expires_at"])
    require(abs((server - expiry).total_seconds() - clock["server_clock_offset_seconds"]) <= 1,
            "A4 expiry clock conversion differs")
    margin = math.ceil(clock["round_trip_seconds"]) + 330
    required_seconds = action_seconds(plan) + margin
    require((expiry - when).total_seconds() > required_seconds and approval[QUIET] * 60 >= required_seconds,
            "A4 approval expired or quiet/authorization window insufficient")
    require(expiry <= instant(record["replied_at_utc"]) + timedelta(days=7), "rerun approval older than 7 days")
    coexist.check_window(window, required_seconds, when)
    require(expiry <= coexist.window_end(window), "approval expiry is after the end of the confirmed window")
    if record.get("batch_valid_until_utc") is not None:  # design v4 §3.6 (code review round 1, item 1)
        require(expiry <= instant(record["batch_valid_until_utc"]),
                "approval expiry is after the batch validity (window end, reply + 7 days, fixed deadline)")
    if plan["action"] == "task-readback":  # design §5.2 timing from policy-bound evidence (round 2 item 6)
        require(policy is not None and record_root is not None, "readback timing needs the policy and record root")
        readback_timing(policy, plan, approval, record_root, when)
    else:
        require(approval["monitor"] is None and approval["monitor_not_before"] is None, "monitor only for readbacks")
    cutoff = server - timedelta(seconds=margin)
    if plan["action"] == "task-launch":
        _, _, auths = task_config(plan)
        require(rerun_storage_scope(plan["limits"]["output_bytes"]) in record["request_verbatim"],
                "user did not approve the rerun storage scope")
        for auth in auths.values():
            require(cutoff >= instant(auth["expires_at"])
                    > server - (expiry - when) + timedelta(seconds=action_seconds(plan)),
                    "projected run authorization expiry is outside the server authorization window")
    return cutoff
