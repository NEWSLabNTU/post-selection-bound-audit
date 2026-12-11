"""a4_action_common_v26j (chain s2ej: amendment v6.4 cap; package 2j, 2026-11-19; PACKAGE2J_V64_CAP_DESIGN_V3.md section 3, design PASS CODEX_REVIEW_ATTEMPT64).
Derived from the frozen a4_action_common_v26i (e7b1d27d...) by P2J_BUILD_PARTS/derive_chain_s2ej.py.
Changes: P2J on the path; V64_EXCERPT_SHA256 (e4c19638...) and V64_SECONDS = 64,800 replace the V63 constants; v64_cap_rule (the v63_cap_rule structure with config key `v64` and exactly 64,800 s for U-length non-E-det batches) replaces v63_cap_rule and its call; CHAIN_FILES names prepare_step2_v2d and finish_proven_withdraw_v1j in P2J; chain s2ej names in the code body (common/gate/runner v26j, accept v17j, accept_evidence v2j, bindings v2j, executor v16j, finisher v1j, prepare_step2_v2d); supervisor v17i and remote v18i are byte copies under their own names; provenance comments unchanged; nothing else.
Predecessor text follows.

a4_action_common_v26i (chain s2ei: watchdog receipt budget; package 2i, 2026-11-17; PACKAGE2I_RECEIPT_BUDGET_DESIGN_V2.md section 2, design PASS CODEX_REVIEW_ATTEMPT57).
Derived from the frozen a4_action_common_v26f (2d1d7651...) by P2I_BUILD_PARTS/derive_chain_s2ei.py.
Changes: P2I on the path; CHAIN_FILES names the i files and P2I/finish_proven_withdraw_v1i.py (design V2 B1); chain s2ei names in the code body (common/gate/runner v26i, accept v17i, accept_evidence v2i, bindings v2i, remote v18i, supervisor v17i, executor v16i, finisher v1i); provenance comments unchanged; nothing else.
Predecessor text follows.

a4_action_common_v26f (chain s2ef: batch-E launch fix; package 2f, 2026-11-16; PACKAGE2F_LAUNCH_FIX_DESIGN_V3.md section 2, design PASS CODEX_REVIEW_ATTEMPT42).
Derived from the frozen a4_action_common_v26c (392c3690..., chain s2ec, frozen) by P2F_BUILD_PARTS/derive_chain_s2ef.py.
Changes: P2F on the path; CHAIN_FILES names the f files plus P2F/attempt_ledger_v2f.py and P2F/finish_proven_withdraw_v1.py; new ledger_v2f_for and proven_withdraw (design V3 2.2 / 3A.3, shared by gate v26f record-result and finish_proven_withdraw_v1); chain s2ef names in the code body (common/gate/runner v26f, accept v17f, accept_evidence_v2f, executor v16f, bindings_s2_v2f, remote v18f); supervisor v17 unchanged (byte-identical copy beside this file); nothing else.
Predecessor text follows.

a4_action_common_v26c (chain s2ec: batch E under amendment v6.3; package 2e, 2026-11-16; PACKAGE2E_RUNCAP_DESIGN_V2.md section 3.2, design PASS CODEX_REVIEW_ATTEMPT40).
Derived from the frozen a4_action_common_v26 (700b4a60..., chain s2e, frozen) by P2E_BUILD_PARTS/derive_chain_s2ec.py.
Changes: the amendment v6.3 cap rule (v63_cap_rule) replaces the single `seconds <= RUN_SECONDS_MAX` check in task_config: segment from the pinned prepare config, every request cross-checked through e_row, then exactly 36,000 s with the confirmed v6.3 text for 38,400-update non-E-det batches and at most 21,600 s without the pin otherwise; prepare_step2_v2c from P2E (P2E first on the path); chain s2ec names in the code body (common/gate/runner v26c, accept v17c, accept_evidence_v2c, executor v16c, bindings_s2_v2c, prepare_step2_v2c); supervisor v17 and remote v18 unchanged (byte-identical copies beside this file); nothing else.
Predecessor text follows.

Local plan, approval, ledger and sequence validation for batch E (common v26, chain s2e; package 2b, 2026-11-14;
PACKAGE2B_DESIGN_ADDENDUM_V3.md section 7, design PASS CODEX_REVIEW_ATTEMPT20). Derived from the frozen common v25
(472bf150..., chain s2, still serving the pre-U calibration batch) by P2B_BUILD_PARTS/derive_common_v26.py. Changes:
- profile purpose engineering_coverage_E: entries a4_s2e_<plan8>_b<n> (readbacks _r1..r3, evidence _e1..e4, bundle
  <entry>_bundle), plan folder a4_s2e_plan (e_plan.json and the three U source files, from make_e_plan_v1);
- chain files: common/gate/runner v26, supervisor v17, remote v18, accept v17, accept_evidence_v2, executor v16, ledger
  v2, prepare v2, stage v20 (the P2B folder first on the path); the bundle replaces stage v19 / supervisor v16 by stage
  v20 / supervisor v17 and adds stage v20's closure; the server command forms name them;
- task_config re-runs prepare_step2_v2 with the FROZEN snapshot {histories, rulings, gates, lock} taken from the launch
  payload's pinned continuation.json, gates.json and q_lock.json, so validation never reads the live ledger or the
  registry; control files may include gates.json, q_lock.json and joint_identity_decision.json; max_parallel is
  prepare's (Q1/Q1c 1, E-det pair 2 with its flag, Q2 2 only with a COMPLETE_VALID release-2 triple state);
- rows and ledger: the batch row of a run id is derived from e_roster_v2 through make_e_plan_v1.segment_rows (the plan's
  own generator); the ledger is attempt_ledger_v2 for the batch's plan, segment, attention and Q lock.
Everything else (approval, VPN, probe, clock, coexistence, conflict, sequences, storage, C7 admission) is v25's.

v25 text follows.

Local plan, approval, ledger and sequence validation for the step-2 profile (common v25, chain s2; package 2a).

Design: PACKAGE2_DESIGN_ADDENDUM_V2.md (design PASS CODEX_REVIEW_ATTEMPT14), sections 2, 3.1-3.7. This module serves
only the profile `stage2_batch` (purpose u_calibration_2h in package 2a). Like common v24 it imports common v23 only for
the helpers that do not depend on a batch (pins, policy reads, roots, names, file checks, conflict) and the 241 site
modules (wire, transport, probe) first; it inherits NOTHING of the diag_rerun profile (V10.1 section 2): no one-run
roster, no 57,600 s cap, no rerun eligibility, classification, reservation, approval, delegation, batch approval or
monitor rule. Everything profile-specific is new here:
- identity: task entry a4_s2u_<plan8>_b<n> (task root <WORK>/<entry>), readbacks <entry>_r1..r3 (stage 1), evidence
  readbacks <entry>_e1..e4 (C7), the code bundle <entry>_bundle, the plan folder a4_s2u_plan (v23 ROOT_NAME needs the
  a4_ prefix); attempt ids s2_k<k>_<run_id> come from prepare_step2_v1;
- task_config: the launch payload pins the prepare config; prepare_step2_v1.build is re-run and every control and plan
  file must equal its output byte for byte (generated, never hand-edited); calibration is serial (max_parallel 1);
- the bundle: the reviewed 241 rerun bundle (a4_dr_bundle2, 43 files, pinned through its launch plan) with supervisor
  v15 and stage v17r replaced by supervisor v16 and stage v19, plus stage v19's REVIEWED closure;
- admission (design 3.1, 3.7): a launch requires the exact bundle and plan-folder uploads, no other active occupancy
  (v23 conflict), and for every run of the spec the attempt ledger's state launchable (no pending launch,
  requeue-eligible) with the spec's attempt id equal to s2_k<attempts+1>_<run_id>;
- readback sequence r1..r3 with the proven-transport predecessor rule; evidence readbacks e1..e4 need the task's
  occupancy RELEASED with a COMPLETE terminal_by_readback (stage 1 registered), each after the previous one closed;
- approval: one action per user approval (design 3.4: no batch-call wrapping), reply token bound to the whole request
  body; VPN (bare rasdial), the registered fresh single-use CLEAR probe and the clock measurement as in v24;
  coexistence per the user's 2026-11-13 relaxation: other users' processes are recorded, never blocking (no job
  records, no quiet window, no window confirmation).
"""
from __future__ import annotations

