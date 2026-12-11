"""Derive chain s2n (E-nf actions only; package 2c) from the frozen chain s2e files by asserted replacements:
common v27, supervisor v18, remote v19, accept v18, accept_evidence_v3, gate v27, runner v27, executor v17,
bindings_s2_v3. PACKAGE2C_ENF_DESIGN_V3.md section 5 (design PASS CODEX_REVIEW_ATTEMPT26). Chain s2e stays frozen and
serves batch E. Implementation deviations from the design table, recorded in P2C_SELF_CHECK_V1 section 2:
- supervisor v18 is not a pure pin cascade: its finish_batch reads each run's head from request["training"] and its
  classify_run needs training artifacts, so an E-nf batch gets classify_enf_run (receipt bound to the report and
  provenance pins; FAILED from enf_failure.json);
- accept_evidence_v3 is added as a pin cascade (runner and gate import it; E-nf never runs an evidence readback);
- the plan folder is not uploaded by chain s2n (it is batch E's); the E-nf launch links the uploaded folder.
usage: python -I -B derive_chain_s2n.py <CHAIN_S2E folder> <CHAIN_S2N folder>
"""
import hashlib
import sys
from pathlib import Path

SRC = {
    "a4_action_common_v26.py": "700b4a600e02adcc42f5d9301971921cabaea2a977e1c3e60c0b04f601c7a1d2",
    "a4_detached_supervisor_v17.py": "9246cd36ef08db501fa67869c94882bc5f9ec11d32d2a7d4b77d163af4cc3b9c",
    "a4_detached_remote_v18.py": "a0f8f2344a75301a25886250714a39c22bda8e9ae0bd05a7e7c696ff6df96c71",
    "a4_detached_accept_v17.py": "62e2b29cf70d4a8a3c8f5aff712f9cbf8550d8615555b3ea4521bdf8fa4e870c",
    "accept_evidence_v2.py": "6abff84637605ea522fadec4fdf8bd983feb7be6c7e4fe6f312f76d0a819757f",
    "a4_action_gate_v26.py": "934b606ba93c9d235c7a346b8582b29d4357a8fae4be978d05ffb8846852d89f",
    "a4_action_runner_v26.py": "8a0a96ef16bd5a6cb90f7c11be61fa02d7631c7d1756c3a5388c42f4a01703c3",
    "execute_delegated_action_v16.py": "4ed248385edd912ea4e71b73c2e3ad2ccee3d7f90cba1c6eef02d2a742e2800b",
    "bindings_s2_v2.py": "f3d8f9370db3b9a2e44a4a62c32562b4fbb2b9c4eea08db656a48c48bee5fdee",
}
OUT = {"a4_action_common_v26.py": "a4_action_common_v27.py",
       "a4_detached_supervisor_v17.py": "a4_detached_supervisor_v18.py",
       "a4_detached_remote_v18.py": "a4_detached_remote_v19.py",
       "a4_detached_accept_v17.py": "a4_detached_accept_v18.py",
       "accept_evidence_v2.py": "accept_evidence_v3.py",
       "a4_action_gate_v26.py": "a4_action_gate_v27.py",
       "a4_action_runner_v26.py": "a4_action_runner_v27.py",
       "execute_delegated_action_v16.py": "execute_delegated_action_v17.py",
       "bindings_s2_v2.py": "bindings_s2_v3.py"}
src_dir, out_dir = Path(sys.argv[1]), Path(sys.argv[2])
HEADER = ('{name} (chain s2n, E-nf actions only; package 2c, 2026-11-14; PACKAGE2C_ENF_DESIGN_V3.md section 5, design '
          'PASS CODEX_REVIEW_ATTEMPT26).\nDerived from the frozen {old} ({sha8}..., chain s2e, still serving batch E) by '
          'P2C_BUILD_PARTS/derive_chain_s2n.py.\nChanges: {what}\nPredecessor text follows.\n\n')


def load(name):
    raw = (src_dir / name).read_bytes()
    assert hashlib.sha256(raw).hexdigest() == SRC[name], "not the frozen " + name
    text = raw.decode("utf-8")
    assert "\r\n" not in text
    return text


def swap(text, old, new, count=1):
    assert text.count(old) == count, (text.count(old), old[:120])
    return text.replace(old, new)


def head(text, name, what):
    header = HEADER.format(name=OUT[name][:-3], old=name[:-3], sha8=SRC[name][:8], what=what)
    if text.startswith('# -*- coding: utf-8 -*-\n"""'):
        return swap(text, '# -*- coding: utf-8 -*-\n"""', '# -*- coding: utf-8 -*-\n"""' + header)
    assert text.startswith('"""')
    return '"""' + header + text[3:]


files = {}

# ---------------------------------------------------------------------------------------------------- common v27
name = "a4_action_common_v26.py"
t = head(load(name), name, """profile purpose enf_readonly_eval (E-nf, C10), and nothing else:
- entries a4_s2n_<plan8>_b<k> (task root, readbacks _r1..r3, bundle <entry>_bundle); the retry of a failed action is
  b<k+1> with attempt s2n_k<k+1>_enf (design section 5); evidence readbacks are refused (the report is returned in
  the stage-1 receipt); the plan folder a4_s2e_plan is batch E's: chain s2n never uploads it, the launch links the
  uploaded folder (its e_plan.json SHA equal to the E-nf request's plan pin; dependencies require its upload PASS);
- chain files: common/gate/runner v27, supervisor v18, remote v19, accept v18, accept_evidence_v3, executor v17, stage
  v21 and prepare_enf_v1 (the P2C folder first on the path); the bundle carries stage v21 / supervisor v18 and stage
  v21's closure; the server command forms name them;
- task_config re-runs prepare_enf_v1 with the FROZEN snapshot {targets, lock} from the launch payload's pinned
  targets.json and q_lock.json; control files: task_spec.json, request_enf.json, policy_enf.json, q_lock.json,
  targets.json and decision_<run>.json; one run "enf" at max_parallel 1; output budget ENF_OUTPUT_BYTES;
- no attempt ledger: check_ledger_admission only re-validates the generated set and the attempt id s2n_k<k>_enf
  (k = the entry's b<k>) and returns None; plan_rulings is empty;
- the codec-1 dependency binds the template launch's codec plan SHA (an E-nf spec has no predecessor);
- storage: the action's output budget plus the per-admission logs and GPU observations.
v26 text follows.
""")
t = swap(t, 'P2B = STEP2 / "P2B"\n', 'P2B = STEP2 / "P2B"\nP2C = STEP2 / "P2C"\n')
t = swap(t, 'sys.path[:0] = [str(HERE), str(P2B), str(STEP2), str(SITE241), str(P1), str(DIAG)]',
         'sys.path[:0] = [str(HERE), str(P2C), str(P2B), str(STEP2), str(SITE241), str(P1), str(DIAG)]')
t = swap(t, 'PURPOSE = "engineering_coverage_E"\n', 'PURPOSE = "enf_readonly_eval"\n')
t = swap(t, '''TASK_PATTERN = re.compile(r"a4_s2e_([0-9a-f]{8})_b([1-9][0-9]{0,2})")
READBACK_PATTERN = re.compile(r"(a4_s2e_[0-9a-f]{8}_b[1-9][0-9]{0,2})_r([123])")
EVIDENCE_PATTERN = re.compile(r"(a4_s2e_[0-9a-f]{8}_b[1-9][0-9]{0,2})_e([1-4])")
BUNDLE_PATTERN = re.compile(r"(a4_s2e_[0-9a-f]{8}_b[1-9][0-9]{0,2})_bundle")
EXTRA_CONTROLS = frozenset({"gates.json", "q_lock.json", "joint_identity_decision.json", "continuation.json"})
CONTROL_RE = re.compile(r"(request|policy)_[a-z0-9_]{1,24}\\.json")''',
         '''TASK_PATTERN = re.compile(r"a4_s2n_([0-9a-f]{8})_b([1-9][0-9]{0,2})")
READBACK_PATTERN = re.compile(r"(a4_s2n_[0-9a-f]{8}_b[1-9][0-9]{0,2})_r([123])")
EVIDENCE_PATTERN = re.compile(r"(a4_s2n_[0-9a-f]{8}_b[1-9][0-9]{0,2})_e([1-4])")  # never admitted (v27)
BUNDLE_PATTERN = re.compile(r"(a4_s2n_[0-9a-f]{8}_b[1-9][0-9]{0,2})_bundle")
EXTRA_CONTROLS = frozenset({"q_lock.json", "targets.json"})
CONTROL_RE = re.compile(r"(request|policy)_enf\\.json|decision_[a-z0-9_]{1,40}\\.json")
ENF_RUN_ID = "enf"
MAX_DECISIONS = 64  # at most every row of a locked path (36 at the largest U)
ENF_OUTPUT_BYTES = 1 << 20  # report + provenance + receipt cap (64 KiB) with margin; the worker checks the sum''')
t = swap(t, '''CHAIN_FILES = {"a4_detached_supervisor_v17.py": HERE, "a4_detached_remote_v18.py": HERE,
               "a4_detached_accept_v17.py": HERE, "accept_evidence_v2.py": HERE, "a4_action_common_v26.py": HERE,
               "a4_action_gate_v26.py": HERE, "a4_action_runner_v26.py": HERE, "execute_delegated_action_v16.py": HERE,
               "attempt_ledger_v2.py": P2B, "step2_entries_v1.py": STEP2, "prepare_step2_v2.py": P2B,
               "make_e_plan_v1.py": P2B, "edet_triple_state_v1.py": P2B, "edet_report_v3.py": P2B,
               "q_lock_registry_v1.py": P2B, "lock_q_grid_v3.py": P2B, "a4_remote_stage_v20.py": P2B}
CLOSURE_FOLDERS = (P2B, P1,''', '''CHAIN_FILES = {"a4_detached_supervisor_v18.py": HERE, "a4_detached_remote_v19.py": HERE,
               "a4_detached_accept_v18.py": HERE, "accept_evidence_v3.py": HERE, "a4_action_common_v27.py": HERE,
               "a4_action_gate_v27.py": HERE, "a4_action_runner_v27.py": HERE, "execute_delegated_action_v17.py": HERE,
               "attempt_ledger_v2.py": P2B, "step2_entries_v1.py": STEP2, "prepare_step2_v2.py": P2B,
               "make_e_plan_v1.py": P2B, "edet_triple_state_v1.py": P2B, "edet_report_v3.py": P2B,
               "q_lock_registry_v1.py": P2B, "lock_q_grid_v3.py": P2B, "a4_remote_stage_v20.py": P2B,
               "prepare_enf_v1.py": P2C, "a4_remote_stage_v21.py": P2C}
CLOSURE_FOLDERS = (P2C, P2B, P1,''')
t = swap(t, '''def _stage():
    import a4_remote_stage_v20 as stage  # P2B is first on the path; the stage of chain s2e
    return stage''', '''def _stage():
    import a4_remote_stage_v21 as stage  # P2C is first on the path; the stage of chain s2n (E-nf)
    return stage''')
t = swap(t, '''    """Local path of a stage v20 REVIEWED closure file with exactly its reviewed bytes."""''',
         '''    """Local path of a stage v21 REVIEWED closure file with exactly its reviewed bytes."""''')
t = swap(t, '''    raise ValueError("no local source with stage v20's reviewed bytes for " + name)''',
         '''    raise ValueError("no local source with stage v21's reviewed bytes for " + name)''')
t = swap(t, '''            require(files[name]["sha256"] == expected, "template bundle and stage v20 closure differ on " + name)''',
         '''            require(files[name]["sha256"] == expected, "template bundle and stage v21 closure differ on " + name)''')
t = swap(t, '''    files["a4_remote_stage_v20.py"] = {"path": str(P2B / "a4_remote_stage_v20.py"),
                                       "sha256": sha(P2B / "a4_remote_stage_v20.py")}
    files["a4_detached_supervisor_v17.py"] = {"path": str(HERE / "a4_detached_supervisor_v17.py"),
                                              "sha256": sha(HERE / "a4_detached_supervisor_v17.py")}''',
         '''    files["a4_remote_stage_v21.py"] = {"path": str(P2C / "a4_remote_stage_v21.py"),
                                       "sha256": sha(P2C / "a4_remote_stage_v21.py")}
    files["a4_detached_supervisor_v18.py"] = {"path": str(HERE / "a4_detached_supervisor_v18.py"),
                                              "sha256": sha(HERE / "a4_detached_supervisor_v18.py")}''')