import copy
import hashlib
import json
import math
import re
import sys
from datetime import timedelta
from pathlib import Path

HERE = Path(__file__).resolve().parent
STEP2 = HERE.parent
B3 = STEP2.parent
P1 = B3 / "POST_20261110_FORMAL_CHAIN_V1"
P2B = STEP2 / "P2B"
P2E = STEP2 / "P2E"  # v26c
P2F = STEP2 / "P2F"  # v26f
P2I = STEP2 / "P2I"  # v26i
P2J = STEP2 / "P2J"  # v26j
SITE241 = P1 / "RERUN_V1_241"
DIAG = B3 / "POST_20261108_DIAG_BATCH_V1"
sys.path[:0] = [str(HERE), str(P2J), str(P2I), str(P2F), str(P2E), str(P2B), str(STEP2), str(SITE241), str(P1), str(DIAG)]
sys.path.extend(str(p) for p in (B3.parents[2] / "tools", B3 / "POST_20261108_STABILIZED_DEPLOY_V1/DEPLOY_DRAFTS_V5/bundle",
                                 B3 / "POST_20261108_RAW_STAB_DIAG_V1"))  # the step-2 closure folders (as s2_paths_v1)
# 241 site: these site modules are imported first, so every later import of these names (v23 included) resolves to them
import a4_action_wire_v3 as _site_wire  # noqa: E402
import first_d0_server_request_runner_v3 as _site_transport  # noqa: E402
import readonly_server_probe_v2 as _site_probe  # noqa: E402,F401
import a4_action_common_v23 as v23  # noqa: E402  (puts its own folders on the path)
from a4_action_common_v23 import (  # noqa: E402
    ACTIVE, ALL_AUTH, AUDIT_SCHEMA, CONTRACT, ENTRY_SCHEMA, GATE_OVERHEAD_SECONDS, GATE_WRITER_SHA, HANDSHAKE_SECONDS,
    LIVE_POLICY, PLAN_SCHEMA, PREREG_SHA, PROC_SCOPE, RELEASE_OUTCOMES, SIGNAL_SCOPE, SUMMARY_SCHEMA, TOOLS,
    UNKNOWN_SCOPE, VPN_METHOD, VPN_METHOD_SHA, WORK, BATCH_READBACK_MIN, BATCH_WIRE_CAP, CHILD_LOG_BYTES,
    POST_LOAD_WAITS_BYTES, BATCH_METADATA_BYTES, MAX_BATCH_OUTPUT_BYTES, canonical, digest, entry_name, exact,
    file_shas, instant, json_pin, load_exact, now, path_for, read_file, read_pin, read_policy, require, root_path,
    sha, timeouts, valid_sha, verify_files,
)
from a4_detached_process_v3 import times as detached_times  # noqa: E402
from a4_action_wire_v3 import GPU_OBSERVATION_CAP  # noqa: E402

previous = v23.previous
SITE = "10.4.42.241"
GPU0_UUID = "GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f"
TRANSPORT_DIR = SITE241  # the reviewed 241 transport, loaded by path and SHA (as common v24)
TRANSPORT_SHA = "6af123c0de240ba80638fd156e4c18b806a65d50aae1b1a45b75b244784fa224"
require(WORK == _site_wire.WORK == "/home/thsxw/skillformer_obs_boundary_v1" and _site_transport.HOST == "thsxw@" + SITE
        and sha(SITE241 / "first_d0_server_request_runner_v3.py") == TRANSPORT_SHA, "241 site modules differ")
SHARED, DETACHED, DEPLOY = v23.SHARED, v23.DETACHED, v23.DEPLOY

STAGE = "stage2_batch"
PURPOSE = "engineering_coverage_E"
SPEC_SCHEMA = "skillformer_stage2_batch_v3"
APPROVAL_SCHEMA = "skillformer_s2_action_approval_v1"
USER_APPROVAL_SCHEMA = "skillformer_s2_user_approval_v1"
PLAN_ENTRY = "a4_s2e_plan"
TASK_PATTERN = re.compile(r"a4_s2e_([0-9a-f]{8})_b([1-9][0-9]{0,2})")
READBACK_PATTERN = re.compile(r"(a4_s2e_[0-9a-f]{8}_b[1-9][0-9]{0,2})_r([123])")
EVIDENCE_PATTERN = re.compile(r"(a4_s2e_[0-9a-f]{8}_b[1-9][0-9]{0,2})_e([1-4])")
BUNDLE_PATTERN = re.compile(r"(a4_s2e_[0-9a-f]{8}_b[1-9][0-9]{0,2})_bundle")
EXTRA_CONTROLS = frozenset({"gates.json", "q_lock.json", "joint_identity_decision.json", "continuation.json"})
CONTROL_RE = re.compile(r"(request|policy)_[a-z0-9_]{1,24}\.json")
EVIDENCE_AUTH = frozenset(v23.COMMON_AUTH | {"server_task_evidence_read_authorized"})
AUTH = dict(v23.AUTH, **{"task-evidence-readback": EVIDENCE_AUTH})
require(EVIDENCE_AUTH <= ALL_AUTH, "the evidence readback flags must be known to the policy writer")
MAX_RUNS = 23
MAX_ADMISSIONS = 5
RUN_OUTPUT_BYTES = 46137344  # v23 RUN_LIMITS output_bytes, the reviewed per-run training output budget
RUN_SECONDS_MAX = 6 * 3600  # user, 2026-11-09: a run's hard cap at most 6 h (v6.3: E-det and non-U-length batches)
V64_EXCERPT_SHA256 = "e4c19638e528c9c02d7b4c923705caeb5015265f41f1aec309efc60d92b37440"  # v26j: amendment v6.4 V2
V64_SECONDS = 64800  # v26j: the v6.4 per-run cap for U-length non-E-det rows (amendment v6.4 V2)
U_LENGTH = 38400  # v26c: the confirmed U; v6.3 covers rows of exactly this many updates
W_MIN, W_MAX = 4 * 3600, 72 * 3600  # batch supervised window beyond the runs' own T (user sets it at approval)
EVIDENCE_WIRE_CAP = 1536 << 20  # base64 of gzip: six full calibration runs fit (recorder files dominate)

# The reviewed 241 rerun launch plan whose bundle (a4_dr_bundle2) and role-store / codec-1 links the step-2 bundle and
# launch start from (BATCH_LIVE5 qout1001, the last reviewed 241 launch)
TEMPLATE_LAUNCH = {"path": str(SITE241 / "BATCH_LIVE5" / "B_qout1001" / "LAUNCH_FINAL.json"),
                   "sha256": "c18d3530876f418f0cb67e78f3d27f986026627e5c04fa0a45dfed7f7c5e6039"}
DROPPED_FROM_TEMPLATE = ("a4_detached_supervisor_v15.py", "a4_remote_stage_v17r.py")
CHAIN_FILES = {"a4_detached_supervisor_v17i.py": HERE, "a4_detached_remote_v18i.py": HERE,
               "a4_detached_accept_v17j.py": HERE, "accept_evidence_v2j.py": HERE, "a4_action_common_v26j.py": HERE,
               "a4_action_gate_v26j.py": HERE, "a4_action_runner_v26j.py": HERE, "execute_delegated_action_v16j.py": HERE,
               "attempt_ledger_v2.py": P2B, "attempt_ledger_v2f.py": P2F, "finish_proven_withdraw_v1j.py": P2J, "step2_entries_v1.py": STEP2, "prepare_step2_v2d.py": P2J,
               "make_e_plan_v1.py": P2B, "edet_triple_state_v1.py": P2B, "edet_report_v3.py": P2B,
               "q_lock_registry_v1.py": P2B, "lock_q_grid_v3.py": P2B, "a4_remote_stage_v20.py": P2B}
CLOSURE_FOLDERS = (P2B, P1, B3 / "POST_20261108_STABILIZED_DEPLOY_V1/DEPLOY_DRAFTS_V5/bundle",
                   B3 / "POST_20261108_RAW_STAB_DIAG_V1", SITE241)
STEP2_EVIDENCE_SCOPE = ("read, for each run of the batch, only training/completion.json, the per-admission GPU "
                        "observations and child logs (stage 1); checkpoints, snapshots, the provenance and the other "
                        "evidence files stay on the server as size and SHA pins")
C7_SCOPE = ("evidence readback (read-only): for the listed runs only, the files in artifacts v8 RETURNED_PATHS "
            "(prefix curve, failure record, rescale log, provenance, recorder steps/diagnostics/TRUNCATED) that the "
            "supervisor pinned, each equal to its pinned size and SHA; never checkpoints, prefix checkpoints, "
            "snapshots or completion.json; no writes, no signals, no process census")


def _stage():
    import a4_remote_stage_v20 as stage  # P2B is first on the path; the stage of chain s2e
    return stage


def chain_pins():
    """SHA of every step-2 chain file and of the shared helpers it runs with."""
    return {**{name: sha(folder / name) for name, folder in CHAIN_FILES.items()},
            "a4_detached_process_v3.py": sha(DETACHED / "a4_detached_process_v3.py"),
            **{name: sha(SHARED / name) for name in ("a4_action_common_v7.py", "a4_action_runner_v7.py",
                                                     "a4_action_remote_v7.py")},
            "a4_action_common_v23.py": sha(DIAG / "a4_action_common_v23.py"),
            "a4_detached_supervisor_scan_v1.py": sha(DEPLOY / "a4_detached_supervisor_scan_v1.py"),
            # code review round 1 B1: artifacts v8's own imports travel in the detached payload too
            "formal_data_boundary_v3.py": sha(closure_path("formal_data_boundary_v3.py")),
            "failure_kind_v1.py": sha(closure_path("failure_kind_v1.py")),
            "stabilization_artifacts_v8.py": sha(P1 / "stabilization_artifacts_v8.py"),
            "a4_action_wire_v3.py": sha(SITE241 / "a4_action_wire_v3.py")}


# ------------------------------------------------------------------------------------------------ identities
def task_identity(entry):
    """Names and paths of one step-2 batch entry."""
    match = TASK_PATTERN.fullmatch(entry)
    require(match is not None, "not a step-2 task entry: " + str(entry))
    root = path_for(WORK, entry)
    return {"entry": entry, "plan8": match.group(1), "batch": int(match.group(2)), "task_root": root,
            "bundle_entry": entry + "_bundle", "bundle_root": path_for(WORK, entry + "_bundle"),
            "readbacks": [entry + "_r%d" % i for i in (1, 2, 3)], "evidence": [entry + "_e%d" % j for j in (1, 2, 3, 4)]}


def action_kind(plan):
    """('upload', 'bundle'|'plan'), ('task-launch', identity), ('task-readback', (identity, i)) or
    ('task-evidence-readback', (identity, j))."""
    action, entry = plan["action"], plan["entry"]
    if action == "upload":
        if entry == PLAN_ENTRY:
            return action, "plan"
        match = BUNDLE_PATTERN.fullmatch(entry)
        require(match is not None, "step-2 upload entry differs")
        task_identity(match.group(1))
        return action, "bundle"
    if action == "task-launch":
        return action, task_identity(entry)
    pattern = READBACK_PATTERN if action == "task-readback" else EVIDENCE_PATTERN
    require(action in ("task-readback", "task-evidence-readback"), "step-2 action differs")
    match = pattern.fullmatch(entry)
    require(match is not None, "step-2 readback entry differs")
    return action, (task_identity(match.group(1)), int(match.group(2)))


# ------------------------------------------------------------------------------------------------ bundle
def template_launch():
    return json_pin(TEMPLATE_LAUNCH)


def closure_path(name):
    """Local path of a stage v20 REVIEWED closure file with exactly its reviewed bytes."""
    return Path(_closure_source(name, _stage().REVIEWED[name])["path"])


def _closure_source(name, expected):
    for folder in CLOSURE_FOLDERS:
        path = folder / name
        if path.is_file() and sha(path) == expected:
            return {"path": str(path), "sha256": expected}
    raise ValueError("no local source with stage v20's reviewed bytes for " + name)


def bundle_files():
    """{name: {path, sha256}} of the step-2 code bundle (local sources)."""
    stage = _stage()
    template = template_launch()["payload"]["bundle"]["files"]
    require(len(template) == 43 and all(name in template for name in DROPPED_FROM_TEMPLATE),
            "template bundle file set differs")
    files = {name: dict(pin) for name, pin in template.items() if name not in DROPPED_FROM_TEMPLATE}
    for name, expected in stage.REVIEWED.items():
        if name in files:
            require(files[name]["sha256"] == expected, "template bundle and stage v20 closure differ on " + name)
        else:
            files[name] = _closure_source(name, expected)
    files["a4_remote_stage_v20.py"] = {"path": str(P2B / "a4_remote_stage_v20.py"),
                                       "sha256": sha(P2B / "a4_remote_stage_v20.py")}
    files["a4_detached_supervisor_v17i.py"] = {"path": str(HERE / "a4_detached_supervisor_v17i.py"),
                                              "sha256": sha(HERE / "a4_detached_supervisor_v17i.py")}
    return files


def check_bundle(files):
    expected = file_shas(bundle_files())
    exact(files, set(expected), "step-2 bundle")
    verify_files(files)
    require(file_shas(files) == expected, "step-2 bundle SHAs differ from the template bundle plus the step-2 closure")


# ------------------------------------------------------------------------------------------------ storage
def run_storage_bytes():
    """Every writer's own allowance for one run (as common v23/v24): the training output budget, the prefix allowance,
    the recorder cap and per admission two child logs, two GPU observations and the post-load wait log."""
    from stabilization_artifacts_v8 import prefix_storage_bytes
    from formal_training_boundary_v17 import RECORDER_QUOTA_BYTES
    admission = 2 * CHILD_LOG_BYTES + 2 * GPU_OBSERVATION_CAP + POST_LOAD_WAITS_BYTES
    return RUN_OUTPUT_BYTES + prefix_storage_bytes(RUN_OUTPUT_BYTES) + RECORDER_QUOTA_BYTES + MAX_ADMISSIONS * admission


def batch_output_bytes(runs):
    require(type(runs) is int and 1 <= runs <= MAX_RUNS, "run count differs")
    return runs * run_storage_bytes() + BATCH_METADATA_BYTES


def storage_scope(output_bytes, runs):
    return ("server storage for the %d runs under the task root, at most %d bytes in total, the sum of every writer's "
            "own allowance per run (training output %d bytes, prefix allowance, recorder cap at peak, per admission "
            "two child logs, two GPU observations and the post-load wait log), plus the batch state and result files; "
            "nothing is deleted" % (runs, output_bytes, RUN_OUTPUT_BYTES))


# ------------------------------------------------------------------------------------------------ task config
def prepared(config_pin, frozen=None):
    """Re-run the deterministic generator from the pinned config and, for a continuation, the FROZEN snapshot (never the
    live ledger: code review round 1 B3)."""
    import prepare_step2_v2d as prep
    return prep.build(json_pin(config_pin, canonical_required=False), frozen)