t = swap(t, '''    if action == "upload":
        if entry == PLAN_ENTRY:
            return action, "plan"
        match = BUNDLE_PATTERN.fullmatch(entry)''', '''    if action == "upload":
        require(entry != PLAN_ENTRY, "the plan folder is batch E's (chain s2e uploads it); E-nf uploads only its bundle")
        match = BUNDLE_PATTERN.fullmatch(entry)''')
t = swap(t, '''    pattern = READBACK_PATTERN if action == "task-readback" else EVIDENCE_PATTERN
    require(action in ("task-readback", "task-evidence-readback"), "step-2 action differs")''',
         '''    require(action == "task-readback", "E-nf has stage-1 readbacks only (its report is in the stage-1 receipt)")
    pattern = READBACK_PATTERN''')
t = swap(t, '''def run_storage_bytes():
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
            "nothing is deleted" % (runs, output_bytes, RUN_OUTPUT_BYTES))''',
         '''def run_storage_bytes():
    """v27 (E-nf): the action's own output budget (report, provenance, receipt, failure record) and per admission two
    child logs, two GPU observations and the post-load wait log; no training product, prefix or recorder file."""
    admission = 2 * CHILD_LOG_BYTES + 2 * GPU_OBSERVATION_CAP + POST_LOAD_WAITS_BYTES
    return ENF_OUTPUT_BYTES + MAX_ADMISSIONS * admission


def batch_output_bytes(runs):
    require(runs == 1, "an E-nf batch is one run")
    return run_storage_bytes() + BATCH_METADATA_BYTES


def storage_scope(output_bytes, runs):
    return ("server storage for the one E-nf run under the task root, at most %d bytes in total: the action's output "
            "budget %d bytes (V0 report, provenance, receipt, failure record), per admission two child logs, two GPU "
            "observations and the post-load wait log, plus the batch state and result files; checkpoints are only "
            "read; nothing is deleted" % (output_bytes, ENF_OUTPUT_BYTES))''')
t = swap(t, '''    import prepare_step2_v2 as prep
    return prep.build(json_pin(config_pin, canonical_required=False), frozen)''',
         '''    import prepare_enf_v1 as prep
    return prep.build(json_pin(config_pin, canonical_required=False), frozen)''')
t = swap(t, '''def continuation_snapshot(payload):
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
    return {} if snap is None else dict(snap["rulings"])''', '''def continuation_snapshot(payload):
    """v27 (E-nf): the frozen snapshot {targets, lock} from the launch payload's pinned targets.json and q_lock.json;
    every validation re-runs prepare_enf_v1 from it, never from the live ledger, registry or entries."""
    files = payload["files"]
    require("targets.json" in files and "q_lock.json" in files, "an E-nf launch pins its targets file and Q lock")
    return {"targets": read_pin(files["targets.json"]), "lock": read_pin(files["q_lock.json"])}


def plan_rulings(launch_plan):
    """v27 (E-nf): no attempt ledger, no rulings."""
    return {}''')
t = swap(t, '''    """The batch's spec, requests and authorizations, each equal to prepare_step2_v2's output for the pinned config."""''',
         '''    """The E-nf batch's spec, request and authorization, each equal to prepare_enf_v1's output for the pinned config."""''')
t = swap(t, '''    require(all(name in EXTRA_CONTROLS or name == "task_spec.json" or CONTROL_RE.fullmatch(name) for name in controls),
            "an unexpected batch-E control file")
    verify_files(payload["files"], max_files=2 * MAX_RUNS + 1 + len(EXTRA_CONTROLS))''',
         '''    require(all(name in EXTRA_CONTROLS or name == "task_spec.json" or CONTROL_RE.fullmatch(name) for name in controls),
            "an unexpected E-nf control file")
    verify_files(payload["files"], max_files=3 + len(EXTRA_CONTROLS) + MAX_DECISIONS)''')
t = swap(t, '''    plan_files = {name[5:]: raw for name, raw in files.items() if name.startswith("plan/")}
    folder = payload["plan_folder"]
    exact(folder, {"entry", "root", "files"}, "plan folder link")
    require(folder["entry"] == PLAN_ENTRY and folder["root"] == path_for(WORK, PLAN_ENTRY)
            and file_shas(folder["files"]) == {k: digest(v) for k, v in plan_files.items()}, "plan folder differs")''',
         '''    require(not any(name.startswith("plan/") for name in files), "E-nf generates no plan folder file")
    folder = payload["plan_folder"]
    exact(folder, {"entry", "root", "files"}, "plan folder link")
    require(folder["entry"] == PLAN_ENTRY and folder["root"] == path_for(WORK, PLAN_ENTRY)
            and isinstance(folder["files"], dict) and "e_plan.json" in folder["files"], "plan folder link differs")
    verify_files(folder["files"])''')
t = swap(t, '''    require(spec["schema"] == SPEC_SCHEMA and spec["stage"] == stage.STAGE and spec["purpose"] == PURPOSE
            and spec["max_parallel"] in (1, 2) and spec["module_root"] == b["root"]
            and spec["batch_output_dir"] == path_for(root, "batch")
            and 1 <= len(spec["runs"]) <= MAX_RUNS, "batch-E spec identity differs")''',
         '''    require(spec["schema"] == SPEC_SCHEMA and spec["stage"] == stage.STAGE and spec["purpose"] == PURPOSE
            and spec["max_parallel"] == 1 and spec["module_root"] == b["root"]
            and spec["batch_output_dir"] == path_for(root, "batch") and spec["continuation"] is None
            and spec["predecessor"] is None and [r["run_id"] for r in spec["runs"]] == [ENF_RUN_ID],
            "E-nf spec identity differs (one run 'enf' at max_parallel 1)")''')
t = swap(t, '''        require(requests[rid]["limits"]["seconds"] <= RUN_SECONDS_MAX
                and requests[rid]["limits"]["output_bytes"] == RUN_OUTPUT_BYTES
                and auths[rid].get("edet_pair_parallel_authorized", False) is (
                    spec["max_parallel"] == 2 and "e_two_lane_triple_state_sha256" not in auths[rid]),
                "run limits or the parallel authorization differ")
        instant(auths[rid]["expires_at"])
    return spec, requests, auths''', '''        require(requests[rid]["limits"]["seconds"] <= RUN_SECONDS_MAX
                and requests[rid]["limits"]["output_bytes"] == ENF_OUTPUT_BYTES
                and auths[rid].get("purpose") == PURPOSE and auths[rid].get("roles") == ["V0"]
                and "edet_pair_parallel_authorized" not in auths[rid],
                "E-nf limits or authorization differ")
        instant(auths[rid]["expires_at"])
    require(folder["files"]["e_plan.json"]["sha256"] == requests[ENF_RUN_ID]["e_plan"]["sha256"]
            and spec["plan"] == requests[ENF_RUN_ID]["e_plan"], "the linked plan folder is not the E-nf request's plan")
    return spec, requests, auths''')
t = swap(t, '''def plan_rows(spec, requests):
    """{run_id: attempt_id} of the spec's runs; every run id must be a batch-E row (batch_row refuses otherwise)."""
    out = {}
    for run in spec["runs"]:
        rid = run["run_id"]
        batch_row(rid, requests)
        out[rid] = requests[rid]["attempt_id"]
    return out''', '''def plan_rows(spec, requests):
    """{"enf": attempt_id} (v27: the E-nf batch is its one run)."""
    require([r["run_id"] for r in spec["runs"]] == [ENF_RUN_ID], "an E-nf batch is its one run")
    return {ENF_RUN_ID: requests[ENF_RUN_ID]["attempt_id"]}''')
t = swap(t, '''def check_ledger_admission(plan, ledger_root=None):
    """Fresh launch admission (design 3.1 / 3.7; code review round 1 B3/B4): every run of the spec launchable NOW with the
    rulings of the frozen snapshot, its current ledger history byte-equal to the snapshot's (explicit empty for a first
    attempt), and the generated attempt id k = attempts + 1. A pending launch, a stale snapshot (the ledger moved) or a
    second launch of the same plan is refused; the frozen plan itself stays valid for result recording and readbacks."""
    spec, requests, _ = task_config(plan)''', '''def check_ledger_admission(plan, ledger_root=None):
    """v27 (E-nf, design V3 section 5): no attempt ledger. Admission re-validates the generated set (task_config) and
    the attempt id s2n_k<k>_enf with k the entry's b<k>; a second launch of one entry is refused by the gate's root
    reservation and by the create-new task root. Returns None (nothing is registered)."""
    spec, requests, _ = task_config(plan)
    identity = task_identity(plan["entry"])
    require(requests[ENF_RUN_ID]["attempt_id"] == "s2n_k%d_enf" % identity["batch"],
            "the E-nf attempt id is not s2n_k<k>_enf of this entry")
    return None


def _v26_check_ledger_admission(plan, ledger_root=None):  # batch E only; never called in chain s2n
    spec, requests, _ = task_config(plan)''')
t = swap(t, '''            and producer.get("phase_plan_sha256") == spec["predecessor"]["codec_plan"]["sha256"]''',
         '''            and producer.get("phase_plan_sha256") == template_codec_plan_sha()''')
t = swap(t, '''def readback_target(policy, plan):''', '''def template_codec_plan_sha():
    """v27: the codec-1 phase plan SHA of the reviewed template launch (an E-nf spec has no predecessor)."""
    spec = json.loads(read_pin(template_launch()["payload"]["files"]["task_spec.json"]))
    return spec["predecessor"]["codec_plan"]["sha256"]


def readback_target(policy, plan):''')
t = swap(t, r'''a4_detached_supervisor_v17\.py watchdog''', r'''a4_detached_supervisor_v18\.py watchdog''')
t = swap(t, r'''a4_detached_supervisor_v17\.py supervise''', r'''a4_detached_supervisor_v18\.py supervise''')
t = swap(t, r'''a4_remote_stage_v20\.py batch''', r'''a4_remote_stage_v21\.py batch''')
t = swap(t, r'''a4_remote_stage_v20\.py run-one''', r'''a4_remote_stage_v21\.py run-one''')
files[name] = t

# ---------------------------------------------------------------------------------------------------- supervisor v18
name = "a4_detached_supervisor_v17.py"
t = head(load(name), name, "the stage file is a4_remote_stage_v21.py; an E-nf batch (spec purpose enf_readonly_eval) "
                           "is classified by classify_enf_run (no head, no training artifacts); nothing else.")