def continuation_snapshot(payload):
    """The immutable snapshot of a batch-E launch plan (v26): {histories, rulings} from its pinned continuation.json
    (empty when no row has an attempt), gates from its pinned gates.json and the lock bytes from its pinned q_lock.json
    (None outside lock-gated segments). Never None: every validation re-runs prepare from this snapshot."""
    files = payload["files"]
    require("gates.json" in files, "a batch-E launch pins its gates record")
    histories, rulings = {}, {}
    if "continuation.json" in files:
        record = json.loads(read_pin(files["continuation.json"]))
        histories, rulings = record["histories"], record["rulings"]
    lock = read_pin(files["q_lock.json"]) if "q_lock.json" in files else None
    return {"histories": histories, "rulings": rulings, "gates": json.loads(read_pin(files["gates.json"])),
            "lock": lock}


def plan_rulings(launch_plan):
    """{run_id: tier-B rulings} registered in the launch's frozen snapshot (code review round 1 B4): every admission and
    ledger transition of this batch's rows uses exactly these."""
    snap = continuation_snapshot(launch_plan["payload"])
    return {} if snap is None else dict(snap["rulings"])


def task_config(plan, *, ready=True):
    """The batch's spec, requests and authorizations, each equal to prepare_step2_v2d's output for the pinned config."""
    require(ready is True, "step-2 plans are generated READY; drafts are not used")
    stage = _stage()
    payload, root = plan["payload"], plan["remote_root"]
    exact(payload, {"stage", "bundle", "plan_folder", "prepare", "role_stores", "codec_task", "files"}, "s2 payload")
    require(payload["stage"] == STAGE, "this chain serves only stage2_batch")
    identity = task_identity(plan["entry"])
    require(root == identity["task_root"], "task root differs")
    prep = payload["prepare"]
    exact(prep, {"config", "manifest_sha256"}, "prepare link")
    files = prepared(prep["config"], continuation_snapshot(payload))
    require(digest(files["PREPARE_MANIFEST.json"]) == prep["manifest_sha256"], "prepare manifest differs")
    manifest = json.loads(files["PREPARE_MANIFEST.json"])
    require(manifest["entry"] == plan["entry"], "the prepared batch names another entry")
    controls = {name[5:]: raw for name, raw in files.items() if name.startswith("task/")}
    exact(payload["files"], set(controls), "step-2 control files")
    require(all(name in EXTRA_CONTROLS or name == "task_spec.json" or CONTROL_RE.fullmatch(name) for name in controls),
            "an unexpected batch-E control file")
    verify_files(payload["files"], max_files=2 * MAX_RUNS + 1 + len(EXTRA_CONTROLS))
    require(all(payload["files"][name]["sha256"] == digest(raw) for name, raw in controls.items()),
            "launch controls differ from the generated ones")
    plan_files = {name[5:]: raw for name, raw in files.items() if name.startswith("plan/")}
    folder = payload["plan_folder"]
    exact(folder, {"entry", "root", "files"}, "plan folder link")
    require(folder["entry"] == PLAN_ENTRY and folder["root"] == path_for(WORK, PLAN_ENTRY)
            and file_shas(folder["files"]) == {k: digest(v) for k, v in plan_files.items()}, "plan folder differs")
    b = payload["bundle"]
    exact(b, {"entry", "root", "files"}, "bundle link")
    require(b["entry"] == identity["bundle_entry"] and b["root"] == identity["bundle_root"], "bundle root differs")
    check_bundle(b["files"])
    template = template_launch()["payload"]
    require(payload["role_stores"] == template["role_stores"] and payload["codec_task"] == template["codec_task"],
            "role stores and codec-1 producer must be the reviewed 241 ones")
    spec = json.loads(controls["task_spec.json"])
    require(spec["schema"] == SPEC_SCHEMA and spec["stage"] == stage.STAGE and spec["purpose"] == PURPOSE
            and spec["max_parallel"] in (1, 2) and spec["module_root"] == b["root"]
            and spec["batch_output_dir"] == path_for(root, "batch")
            and 1 <= len(spec["runs"]) <= MAX_RUNS, "batch-E spec identity differs")
    requests, auths = {}, {}
    for run in spec["runs"]:
        rid = run["run_id"]
        require(run["request"]["path"] == path_for(root, "request_%s.json" % rid)
                and run["policy"]["path"] == path_for(root, "policy_%s.json" % rid)
                and run["output_dir"] == root + "/runs/%s/training" % rid, "run control paths differ")
        requests[rid] = json.loads(controls["request_%s.json" % rid])
        auths[rid] = json.loads(controls["policy_%s.json" % rid])["calibration_pilot"]
        require(requests[rid]["limits"]["output_bytes"] == RUN_OUTPUT_BYTES
                and auths[rid].get("edet_pair_parallel_authorized", False) is (
                    spec["max_parallel"] == 2 and "e_two_lane_triple_state_sha256" not in auths[rid]),
                "run limits or the parallel authorization differ")
        instant(auths[rid]["expires_at"])
    v64_cap_rule(prep["config"], spec, requests)  # v26j
    return spec, requests, auths


def v64_cap_rule(config_pin, spec, requests):
    """v26j (amendment v6.4 V2, e4c19638...; package 2j design V3 section 3): the structure of v26c's amendment v6.3 cap rule with
    the v6.4 cap. The batch's segment comes from the pinned prepare config (the spec has no segment field); every
    request is cross-checked through e_row (make_e_plan_v1.segment_rows): its row belongs to that segment and trains
    the request's updates. Then: an E-det segment keeps at most 21,600 s and no v64 pin; a non-E-det segment whose rows
    all train U_LENGTH runs at exactly 64,800 s with the confirmed v6.4 text pinned; any other batch keeps at most
    21,600 s and no pin. Mixed update counts refuse."""
    import e_roster_v2 as roster
    config = json_pin(config_pin, canonical_required=False)
    segment, v64 = config.get("segment"), config.get("v64")
    rids = [run["run_id"] for run in spec["runs"]]
    require(rids and set(rids) == set(requests), "the spec and the requests name different runs")
    updates = set()
    for rid in rids:
        request = requests[rid]
        seg_i, row = e_row(rid, request["training"]["updates"])
        require(seg_i == segment and row["updates"] == request["training"]["updates"],
                "run %s is not a row of the configured segment with these updates" % rid)
        seconds = request["limits"]["seconds"]
        require(type(seconds) is int and seconds > 0, "run limits.seconds is not a positive int")
        updates.add(row["updates"])
    require(len(updates) == 1, "a batch mixes update counts")
    (count,) = updates
    seconds = {requests[rid]["limits"]["seconds"] for rid in rids}
    if segment in roster.EDET_SEGMENTS:
        require(count == roster.EDET_UPDATES and max(seconds) <= RUN_SECONDS_MAX and v64 is None,
                "an E-det batch keeps at most 21,600 s and carries no v64 pin")
    elif count == U_LENGTH:
        require(seconds == {V64_SECONDS} and isinstance(v64, dict) and v64.get("sha256") == V64_EXCERPT_SHA256
                and digest(read_pin(v64)) == V64_EXCERPT_SHA256,
                "a 38,400-update batch-E batch runs at exactly 64,800 s with the confirmed v6.4 text pinned")
    else:
        require(max(seconds) <= RUN_SECONDS_MAX and v64 is None,
                "a batch outside amendment v6.4 keeps at most 21,600 s and carries no v64 pin")


def plan_rows(spec, requests):
    """{run_id: attempt_id} of the spec's runs; every run id must be a batch-E row (batch_row refuses otherwise)."""
    out = {}
    for run in spec["runs"]:
        rid = run["run_id"]
        batch_row(rid, requests)
        out[rid] = requests[rid]["attempt_id"]
    return out


# ------------------------------------------------------------------------------------------------ plans
def validate_plan(plan, ready=True):
    exact(plan, {"schema", "contract_id", "status", "entry", "action", "remote_root", "chain_sha256", "limits",
                 "payload"}, "step-2 action plan")
    require(plan["schema"] == PLAN_SCHEMA and plan["contract_id"] == CONTRACT
            and plan["status"] == "READY_FOR_SEPARATE_USER_APPROVAL" and ready is True
            and plan["action"] in AUTH, "step-2 action identity/readiness differs")
    entry_name(plan["entry"])
    root_path(plan["remote_root"])
    require(plan["chain_sha256"] == chain_pins(), "step-2 chain SHA differs")
    limits = plan["limits"]
    exact(limits, {"action_seconds", "gate_overhead_seconds", "return_bytes", "output_bytes"}, "step-2 limits")
    action, detail = action_kind(plan)
    if action == "upload":
        require(plan["remote_root"] == path_for(WORK, plan["entry"]) and limits["output_bytes"] is None
                and limits["gate_overhead_seconds"] == GATE_OVERHEAD_SECONDS
                and type(limits["action_seconds"]) is int and 60 <= limits["action_seconds"] <= 3600
                and type(limits["return_bytes"]) is int and 512 <= limits["return_bytes"] <= 2 << 20,  # reviewed upload: 2 MiB
                "step-2 upload root or caps differ")
        exact(plan["payload"], {"kind", "files"}, "upload payload")
        if detail == "bundle":
            require(plan["payload"]["kind"] == "a4_bundle", "upload scope differs")
            check_bundle(plan["payload"]["files"])
        else:
            require(plan["payload"]["kind"] == "a4_s2e_plan", "upload scope differs")
            files = plan["payload"]["files"]
            require(isinstance(files, dict) and "e_plan.json" in files, "the plan folder carries e_plan.json")
            verify_files(files)
            e_plan = json.loads(read_pin(files["e_plan.json"]))
            require(all(item["path"].rsplit("/", 1)[0] == path_for(WORK, PLAN_ENTRY)
                        for item in e_plan["u_sources"].values()), "the plan's U sources are not in the plan folder")
            names = {"e_plan.json"} | {item["path"].rsplit("/", 1)[1] for item in e_plan["u_sources"].values()}
            exact(files, names, "plan folder files")
        return
    require(limits["gate_overhead_seconds"] == GATE_OVERHEAD_SECONDS, "step-2 gate overhead differs")
    if action == "task-launch":
        spec, requests, _ = task_config(plan, ready=ready)
        runs = len(spec["runs"])
        t_max = max(r["limits"]["seconds"] for r in requests.values())
        require(plan["remote_root"] == detail["task_root"]
                and type(limits["action_seconds"]) is int
                and t_max + stage_guard() + W_MIN <= limits["action_seconds"] <= runs * (t_max + stage_guard()) + W_MAX,
                "step-2 batch window differs")
        require(type(limits["return_bytes"]) is int and 512 <= limits["return_bytes"] <= BATCH_WIRE_CAP
                and type(limits["output_bytes"]) is int and limits["output_bytes"] == batch_output_bytes(runs)
                <= MAX_BATCH_OUTPUT_BYTES, "step-2 output cap differs from the writers' allowances")
        detached_times(0, timeouts(limits))
        return
    identity, index = detail
    payload = plan["payload"]
    require(plan["remote_root"] == identity["task_root"] and limits["output_bytes"] is None
            and type(limits["action_seconds"]) is int and 1 <= limits["action_seconds"] <= 3600,
            "step-2 readback root or caps differ")
    if action == "task-readback":
        exact(payload, {"target_plan", "target_entry", "target_plan_sha256", "legacy", "proc_scope"}, "readback payload")
        require(payload["legacy"] is False and payload["proc_scope"] == PROC_SCOPE
                and payload["target_entry"] == identity["entry"] and limits["return_bytes"] >= BATCH_READBACK_MIN
                and limits["return_bytes"] <= BATCH_WIRE_CAP, "step-2 readback target, scope or caps differ")
    else:
        exact(payload, {"target_plan", "target_entry", "target_plan_sha256", "stage1_entry", "terminal_sha256",
                        "launch_sha256", "evidence_files"}, "evidence readback payload")
        require(payload["target_entry"] == identity["entry"] and payload["stage1_entry"] in identity["readbacks"]
                and valid_sha(payload["terminal_sha256"]) and valid_sha(payload["launch_sha256"])
                and type(limits["return_bytes"]) is int and 512 <= limits["return_bytes"] <= EVIDENCE_WIRE_CAP,
                "step-2 evidence readback target or caps differ")
        check_evidence_files(payload["evidence_files"])
    readback_plan(plan)


def check_evidence_files(request):
    """{run_id: {RETURNED_PATH: {size_bytes, sha256}}}: the stage-1 pins of exactly the files C7 reads back."""
    from stabilization_artifacts_v8 import RETURNED_PATHS
    require(isinstance(request, dict) and request and all(
        isinstance(pins, dict) and pins and set(pins) <= set(RETURNED_PATHS)
        and all(isinstance(p, dict) and set(p) == {"size_bytes", "sha256"} and type(p["size_bytes"]) is int
                and p["size_bytes"] >= 0 and valid_sha(p["sha256"]) for p in pins.values())
        for pins in request.values()), "evidence request names a path outside RETURNED_PATHS or malformed pins")


def evidence_names(request):
    return {rid: sorted(pins) for rid, pins in request.items()}


def check_evidence_admission(plan, ledger_root=None, entries_root=None):
    """C7 admission (design 3.3, 3.7): every listed run's last attempt belongs to this batch's stage-1 entry, is
    COMPLETE or FAILED with stage 2 empty or EVIDENCE_INCOMPLETE before its reread, and every requested file is pinned
    by that stage-1 entry with exactly the plan's size and SHA; no launch is pending. Returns (ledger, stage-1 summary)."""
    import step2_entries_v1 as E
    payload = plan["payload"]
    target = readback_plan(plan)
    spec, requests, _ = task_config(target)
    led = ledger_for(spec, requests, ledger_root)
    summary, s1_sha, _ = E.load_stage1(entries_root or ENTRIES_ROOT, payload["stage1_entry"])
    require(summary["batch_entry"] == target["entry"], "the stage-1 entry belongs to another batch")
    for rid, pins in payload["evidence_files"].items():
        require(rid in requests, "an evidence row outside the batch")
        history, pending, _ = led.state(batch_row(rid, requests), plan_rulings(target).get(rid))
        require(pending is None and history["attempts"], "evidence row %s has no settled attempt" % rid)
        last = history["attempts"][-1]
        require(last["attempt_id"] == requests[rid]["attempt_id"] and last["stage1"] is not None
                and last["stage1"]["readback_entry"] == payload["stage1_entry"]
                and last["stage1"]["summary_sha256"] == s1_sha and last["stage1"]["status"] in ("COMPLETE", "FAILED"),
                "evidence row %s is not this batch's stage-1 COMPLETE/FAILED attempt" % rid)
        require(last["stage2"] is None or (last["stage2"]["status"] == "EVIDENCE_INCOMPLETE"
                                           and last["stage2"]["evidence_rereads_used"] == 0),
                "evidence row %s is decided (no further evidence readback)" % rid)
        stage1_pins = summary["runs"][rid]["pins"]
        require(all(path in stage1_pins and stage1_pins[path]["bytes"] == pin["size_bytes"]
                    and stage1_pins[path]["sha256"] == pin["sha256"] for path, pin in pins.items()),
                "evidence row %s requests a file the stage-1 entry does not pin as given" % rid)
    return led, summary


def stage_guard():
    return _stage().GUARD_MARGIN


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


def record_path(plan, plan_pin, policy):
    if policy == LIVE_POLICY.resolve():
        return HERE / "A4_ACTIONS" / plan["entry"] / "ATTEMPT1"
    path = Path(plan_pin["path"]).parent
    require(path.is_relative_to(HERE / "test-evidence"), "policy copies use only test-evidence")
    return path / "A4_ACTIONS" / plan["entry"] / "ATTEMPT1"


ORIGINAL_TASK = "a4_diagb_task_1109"