t = swap(t, 'STAGE_FILE = "a4_remote_stage_v20.py"', 'STAGE_FILE = "a4_remote_stage_v21.py"')
t = swap(t, '''PREFIX_LIST_MAX = 64
''', '''PREFIX_LIST_MAX = 64
ENF_PURPOSE = "enf_readonly_eval"  # v18
ENF_RUN_FILES = ("training/completion.json", "training/nonfinite_v0_report.json", "training/enf_provenance.json",
                 "training/enf_failure.json")
ENF_RECEIPT_SCHEMA = "skillformer_enf_completion_v1"
''')
t = swap(t, '''def finish_batch(root, launch, result):''', '''def classify_enf_run(run_root, scheduler_status, admissions, cause=None):
    """v18: terminal class of the E-nf run from its own files: COMPLETE needs the E-nf receipt bound to the pinned
    report and provenance (and no failure record); FAILED an E-nf failure record; never-started as classify_run;
    UNKNOWN otherwise. No checkpoint, prefix, curve or training artifact applies (the checkpoints are only read)."""
    training = run_root / "training"
    files = {name: file_pin(run_root / name) for name in ENF_RUN_FILES if (run_root / name).is_file()}
    if "training/completion.json" in files:
        completion = json.loads(read_file(run_root / "training/completion.json", 1 << 20))
        proc.require(completion.get("schema") == ENF_RECEIPT_SCHEMA
                     and completion.get("status") == "ACCEPTED_BY_PARENT_SUPERVISOR"
                     and completion.get("report_sha256") == files.get("training/nonfinite_v0_report.json", {}).get("sha256")
                     and completion.get("provenance_sha256") == files.get("training/enf_provenance.json", {}).get("sha256")
                     and "training/enf_failure.json" not in files,
                     "the E-nf receipt does not bind the run's report and provenance")
        status = "COMPLETE"
    elif "training/enf_failure.json" in files:
        status = "FAILED"
    elif not os.path.lexists(training) and scheduler_status in NOT_STARTED:
        status = scheduler_status
    else:
        status = "UNKNOWN"
    gpu = {}
    if not run_root.is_dir():
        proc.require(status in NOT_STARTED and not files and admissions == 0,
                     "a run without a directory must be a not-started run with no admission")
        return {"status": status, "files": files, "gpu_evidence": gpu, "child_logs": {},
                "training_dir_present": False, "gpu_checks_dir_present": {}, "not_started_cause": cause,
                "checkpoint": None, "prefix_names": None}
    for directory in sorted(p for p in run_root.iterdir() if p.is_dir() and p.name.startswith("gpu_checks_a")):
        for phase in ("startup", "post_load"):
            path = directory / (phase + ".json")
            if path.is_file():
                gpu[directory.name + "/" + phase + ".json"] = file_pin(path)
    logs = {p.name: file_pin(p) for p in sorted(run_root.glob("child_a*_std*.bin"))}
    present = {str(m): os.path.lexists(run_root / ("gpu_checks_a%d" % m)) for m in range(1, admissions + 1)}
    never = status in NOT_STARTED
    proc.require(not never or not os.path.lexists(training), "a never-started run has a training directory")
    return {"status": status, "files": files, "gpu_evidence": gpu, "child_logs": logs,
            "training_dir_present": os.path.lexists(training), "gpu_checks_dir_present": present,
            "not_started_cause": cause if never else None,
            "checkpoint": None if never else checkpoint_observation(files), "prefix_names": None}


def finish_batch(root, launch, result):''')
t = swap(t, '''    heads = {}
    for entry in runs:  # v16: the head comes from the run's own pinned request (stage v19 specs have no run_heads)
        raw = read_file(Path(entry["request"]["path"]), REQUEST_CAP)
        proc.require(digest(raw) == entry["request"]["sha256"], "run request differs from its pin")
        heads[entry["run_id"]] = json.loads(raw)["training"]["head"]''',
         '''    enf_batch = spec.get("purpose") == ENF_PURPOSE  # v18: the E-nf request has no training block
    heads = {}
    for entry in runs:  # v16: the head comes from the run's own pinned request (stage v19 specs have no run_heads)
        raw = read_file(Path(entry["request"]["path"]), REQUEST_CAP)
        proc.require(digest(raw) == entry["request"]["sha256"], "run request differs from its pin")
        heads[entry["run_id"]] = None if enf_batch else json.loads(raw)["training"]["head"]''')
t = swap(t, '''        classes[entry["run_id"]] = classify_run(run_root, row["status"], heads[entry["run_id"]],
                                                len(row["admissions"]), row.get("not_started_cause"))''',
         '''        if enf_batch:
            classes[entry["run_id"]] = classify_enf_run(run_root, row["status"], len(row["admissions"]),
                                                        row.get("not_started_cause"))
            continue
        classes[entry["run_id"]] = classify_run(run_root, row["status"], heads[entry["run_id"]],
                                                len(row["admissions"]), row.get("not_started_cause"))''')
files[name] = t

# ---------------------------------------------------------------------------------------------------- remote v19
name = "a4_detached_remote_v18.py"
t = head(load(name), name, "supervisor v18 (import and the watchdog's bundle file); nothing else.")
t = swap(t, "import a4_detached_supervisor_v17 as sup\n", "import a4_detached_supervisor_v18 as sup\n")
t = swap(t, 'str(bundle / "a4_detached_supervisor_v17.py")', 'str(bundle / "a4_detached_supervisor_v18.py")')
files[name] = t

# ---------------------------------------------------------------------------------------------------- accept v18
name = "a4_detached_accept_v17.py"
t = head(load(name), name, """imports common v27, remote v19 and supervisor v18; stage 1 of an E-nf batch (design
section 5): the one run "enf" carries no checkpoint pin or prefix listing; a COMPLETE run's receipt is checked by
enf_receipt (schema skillformer_enf_completion_v1, this attempt and request, the report's canonical SHA equal to
report_sha256 and to the supervisor's report pin, the provenance pin, exact coverage of the request's targets and
unevaluable rows, consistent counts, the aggregate recomputed by enf_count_v1, ALL_UNEVALUABLE marked). An invalid
receipt never fails the readback: the run row records enf_receipt {valid: false, error} and the action is a failed
action (enf_result). enf_result builds the write-once ENF_RESULT.json entry; there is no C7 for E-nf.""")
t = swap(t, "import a4_action_common_v26 as c\n", "import a4_action_common_v27 as c\n")
t = swap(t, "import a4_detached_remote_v18 as remote\nimport a4_detached_supervisor_v17 as sup\n",
         "import a4_detached_remote_v19 as remote\nimport a4_detached_supervisor_v18 as sup\n")