def certified_view(policy):
    """Amendment v5.4 (2026-11-12, a registered rule, kept verbatim from common v24): for CHECKS only, the original
    diagnostic task's occupancy counts as released when its readback has a certified completion
    (original_certification_v1.light_check, reviewed). The policy itself is never changed by this view."""
    import original_certification_v1 as certification
    row = policy.get(ORIGINAL_TASK)
    if isinstance(row, dict) and row.get("remote_occupancy") in ACTIVE and certification.light_check(policy):
        return dict(policy, **{ORIGINAL_TASK: dict(row, remote_occupancy="RELEASED")})
    return policy


def conflict(policy, plan):
    """v23's conflict check (no other active occupancy for a launch or readback) on the certified view."""
    view = certified_view(policy)
    if plan["action"] == "task-evidence-readback":
        return previous.conflict(view, dict(plan, action="task-readback"))
    return v23.conflict(view, plan)


# ------------------------------------------------------------------------------------------------ ledger admission
LEDGER_ROOT = STEP2 / "LEDGER_S2"
ENTRIES_ROOT = STEP2 / "ENTRIES_S2"


def ledger_for(spec, requests, ledger_root=None):
    import attempt_ledger_v2 as L
    import e_roster_v2 as roster
    shas = {r["e_plan"]["sha256"] for r in requests.values()}
    require(len(shas) == 1, "requests name different plans")
    segments = {e_row(rid, r["training"]["updates"])[0] for rid, r in requests.items()}
    locks = {None if r.get("q_lock") is None else r["q_lock"]["sha256"] for r in requests.values()}
    require(len(segments) == 1 and len(locks) == 1, "requests name different segments or Q locks")
    return L.Ledger(ledger_root or LEDGER_ROOT, roster.PLAN_SCHEMA_E, shas.pop(), segments.pop(),
                    roster.ATTENTION["Q"], locks.pop())


def e_row(run_id, updates):
    """(segment, plan row) of a batch-E run id, from e_roster_v2 through make_e_plan_v1.segment_rows (the plan's own
    generator). E-det rows train 960 updates whatever U is; any other row's updates is U."""
    import e_roster_v2 as roster
    import make_e_plan_v1 as mk
    for U in roster.ALLOWED_U:
        for segment in roster.SEGMENTS["Q"]:
            for row in mk.segment_rows(segment, U):
                if row["run_id"] == run_id and row["updates"] == updates:
                    return segment, row
    raise ValueError("not a batch-E run: " + str(run_id))


def batch_row(run_id, requests):
    return e_row(run_id, requests[run_id]["training"]["updates"])[1]


def check_ledger_admission(plan, ledger_root=None):
    """Fresh launch admission (design 3.1 / 3.7; code review round 1 B3/B4): every run of the spec launchable NOW with the
    rulings of the frozen snapshot, its current ledger history byte-equal to the snapshot's (explicit empty for a first
    attempt), and the generated attempt id k = attempts + 1. A pending launch, a stale snapshot (the ledger moved) or a
    second launch of the same plan is refused; the frozen plan itself stays valid for result recording and readbacks."""
    spec, requests, _ = task_config(plan)
    led = ledger_for(spec, requests, ledger_root)
    snap = continuation_snapshot(plan["payload"]) or {"histories": {}, "rulings": {}}
    for run in spec["runs"]:
        rid = run["run_id"]
        row = batch_row(rid, requests)
        row_rulings = snap["rulings"].get(rid)
        history, pending, _ = led.state(row, row_rulings)
        require(pending is None and led.launchable(row, row_rulings), "run %s is not launchable" % rid)
        frozen = snap["histories"].get(rid)
        require((frozen is None and history["attempts"] == []) or (frozen is not None and canonical(history) == canonical(frozen)),
                "run %s: the ledger differs from the approved snapshot (stale or duplicate launch)" % rid)
        require(requests[rid]["attempt_id"] == "s2_k%d_%s" % (len(history["attempts"]) + 1, rid),
                "run %s: the attempt id is not the next one" % rid)
    return led


def ledger_v2f_for(spec, requests, ledger_root=None):
    """v26f: the ledger_for ledger through attempt_ledger_v2f (the same on-disk format; adds the proof writer)."""
    import attempt_ledger_v2f as LF
    led = ledger_for(spec, requests, ledger_root)
    return LF.Ledger(led.root, led.plan_schema, led.plan_sha256, led.segment, led.attention, led.q_lock_sha256)


def proven_withdraw(launch_plan, name, action_record_sha256, proof, ledger_root=None):
    """v26f (design V3 2.2 / 3A.3): withdraw this launch's still-pending ledger launches on proof of non-start.
    Shared by gate v26f record-result (action record = the launch SUMMARY SHA, proof = the accepted remote proof),
    finish_proven_withdraw_v1j (the same, after a reported gate stop) and recover_nonstart_v1 (action record = the
    recovery record SHA, proof = its pin). Every row is classified before anything is written:
    - pending with this launch's attempt id and launch entry -> withdrawn now;
    - no pending launch, last transition launch_withdrawn with this attempt id, this entry and this action record
      SHA -> already done (only for this same recorded result);
    - anything else refuses (another attempt or entry pending, a withdrawal pinning another record, the attempt id
      already in the history)."""
    require(valid_sha(action_record_sha256), "action record SHA malformed")
    spec, requests, _ = task_config(launch_plan)
    led = ledger_v2f_for(spec, requests, ledger_root)
    rulings = plan_rulings(launch_plan)
    todo, done = [], []
    for run in spec["runs"]:
        rid = run["run_id"]
        row, row_rulings, attempt = batch_row(rid, requests), rulings.get(rid), requests[rid]["attempt_id"]
        history, pending, _ = led.state(row, row_rulings)
        require(all(a["attempt_id"] != attempt for a in history["attempts"]),
                "run %s: the attempt id is already in the history" % rid)
        if pending is not None:
            require(pending["attempt_id"] == attempt and pending["launch_entry"] == name,
                    "run %s: a launch of another attempt or entry is pending" % rid)
            todo.append((rid, row, attempt, row_rulings))
        else:
            last = led.last_transition(row, row_rulings)
            require(last["event"] == "launch_withdrawn" and last["attempt_id"] == attempt
                    and last["action_entry"] == name and last["action_record_sha256"] == action_record_sha256,
                    "run %s: neither pending for this launch nor withdrawn by this recorded result" % rid)
            done.append(rid)
    withdrawn = []
    for rid, row, attempt, row_rulings in todo:
        led.launch_withdrawn_on_proof(row, attempt, name, action_record_sha256, proof, row_rulings)
        withdrawn.append(rid)
    return {"withdrawn": withdrawn, "already_done": done}


# ------------------------------------------------------------------------------------------------ dependencies
def dependencies(policy, plan):
    action = plan["action"]
    if action == "task-readback":
        readback_target(policy, plan)
        return
    if action == "task-evidence-readback":
        evidence_target(policy, plan)
        return
    if action != "task-launch":
        return
    payload = plan["payload"]
    for link, label in ((payload["bundle"], "bundle"), (payload["plan_folder"], "plan folder")):
        prior = policy.get(link["entry"], {})
        require(prior.get("status") == "PASS" and prior.get("completed_action") == "upload"
                and prior.get("remote_root") == link["root"] and prior.get("file_sha256") == file_shas(link["files"]),
                "the launch needs the exact %s upload PASS" % label)
    for item in payload["role_stores"].values():
        role = policy.get(item["entry"], {})
        store = role.get("role_store") or {}
        evo = {"root": item["root"], "manifests": item["manifests"]}
        require(role.get("status") == "PASS" and role.get("completed_action") == "aggregate"
                and store.get("manifests") == item["manifests"]
                and Path(store.get("root", "")).name == Path(item["root"]).name, "task needs an accepted role store")
        require(evo["root"].startswith("/mnt/evo/thsxw/skillformer_obs_boundary_v1_data/"), "role store is not evo")
    spec, requests, _ = task_config(plan)
    link = payload["codec_task"]
    producer = policy.get(link["entry"], {})
    codec = next(iter(requests.values()))["codec"]
    require(producer.get("status") == "PASS" and producer.get("completed_action") == "task"
            and producer.get("stage") == "codec-1"
            and producer.get("phase_plan_sha256") == spec["predecessor"]["codec_plan"]["sha256"]
            and producer.get("request_sha256") == codec["producer_request_sha256"]
            and producer.get("training_evidence_sha256") == {
                "checkpoint.pt": codec["sha256"], "completion.json": codec["completion_sha256"],
                "provenance.json": codec["provenance_sha256"]}, "the batch needs the recorded accepted codec-1")