t = swap(t, '''def accept_runs(value, plan, terminal):''', '''ENF_RECEIPT_KEYS = frozenset({"schema", "contract_id", "status", "parent_supervision", "child_exit_code", "attempt_id",
                              "request_sha256", "report_sha256", "provenance_sha256", "report"})
ENF_REPORT_KEYS = frozenset({"schema", "contract_id", "attempt_id", "request_sha256", "e_plan_sha256", "lock_sha256",
                             "records", "v0_artifacts_sha256", "enf_code_sha256", "rows", "aggregate", "all_unevaluable",
                             "outstanding_rows", "device", "torch_version"})
ENF_BASE_KEYS = frozenset({"category", "segment", "e_class", "e_attempt_id", "outstanding", "checkpoint_sha256",
                           "status", "reason"})
ENF_RUNTIME_UNEVALUABLE = ("UNEVALUABLE_PIN_MISMATCH", "UNEVALUABLE_ERROR")
ENF_RESULT_SCHEMA = "skillformer_enf_result_entry_v1"


def check_enf_report(report, request, request_sha):
    """Design section 5 (accept v18): coverage, provenance and count consistency of an embedded E-nf report."""
    import enf_count_v1 as enf
    require(isinstance(report, dict) and set(report) == ENF_REPORT_KEYS and report["schema"] == "skillformer_enf_report_v1"
            and report["contract_id"] == c.CONTRACT and report["attempt_id"] == request["attempt_id"]
            and report["request_sha256"] == request_sha and report["e_plan_sha256"] == request["e_plan"]["sha256"]
            and report["lock_sha256"] == request["e_plan_lock"]["sha256"]
            and report["enf_code_sha256"] == request["enf_code_sha256"]
            and report["v0_artifacts_sha256"] == {k: request["data_artifacts"]["V0"][k]["sha256"]
                                                  for k in ("inputs", "targets")}
            and type(report["records"]) is int and report["records"] > 0
            and isinstance(report["device"], str) and isinstance(report["torch_version"], str),
            "the E-nf report identity differs")
    n = report["records"]
    targets = {t["run_id"]: t for t in request["targets"]}
    uneval = {u["run_id"]: u for u in request["unevaluable"]}
    rows = report["rows"]
    require(isinstance(rows, dict) and set(rows) == set(targets) | set(uneval)
            and len(targets) + len(uneval) == len(rows), "the E-nf report does not cover the request's rows exactly once")
    for rid, row in rows.items():
        require(isinstance(row, dict), "an E-nf report row is not an object")
        if rid in uneval:
            u = uneval[rid]
            require(row == {"category": None, "segment": u["segment"], "e_class": u["e_class"],
                            "e_attempt_id": u["e_attempt_id"], "outstanding": u["outstanding"],
                            "checkpoint_sha256": None, "status": u["status"], "reason": u["reason"]},
                    "a prepared unevaluable row differs from the request: " + rid)
            continue
        t = targets[rid]
        require(ENF_BASE_KEYS <= set(row) and row["category"] == t["category"] and row["segment"] == t["segment"]
                and row["e_class"] == t["e_class"] and row["e_attempt_id"] == t["e_attempt_id"]
                and row["outstanding"] == t["outstanding"] and row["checkpoint_sha256"] == t["checkpoint"]["sha256"],
                "an evaluated row differs from its target: " + rid)
        if row["status"] == "EVALUATED":
            require(set(row) == ENF_BASE_KEYS | {"numerator", "denominator", "records_examined", "proportion"}
                    and row["reason"] is None and type(row["numerator"]) is int and type(row["denominator"]) is int
                    and 0 <= row["numerator"] <= row["denominator"] == n and row["records_examined"] == n,
                    "an evaluated row's counts are inconsistent: " + rid)
        elif row["status"] == "UNEVALUABLE_INCOMPLETE_PASS":
            require(set(row) == ENF_BASE_KEYS | {"denominator", "records_examined"} and row["reason"] is None
                    and row["denominator"] == n and type(row["records_examined"]) is int
                    and 0 <= row["records_examined"] < n, "an incomplete-pass row differs: " + rid)
        else:
            require(row["status"] in ENF_RUNTIME_UNEVALUABLE and set(row) == ENF_BASE_KEYS
                    and isinstance(row["reason"], str) and row["reason"], "a run-time unevaluable row differs: " + rid)
    require(report["aggregate"] == enf.aggregate(rows), "the E-nf aggregate differs from enf_count_v1's recomputation")
    evaluated = sum(bucket["evaluated"] for bucket in report["aggregate"]["categories"].values())
    require(report["all_unevaluable"] is (evaluated == 0)
            and report["outstanding_rows"] == sorted(rid for rid, row in rows.items() if row["outstanding"]),
            "the E-nf report's ALL_UNEVALUABLE flag or outstanding rows differ")


def enf_receipt(run_id, files, pins, request, run_row):
    """(completion SHA, {valid, all_unevaluable, report_sha256, error}) of the E-nf run's receipt (never raises on a
    malformed receipt: that is a failed action, recorded)."""
    raw = files.get("training/completion.json")
    require(raw is not None, "a COMPLETE run returned no completion receipt: " + run_id)
    try:
        completion = json.loads(raw)
        require(isinstance(completion, dict) and raw == canonical(completion) and set(completion) == ENF_RECEIPT_KEYS
                and completion["schema"] == sup.ENF_RECEIPT_SCHEMA and completion["contract_id"] == c.CONTRACT
                and completion["status"] == "ACCEPTED_BY_PARENT_SUPERVISOR"
                and completion["parent_supervision"] == "SUCCESS"
                and type(completion["child_exit_code"]) is int and completion["child_exit_code"] == 0
                and completion["attempt_id"] == request["attempt_id"]
                and completion["request_sha256"] == run_row["request"]["sha256"]
                and completion["report_sha256"] == digest(canonical(completion["report"]))
                == pins["files"]["training/nonfinite_v0_report.json"]["sha256"]
                and completion["provenance_sha256"] == pins["files"]["training/enf_provenance.json"]["sha256"],
                "the E-nf receipt does not bind this attempt, request, report and provenance")
        check_enf_report(completion["report"], request, run_row["request"]["sha256"])
    except (ValueError, KeyError, TypeError) as exc:
        return digest(raw), {"valid": False, "all_unevaluable": None, "report_sha256": None, "error": str(exc)[:500]}
    return digest(raw), {"valid": True, "all_unevaluable": completion["report"]["all_unevaluable"],
                         "report_sha256": completion["report_sha256"], "error": None}


def accept_runs(value, plan, terminal):''')
t = swap(t, '''            check_observation(run_id, pins, klass)''', '''            check_observation(run_id, pins, klass)
            require("training/checkpoint.pt" not in pins["files"] and pins["prefix_names"] is None,
                    "an E-nf run carries a checkpoint pin or a prefix listing: " + run_id)  # v18''')
t = swap(t, '''        if klass == "COMPLETE":
            row["completion_sha256"] = complete_receipt(run_id, files, pinned[run_id], request, spec, run_row)''',
         '''        if klass == "COMPLETE":  # v18: the E-nf receipt (chain s2n serves only E-nf)
            row["completion_sha256"], row["enf_receipt"] = enf_receipt(run_id, files, pinned[run_id], request, run_row)''')
t = swap(t, '''def detached_terminal(value, target, plan):''', '''def enf_result(verified, target_plan, entry, record):
    """v18: the write-once ENF_RESULT.json entry of a reconciled stage-1 readback (design section 5, gate v27):
    REPORT_ACCEPTED or ALL_UNEVALUABLE with the receipt and report, or FAILED_ACTION (a FAILED / UNKNOWN /
    never-started run, an invalid receipt, or a terminal without per-run classes). A failed action is retried only as a
    new approved action b<k+1>."""
    _, requests, _ = c.task_config(target_plan)
    request = requests[c.ENF_RUN_ID]
    base = {"schema": ENF_RESULT_SCHEMA, "entry": entry, "batch_entry": target_plan["entry"],
            "plan_sha256": request["e_plan"]["sha256"], "attempt_id": request["attempt_id"],
            "request_sha256": target_plan["payload"]["files"]["request_enf.json"]["sha256"],
            "detached_outcome": verified["outcome"]}
    failed = dict(base, outcome="FAILED_ACTION", run_class=None, completion_sha256=None, receipt_error=None,
                  receipt=None, report=None)
    if verified["outcome"] != "COMPLETE":
        return failed
    row = verified["runs"][c.ENF_RUN_ID]
    if row["class"] != "COMPLETE":
        return dict(failed, run_class=row["class"])
    if not row["enf_receipt"]["valid"]:
        return dict(failed, run_class="COMPLETE", completion_sha256=row["completion_sha256"],
                    receipt_error=row["enf_receipt"]["error"])
    raw = stage1_completions(record, verified)[c.ENF_RUN_ID]
    receipt = json.loads(raw)
    report = receipt["report"]
    return dict(base, outcome="ALL_UNEVALUABLE" if report["all_unevaluable"] else "REPORT_ACCEPTED",
                run_class="COMPLETE", completion_sha256=digest(raw), receipt_error=None, receipt=receipt,
                report=report)


def detached_terminal(value, target, plan):''')
files[name] = t

# ---------------------------------------------------------------------------------------------------- accept_evidence v3
name = "accept_evidence_v2.py"
t = head(load(name), name, "imports common v27 and remote v19; nothing else (E-nf never runs an evidence readback: "
                           "common v27 refuses the action).")
t = swap(t, "import a4_action_common_v26 as c\nimport a4_detached_remote_v18 as remote\n",
         "import a4_action_common_v27 as c\nimport a4_detached_remote_v19 as remote\n")
files[name] = t

# ---------------------------------------------------------------------------------------------------- gate v27
name = "a4_action_gate_v26.py"
t = head(load(name), name, """common v27, runner v27, accept v18 and accept_evidence_v3; ledger_step for E-nf (design
section 5): no attempt-ledger call ever; a reconciled stage-1 readback writes the write-once entry
ENTRIES_S2/<readback entry>/ENF_RESULT.json (accept v18 enf_result) and, for an accepted report,
NONFINITE_V0_REPORT.json beside it (the report's canonical bytes); a withdrawn launch or a transport failure writes
nothing.""")
t = swap(t, "import a4_action_common_v26 as c  # noqa: E402\n", "import a4_action_common_v27 as c  # noqa: E402\n")
t = swap(t, "import a4_action_runner_v26 as runner", "import a4_action_runner_v27 as runner", count=2)
t = swap(t, '''def ledger_step(step, plan, plan_pin, name, ledger_root, entries_root):
    """Advance the attempt ledger and write the step-2 entries after the policy write (design 3.7)."""
    import step2_entries_v1 as E
    kind = step[0]''', '''ENF_RESULT_NAME, ENF_REPORT_NAME = "ENF_RESULT.json", "NONFINITE_V0_REPORT.json"


def ledger_step(step, plan, plan_pin, name, ledger_root, entries_root):
    """v27 (E-nf): no attempt ledger. A reconciled stage-1 readback writes ENF_RESULT.json (and the report file for an
    accepted report) under its own entry; nothing else writes."""
    import step2_entries_v1 as E
    kind = step[0]
    if kind in ("withdraw", "stage1_transport"):
        return
    require(kind == "stage1", "E-nf has no evidence readback")
    _, target, verified, record = step
    import a4_detached_accept_v18 as accept
    folder = Path(entries_root) / name
    result = accept.enf_result(verified, target, name, record)
    E.write_new(folder / ENF_RESULT_NAME, E.dumps(result))
    if result["report"] is not None:
        E.write_new(folder / ENF_REPORT_NAME, E.dumps(result["report"]))


def _v26_ledger_step(step, plan, plan_pin, name, ledger_root, entries_root):  # batch E only; never called in chain s2n
    import step2_entries_v1 as E
    kind = step[0]''')
t = swap(t, "        import a4_detached_accept_v17 as accept\n", "        import a4_detached_accept_v18 as accept\n")
t = swap(t, "    import accept_evidence_v2 as acceptor\n", "    import accept_evidence_v3 as acceptor\n")
files[name] = t

# ---------------------------------------------------------------------------------------------------- runner v27
name = "a4_action_runner_v26.py"
t = head(load(name), name, "common v27, accept v18, accept_evidence_v3, the payload sources supervisor v18 and remote "
                           "v19; an E-nf launch registers nothing (no attempt ledger: register_launches is not "
                           "called, ledger_launch_registered stays false); nothing else.")
t = swap(t, "import a4_action_common_v26 as c  # noqa: E402\n", "import a4_action_common_v27 as c  # noqa: E402\n")
t = swap(t, "import a4_detached_accept_v17 as accept  # noqa: E402\nimport accept_evidence_v2 as evidence_accept  # noqa: E402\n",
         "import a4_detached_accept_v18 as accept  # noqa: E402\nimport accept_evidence_v3 as evidence_accept  # noqa: E402\n")
t = swap(t, '''    "a4_detached_supervisor_v17": HERE / "a4_detached_supervisor_v17.py",
    "a4_detached_remote_v18": HERE / "a4_detached_remote_v18.py",''',
         '''    "a4_detached_supervisor_v18": HERE / "a4_detached_supervisor_v18.py",
    "a4_detached_remote_v19": HERE / "a4_detached_remote_v19.py",''')
t = swap(t, '''        if action == "task-launch":  # design 3.7: register right before the single SSH call
            registered = True  # attempted: a partial registration is withdrawn row by row if no SSH call follows
            register_launches(plan, led, digest(method_raw))
''', '''        require(led is None, "E-nf has no attempt ledger")  # v27: nothing is registered before the SSH call
''')
files[name] = t