def readback_target(policy, plan):
    target = readback_plan(plan)
    payload = plan["payload"]
    row = policy.get(target["entry"], {})
    require(row.get("execution_forbidden") is True and row.get("attempts_started") == 1
            and not any(value is True for key, value in row.items() if key.endswith("_authorized"))
            and row.get("plan") == payload["target_plan"] and row.get("remote_root") == plan["remote_root"],
            "readback target not the locked launch")
    require(row.get("completed_action") == "task-launch" and row.get("remote_occupancy") in ACTIVE,
            "stage-1 readback target does not have active occupancy")
    marker = row.get("task_marker")
    from a4_detached_process_v3 import selector
    selector(marker)
    require(marker.startswith(target["entry"] + ":1:"), "readback marker identity differs")
    return target, marker


def task_marker(policy, target):
    """The locked launch marker of a batch (code review round 1 B2): C7 binds launch.json and state.json to it."""
    from a4_detached_process_v3 import selector
    marker = (policy.get(target["entry"]) or {}).get("task_marker")
    selector(marker)
    require(isinstance(marker, str) and marker.startswith(target["entry"] + ":1:"), "launch marker identity differs")
    return marker


def evidence_target(policy, plan):
    """C7 precondition (design 3.3): occupancy released and the stage-1 readback registered with a COMPLETE terminal."""
    target = readback_plan(plan)
    payload = plan["payload"]
    row = policy.get(target["entry"], {})
    terminal = row.get("terminal_by_readback") or {}
    require(row.get("completed_action") == "task-launch" and row.get("remote_occupancy") == "RELEASED"
            and terminal.get("outcome") == "COMPLETE" and terminal.get("readback_entry") == payload["stage1_entry"]
            and terminal.get("terminal_sha256") == payload["terminal_sha256"]
            and (row.get("launch_result") or {}).get("launch_sha256") == payload["launch_sha256"],
            "evidence readback needs the released batch with its registered COMPLETE stage-1 readback (same terminal "
            "and launch SHAs)")
    stage1 = policy.get(payload["stage1_entry"], {})
    require(stage1.get("status") == "READBACK_PASS" and stage1.get("completed_action") == "task-readback"
            and (stage1.get("readback_result") or {}).get("outcome") == "COMPLETE", "stage-1 readback not registered")
    return target


def check_readback_sequence(policy, plan, phase, record_root):
    """init / open / runner of `<task>_r<i>` (as v24 §5.2) and `<task>_e<j>` (each after the previous one closed)."""
    kind, (identity, index) = action_kind(plan)
    names = identity["readbacks"] if kind == "task-readback" else identity["evidence"]
    later = names[index:] if phase != "init" else names[index - 1:]
    require(not any(name in policy for name in later), "a current or later readback entry exists")
    if kind == "task-readback":
        target = policy.get(identity["entry"], {})
        require(target.get("completed_action") == "task-launch" and target.get("remote_occupancy") in ACTIVE
                and target.get("plan") == plan["payload"]["target_plan"]
                and isinstance(target.get("task_marker"), str)
                and target["task_marker"].startswith(identity["entry"] + ":1:"), "readback target is not the active launch")
    else:
        evidence_target(policy, plan)
    row = policy.get(names[index - 1], {})
    if phase == "open":
        require(row.get("status") == "LOCKED_NOT_STARTED" and row.get("attempts_started") == 0
                and not (record_root / names[index - 1] / "ATTEMPT1").exists(), "open requires the readback locked")
    if phase == "runner":
        require(row.get("status") == "OPEN_ONCE" and row.get("attempts_started") == 1
                and row.get("execution_forbidden") is False and row.get("active_action") == kind,
                "runner requires the readback open once")
    if index >= 2:
        prev = policy.get(names[index - 2], {})
        require(prev.get("execution_forbidden") is True and prev.get("active_action") is None
                and prev.get("completed_action") == kind, "predecessor readback is not closed")
        if kind == "task-readback":
            outcome = (prev.get("readback_result") or {}).get("outcome")
            require((prev.get("status") == "READBACK_PASS" and outcome in {"RUNNING_BY_READBACK", "UNRESOLVED"})
                    or prev.get("status") == "READBACK_FAILED", "predecessor outcome is not eligible")


# ------------------------------------------------------------------------------------------------ failure phase (as v24)
SSH_ENDPOINT = SITE
require(_site_transport.HOST == "thsxw@" + SSH_ENDPOINT, "241 site SSH endpoint differs from its transport")
CONNECT_POSITIVE = re.compile(r"ssh: connect to host %s port 22: "
                              r"(Connection timed out|Connection refused|No route to host|Network is unreachable)"
                              % re.escape(SSH_ENDPOINT))
CONNECT_CORROBORATING = re.compile(r"kex_exchange_identification: .+|Connection (closed|reset) by %s port 22"
                                   % re.escape(SSH_ENDPOINT))
BANNER = "Connection timed out during banner exchange"


def failure_phase(ssh_exit, stdout_bytes, stderr_raw, helper_errors):
    """transport_connect, transport_timeout or other, from the raw facts (common v24, unchanged)."""
    lines = [line.strip() for line in stderr_raw.decode("utf-8", "replace").splitlines() if line.strip()]
    positive = [line for line in lines if CONNECT_POSITIVE.fullmatch(line) or line == BANNER]
    if (ssh_exit == 255 and stdout_bytes == 0 and helper_errors == [] and positive
            and all(line in positive or CONNECT_CORROBORATING.fullmatch(line) for line in lines)):
        return "transport_connect"
    if helper_errors == ["process timeout; no retry"] and stdout_bytes == 0 and len(stderr_raw) == 0:
        return "transport_timeout"
    return "other"


# ------------------------------------------------------------------------------------------------ probe, review, approval
PROBE_MAX_AGE_SECONDS = 1800
VERDICT_LINE = re.compile(r"^[\s*_`#>\-]*verdict[\s*_`]*[:：]", re.IGNORECASE)
REVIEWED_REQUEST_LINE = re.compile(r"REVIEWED_REQUEST_SHA256: ([0-9a-f]{64})")
APPROVAL_MARKER = "\n\n批准方式："
LABEL = re.compile(r"[A-Za-z0-9][A-Za-z0-9_-]{0,63}")


def vpn_label_ok(label):
    return isinstance(label, str) and LABEL.fullmatch(label) is not None


def check_probe_evidence(probe, entry, at):
    """The registered, inspected (CLEAR), fresh, single-use probe the executor used (as common v24)."""
    import readonly_server_probe_v2 as probe_tool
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


def review_passes(raw):
    lines = raw.decode("utf-8", "strict").splitlines()
    filled = [line.strip() for line in lines if line.strip()]
    verdicts = [line for line in lines if VERDICT_LINE.match(line)]
    return bool(filled) and filled[0].strip("*").strip() == "VERDICT: PASS" and len(verdicts) == 1


def reviewed_request(raw):
    found = [m.group(1) for m in (REVIEWED_REQUEST_LINE.fullmatch(line.strip().strip("`*").strip())
                                  for line in raw.decode("utf-8", "strict").splitlines()) if m]
    require(len(found) == 1, "the review response does not name exactly one reviewed request record")
    return found[0]


def approval_body(text):
    require(text.count(APPROVAL_MARKER) == 1, "the approval request must hold exactly one reply instruction")
    return text.split(APPROVAL_MARKER)[0]


def approval_token(body):
    return "批准 " + digest(body.encode("utf-8"))[:12]


def required_scopes(plan):
    kind = plan["action"]
    if kind == "task-launch":
        spec, _, _ = task_config(plan)
        return (SIGNAL_SCOPE, UNKNOWN_SCOPE, PROC_SCOPE, storage_scope(plan["limits"]["output_bytes"], len(spec["runs"])))
    if kind == "task-readback":
        return (PROC_SCOPE, UNKNOWN_SCOPE, STEP2_EVIDENCE_SCOPE)
    if kind == "task-evidence-readback":
        return (C7_SCOPE,)
    return ()


def check_user_approval(record, plan, plan_sha, *, at=None):
    """One server action per user approval (design 3.4): the plan SHA, the reply equal to the token of the exact
    request body, the review response and its request record pinned and named in that body, a strict PASS covering
    the plan, the required scopes, request and reply times."""
    exact(record, {"schema", "entry", "action", "plan_sha256", "request_verbatim", "user_reply_verbatim",
                   "requested_at_utc", "replied_at_utc", "review_response", "review_request", "reviewer"},
          "step-2 user approval")
    require(record["schema"] == USER_APPROVAL_SCHEMA and record["entry"] == plan["entry"]
            and record["action"] == plan["action"] and record["plan_sha256"] == plan_sha, "the approval names another plan")
    text = record["request_verbatim"]
    body = approval_body(text)
    token = approval_token(body)
    review_raw = read_pin(record["review_response"])
    request_raw = read_pin(record["review_request"])
    require(plan_sha in body and record["review_response"]["sha256"] in body and record["review_request"]["sha256"] in body
            and token in text.split(APPROVAL_MARKER)[1], "the approval request body does not name the plan and review")
    for scope in required_scopes(plan):
        require(scope in body, "the approval request lacks a required scope")
    reply = record["user_reply_verbatim"].strip().rstrip("。.!！ ")
    require(reply == token, "the reply is not the affirmative token %r" % token)
    asked, replied = instant(record["requested_at_utc"]), instant(record["replied_at_utc"])
    require(asked < replied <= (at or now()), "request and reply times differ")
    require(review_passes(review_raw), "per-action review is not a strict PASS")
    require(reviewed_request(review_raw) == record["review_request"]["sha256"],
            "the review response names another request record than the one this approval pins")
    require(plan_sha in json.loads(request_raw)["files"].values(), "the review does not cover the plan")
    require(isinstance(record["reviewer"], str) and record["reviewer"].strip(), "reviewer identity missing")
    return record


def validate_approval(approval, plan, plan_sha, request_sha, *, at_open, policy=None, record_root=None):
    """v24's approval checks with the single-action user approval; coexistence relaxed (2026-11-13): the probe is the
    registered fresh CLEAR single-use probe; other users' processes are recorded, never blocking."""
    exact(approval, {"schema", "contract_id", "attempt_number", "entry", "action", "plan_sha256",
                     "request_document_sha256", "review_status", "review_response", "user_approval_verbatim",
                     "vpn_connected_user_confirmed", "vpn_evidence", "local_awake_user_confirmed", "expires_at",
                     "server_expires_at", "clock_measurement", "user_approval", "probe"}, "step-2 approval")
    require(approval["schema"] == APPROVAL_SCHEMA and approval["contract_id"] == CONTRACT
            and approval["attempt_number"] == 1 and approval["entry"] == plan["entry"]
            and approval["action"] == plan["action"] and approval["plan_sha256"] == plan_sha
            and approval["request_document_sha256"] == request_sha and approval["review_status"] == "PASS",
            "step-2 approval identity/review differs")
    record = check_user_approval(json_pin(approval["user_approval"]), plan, plan_sha)
    require(approval["user_approval_verbatim"] == record["user_reply_verbatim"], "approval reply differs from the record")
    require(read_pin(approval["review_response"]) == read_pin(record["review_response"]), "review pin differs")
    require(approval["vpn_connected_user_confirmed"] is True and approval["local_awake_user_confirmed"] is True,
            "VPN / wake confirmations differ")
    when = now()
    vpn = json_pin(approval["vpn_evidence"])
    require(vpn["argv"] == ["rasdial"] and vpn["exit_code"] == 0 and vpn["method_sha256"] == sha(VPN_METHOD) == VPN_METHOD_SHA
            and vpn["require_escalated"] is True and re.search(r"(?m)^\s*NEWSLAB442\s*$", vpn["stdout"]) is not None
            and 0 <= (when - instant(vpn["observed_at_utc"])).total_seconds() <= (180 if at_open else 900),
            "no-argument rasdial evidence is missing or stale")
    check_probe_evidence(approval["probe"], plan["entry"], when)
    clock = json_pin(approval["clock_measurement"], canonical_required=False)
    require(clock["schema"] == "skillformer_server_clock_offset_measurement_v1" and clock["contract_id"] == CONTRACT
            and 0 <= clock["round_trip_seconds"] <= 10 and type(clock["server_clock_offset_seconds"]) is int
            and abs(clock["server_clock_offset_seconds"]) <= 3600
            and 0 <= (when - instant(clock["local_before_utc"])).total_seconds() <= 6 * 3600,
            "clock is stale or invalid (each invocation takes its own measurement)")
    expiry, server = instant(approval["expires_at"]), instant(approval["server_expires_at"])
    require(abs((server - expiry).total_seconds() - clock["server_clock_offset_seconds"]) <= 1,
            "expiry clock conversion differs")
    margin = math.ceil(clock["round_trip_seconds"]) + 330
    require((expiry - when).total_seconds() > action_seconds(plan) + margin, "approval expired or window insufficient")
    require(expiry <= instant(record["replied_at_utc"]) + timedelta(days=7), "user approval older than 7 days")
    cutoff = server - timedelta(seconds=margin)
    if plan["action"] == "task-launch":
        _, _, auths = task_config(plan)
        for auth in auths.values():
            require(cutoff >= instant(auth["expires_at"])
                    > server - (expiry - when) + timedelta(seconds=action_seconds(plan)),
                    "projected run authorization expiry is outside the server authorization window")
    return cutoff


# ----------------------------------------------------------- the target's own process tree (as common v24)
HEX64 = r"[0-9a-f]{64}"
NUM = r"[0-9eE.+-]+"


def target_tree(rows, identity, spec_sha, launch_sha=None):
    """PIDs of the authorized target's own processes, identified by their exact reviewed command lines and their
    parent/session chain: watchdog -> supervise -> stage batch -> run-one -> multiprocessing helpers. A mere mention
    of the task root identifies nothing (an indicator, never a substitute for these marker-chain checks)."""
    py = re.escape(WORK + "/env/sf_server_cu128/bin/python")
    b, r = re.escape(identity["bundle_root"]), re.escape(identity["task_root"])
    launch = re.escape(launch_sha) if launch_sha else HEX64
    spec = re.escape(spec_sha)
    forms = {
        "watchdog": re.compile(r"%s -I -B %s/a4_detached_supervisor_v17i\.py watchdog %s %s" % (py, b, r, launch)),
        "supervise": re.compile(r"%s -I -B %s/a4_detached_supervisor_v17i\.py supervise %s %s \d+" % (py, b, r, launch)),
        "batch": re.compile(r"%s -I -B %s/a4_remote_stage_v20\.py batch --spec %s/task_spec\.json --spec-sha256 %s "
                            r"--supervised-deadline %s --supervised-deadline-utc \S+" % (py, b, r, spec, NUM)),
        "run-one": re.compile(r"%s -I -B %s/a4_remote_stage_v20\.py run-one --spec %s/task_spec\.json --spec-sha256 %s "
                              r"--index \d+ --admission [1-5] --admitted-monotonic %s --supervised-deadline-monotonic %s "
                              r"--auth-deadline-monotonic %s --auth-expires-at \S+ --run-seconds %s"
                              % (py, b, r, spec, NUM, NUM, NUM, NUM)),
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