# ---------------------------------------------------------------------------------------------------- executor v17
name = "execute_delegated_action_v16.py"
t = head(load(name), name, "chain s2n: common v27, gate v27 and runner v27 beside this file; method records under "
                           "EXECUTION_V17; the actions are upload_bundle, launch and readback1..3 (no plan upload, no "
                           "evidence readback); nothing else.")
t = swap(t, "import a4_action_common_v26 as c  # noqa: E402", "import a4_action_common_v27 as c  # noqa: E402")
t = swap(t, 'GATE = HERE / "a4_action_gate_v26.py"\nRUNNER = HERE / "a4_action_runner_v26.py"',
         'GATE = HERE / "a4_action_gate_v27.py"\nRUNNER = HERE / "a4_action_runner_v27.py"')
t = swap(t, '''ACTIONS = {"upload_bundle": ("UPLOAD_BUNDLE_FINAL.json", "UPLOAD_BUNDLE_REQUEST.md", "PASS"),
           "upload_plan": ("UPLOAD_PLAN_FINAL.json", "UPLOAD_PLAN_REQUEST.md", "PASS"),
           "launch": ("LAUNCH_FINAL.json", "LAUNCH_REQUEST.md", "LAUNCHED"),
           **{"readback%d" % i: ("READBACK_R%d_FINAL.json" % i, "READBACK_R%d_REQUEST.md" % i, "READBACK_PASS")
              for i in (1, 2, 3)},
           **{"evidence%d" % j: ("EVIDENCE_E%d_FINAL.json" % j, "EVIDENCE_E%d_REQUEST.md" % j, "READBACK_PASS")
              for j in (1, 2, 3, 4)}}''', '''ACTIONS = {"upload_bundle": ("UPLOAD_BUNDLE_FINAL.json", "UPLOAD_BUNDLE_REQUEST.md", "PASS"),
           "launch": ("LAUNCH_FINAL.json", "LAUNCH_REQUEST.md", "LAUNCHED"),
           **{"readback%d" % i: ("READBACK_R%d_FINAL.json" % i, "READBACK_R%d_REQUEST.md" % i, "READBACK_PASS")
              for i in (1, 2, 3)}}''')
t = swap(t, 'HERE / "EXECUTION_V16"', 'HERE / "EXECUTION_V17"')
files[name] = t

# ---------------------------------------------------------------------------------------------------- bindings v3
name = "bindings_s2_v2.py"
t = head(load(name), name, """common v27 and prepare_enf_v1 (one E-nf action); no plan upload (the plan folder is batch
E's): the launch links the uploaded plan folder from a local copy of its files (the folder given on the command line,
e.g. an E bindings' PREP/plan), whose e_plan.json must be the E-nf request's plan; the launch request names the
targets, unevaluable rows and records; no evidence plans.
usage (v3): python -I -B bindings_s2_v3.py batch <config.json> <W_seconds> <plan folder copy> <out folder>""")
t = swap(t, "import a4_action_common_v26 as c  # noqa: E402", "import a4_action_common_v27 as c  # noqa: E402")
t = swap(t, '''def batch(config_path, w_seconds, out):
    out = Path(out)
    require(not out.exists(), "the bindings folder exists already")
    import prepare_step2_v2 as prep''', '''def batch(config_path, w_seconds, plan_dir, out):
    out = Path(out)
    require(not out.exists(), "the bindings folder exists already")
    import prepare_enf_v1 as prep''')
t = swap(t, '''    plan_files = {name[5:]: {"path": str((out / "PREP" / name).resolve()), "sha256": digest(raw)}
                  for name, raw in files.items() if name.startswith("plan/")}''',
         '''    plan_files = {p.name: pin(p) for p in sorted(Path(plan_dir).iterdir()) if p.is_file()}
    require("e_plan.json" in plan_files, "the plan folder copy holds no e_plan.json")''')
t = swap(t, '''    up_plan = plan_doc(c.PLAN_ENTRY, "upload", c.path_for(c.WORK, c.PLAN_ENTRY), UPLOAD_LIMITS,
                       {"kind": "a4_s2e_plan", "files": plan_files})
''', '')
t = swap(t, '''    for name, plan in (("UPLOAD_PLAN", up_plan), ("UPLOAD_BUNDLE", up_bundle), ("LAUNCH", launch)):''',
         '''    for name, plan in (("UPLOAD_BUNDLE", up_bundle), ("LAUNCH", launch)):''')
t = swap(t, '''            extra = ["runs: %s" % ", ".join(r["run_id"] for r in spec["runs"]),
                     "segment %s; max_parallel %d; prepare manifest %s" % (manifest["segment"], spec["max_parallel"],
                                                                            digest(files["PREPARE_MANIFEST.json"]))]''',
         '''            enf_request = json.loads(files["task/request_enf.json"])
            extra = ["E-nf attempt %s; targets %d; unevaluable %d; EVALUATE_AS_IS records %d" % (
                         enf_request["attempt_id"], len(enf_request["targets"]), len(enf_request["unevaluable"]),
                         len(enf_request["outstanding_decisions"])),
                     "targets file %s; prepare manifest %s" % (manifest["targets_sha256"],
                                                               digest(files["PREPARE_MANIFEST.json"]))]''')
t = swap(t, '''    if argv[:1] == ["batch"] and len(argv) == 4:
        print(json.dumps(batch(argv[1], int(argv[2]), argv[3]), indent=1))
        return 0
    if argv[:1] == ["evidence"] and len(argv) == 5:
        print(json.dumps(evidence(argv[1], int(argv[2]), argv[3], argv[4].split(",")), indent=1))
        return 0''', '''    if argv[:1] == ["batch"] and len(argv) == 5:
        print(json.dumps(batch(argv[1], int(argv[2]), argv[3], argv[4]), indent=1))
        return 0''')
t = swap(t, '''def evidence(bindings, j, stage1_entry, run_ids, policy_path=None, entries_root=None):''',
         '''def _v2_evidence(bindings, j, stage1_entry, run_ids, policy_path=None, entries_root=None):  # never used for E-nf''')
files[name] = t

out_dir.mkdir(exist_ok=True)
for name, text in files.items():
    path = out_dir / OUT[name]
    path.write_bytes(text.encode("utf-8"))
    print(OUT[name], hashlib.sha256(text.encode("utf-8")).hexdigest())
