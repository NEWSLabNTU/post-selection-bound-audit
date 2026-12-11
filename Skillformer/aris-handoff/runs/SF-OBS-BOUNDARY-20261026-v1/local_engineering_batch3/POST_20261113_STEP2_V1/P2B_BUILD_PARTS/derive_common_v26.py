"""Derive a4_action_common_v26.py (chain s2e, batch E) from the frozen common v25 (asserted replacements).
PACKAGE2B_DESIGN_ADDENDUM_V3.md section 7 (design PASS CODEX_REVIEW_ATTEMPT20).
usage: python -I -B derive_common_v26.py <a4_action_common_v25.py> <out a4_action_common_v26.py>
"""
import hashlib
import sys
from pathlib import Path

V25 = "472bf150550a788fbf6f6cd73a308a08e36933dfb8dc530b8c50ae68f75b0014"
src, dst = Path(sys.argv[1]), Path(sys.argv[2])
raw = src.read_bytes()
assert hashlib.sha256(raw).hexdigest() == V25, "not the frozen common v25"
t = raw.decode("utf-8")
assert "\r\n" not in t


def swap(old, new, count=1):
    global t
    assert t.count(old) == count, (t.count(old), old[:100])
    t = t.replace(old, new)


swap('"""Local plan, approval, ledger and sequence validation for the step-2 profile (common v25, chain s2; package 2a).\n',
     '''"""Local plan, approval, ledger and sequence validation for batch E (common v26, chain s2e; package 2b, 2026-11-14;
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
''')
swap('''P1 = B3 / "POST_20261110_FORMAL_CHAIN_V1"
''', '''P1 = B3 / "POST_20261110_FORMAL_CHAIN_V1"
P2B = STEP2 / "P2B"
''')
swap('sys.path[:0] = [str(HERE), str(STEP2), str(SITE241), str(P1), str(DIAG)]',
     'sys.path[:0] = [str(HERE), str(P2B), str(STEP2), str(SITE241), str(P1), str(DIAG)]')
swap('PURPOSE = "u_calibration_2h"\nSPEC_SCHEMA = "skillformer_stage2_batch_v2"',
     'PURPOSE = "engineering_coverage_E"\nSPEC_SCHEMA = "skillformer_stage2_batch_v3"')
swap('''PLAN_ENTRY = "a4_s2u_plan"
TASK_PATTERN = re.compile(r"a4_s2u_([0-9a-f]{8})_b([1-9][0-9]{0,2})")
READBACK_PATTERN = re.compile(r"(a4_s2u_[0-9a-f]{8}_b[1-9][0-9]{0,2})_r([123])")
EVIDENCE_PATTERN = re.compile(r"(a4_s2u_[0-9a-f]{8}_b[1-9][0-9]{0,2})_e([1-4])")
BUNDLE_PATTERN = re.compile(r"(a4_s2u_[0-9a-f]{8}_b[1-9][0-9]{0,2})_bundle")''',
     '''PLAN_ENTRY = "a4_s2e_plan"
TASK_PATTERN = re.compile(r"a4_s2e_([0-9a-f]{8})_b([1-9][0-9]{0,2})")
READBACK_PATTERN = re.compile(r"(a4_s2e_[0-9a-f]{8}_b[1-9][0-9]{0,2})_r([123])")
EVIDENCE_PATTERN = re.compile(r"(a4_s2e_[0-9a-f]{8}_b[1-9][0-9]{0,2})_e([1-4])")
BUNDLE_PATTERN = re.compile(r"(a4_s2e_[0-9a-f]{8}_b[1-9][0-9]{0,2})_bundle")
EXTRA_CONTROLS = frozenset({"gates.json", "q_lock.json", "joint_identity_decision.json", "continuation.json"})
CONTROL_RE = re.compile(r"(request|policy)_[a-z0-9_]{1,24}\\.json")''')
swap('''CHAIN_FILES = {"a4_detached_supervisor_v16.py": HERE, "a4_detached_remote_v17.py": HERE,
               "a4_detached_accept_v16.py": HERE, "accept_evidence_v1.py": HERE, "a4_action_common_v25.py": HERE,
               "a4_action_gate_v25.py": HERE, "a4_action_runner_v25.py": HERE, "execute_delegated_action_v15.py": HERE,
               "attempt_ledger_v1.py": STEP2, "step2_entries_v1.py": STEP2, "prepare_step2_v1.py": STEP2,
               "a4_remote_stage_v19.py": P1}
CLOSURE_FOLDERS = (P1,''', '''CHAIN_FILES = {"a4_detached_supervisor_v17.py": HERE, "a4_detached_remote_v18.py": HERE,
               "a4_detached_accept_v17.py": HERE, "accept_evidence_v2.py": HERE, "a4_action_common_v26.py": HERE,
               "a4_action_gate_v26.py": HERE, "a4_action_runner_v26.py": HERE, "execute_delegated_action_v16.py": HERE,
               "attempt_ledger_v2.py": P2B, "step2_entries_v1.py": STEP2, "prepare_step2_v2.py": P2B,
               "make_e_plan_v1.py": P2B, "edet_triple_state_v1.py": P2B, "edet_report_v3.py": P2B,
               "q_lock_registry_v1.py": P2B, "lock_q_grid_v3.py": P2B, "a4_remote_stage_v20.py": P2B}
CLOSURE_FOLDERS = (P2B, P1,''')
swap('''def _stage():
    import a4_remote_stage_v19 as stage  # P1 is on the path through STEP2 tools; the reviewed stage v19
    return stage''', '''def _stage():
    import a4_remote_stage_v20 as stage  # P2B is first on the path; the stage of chain s2e
    return stage''')
swap('''    """Local path of a stage v19 REVIEWED closure file with exactly its reviewed bytes."""''',
     '''    """Local path of a stage v20 REVIEWED closure file with exactly its reviewed bytes."""''')
swap('''    raise ValueError("no local source with stage v19's reviewed bytes for " + name)''',
     '''    raise ValueError("no local source with stage v20's reviewed bytes for " + name)''')
swap('''            require(files[name]["sha256"] == expected, "template bundle and stage v19 closure differ on " + name)''',
     '''            require(files[name]["sha256"] == expected, "template bundle and stage v20 closure differ on " + name)''')
swap('''    files["a4_remote_stage_v19.py"] = {"path": str(P1 / "a4_remote_stage_v19.py"),
                                       "sha256": sha(P1 / "a4_remote_stage_v19.py")}
    files["a4_detached_supervisor_v16.py"] = {"path": str(HERE / "a4_detached_supervisor_v16.py"),
                                              "sha256": sha(HERE / "a4_detached_supervisor_v16.py")}''',
     '''    files["a4_remote_stage_v20.py"] = {"path": str(P2B / "a4_remote_stage_v20.py"),
                                       "sha256": sha(P2B / "a4_remote_stage_v20.py")}
    files["a4_detached_supervisor_v17.py"] = {"path": str(HERE / "a4_detached_supervisor_v17.py"),
                                              "sha256": sha(HERE / "a4_detached_supervisor_v17.py")}''')
swap('''    import prepare_step2_v1 as prep
    return prep.build(json_pin(config_pin, canonical_required=False), frozen)''',
     '''    import prepare_step2_v2 as prep
    return prep.build(json_pin(config_pin, canonical_required=False), frozen)''')
swap('''def continuation_snapshot(payload):
    """The immutable continuation snapshot of a launch plan: {histories, rulings} from its pinned continuation.json, an
    empty snapshot for a continuation whose listed rows have no attempt yet, or None for a first batch."""
    config = json_pin(payload["prepare"]["config"], canonical_required=False)
    if config.get("continuation") is None:
        require("continuation.json" not in payload["files"], "a first batch carries no continuation record")
        return None
    if "continuation.json" not in payload["files"]:
        return {"histories": {}, "rulings": {}}
    record = json.loads(read_pin(payload["files"]["continuation.json"]))
    return {"histories": record["histories"], "rulings": record["rulings"]}''',
     '''def continuation_snapshot(payload):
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
            "lock": lock}''')
swap('''    """The batch's spec, requests and authorizations, each equal to prepare_step2_v1's output for the pinned config."""''',
     '''    """The batch's spec, requests and authorizations, each equal to prepare_step2_v2's output for the pinned config."""''')
swap('''    verify_files(payload["files"], max_files=2 * MAX_RUNS + 2)''',
     '''    require(all(name in EXTRA_CONTROLS or name == "task_spec.json" or CONTROL_RE.fullmatch(name) for name in controls),
            "an unexpected batch-E control file")
    verify_files(payload["files"], max_files=2 * MAX_RUNS + 1 + len(EXTRA_CONTROLS))''')
swap('''            and spec["max_parallel"] == 1 and spec["module_root"] == b["root"]
            and spec["batch_output_dir"] == path_for(root, "batch")
            and 1 <= len(spec["runs"]) <= MAX_RUNS, "step-2 spec identity differs (calibration is serial)")''',
     '''            and spec["max_parallel"] in (1, 2) and spec["module_root"] == b["root"]
            and spec["batch_output_dir"] == path_for(root, "batch")
            and 1 <= len(spec["runs"]) <= MAX_RUNS, "batch-E spec identity differs")''')
swap('''                and requests[rid]["limits"]["output_bytes"] == RUN_OUTPUT_BYTES
                and "edet_pair_parallel_authorized" not in auths[rid], "run limits or authorization differ")''',
     '''                and requests[rid]["limits"]["output_bytes"] == RUN_OUTPUT_BYTES
                and auths[rid].get("edet_pair_parallel_authorized", False) is (
                    spec["max_parallel"] == 2 and "e_two_lane_triple_state_sha256" not in auths[rid]),
                "run limits or the parallel authorization differ")''')
swap('''def plan_rows(spec, requests):
    """{run_id: (row, attempt_id)} of the spec's runs from the generated plan file (local prepare output)."""
    import e_roster_v1 as roster
    out = {}
    for run in spec["runs"]:
        rid = run["run_id"]
        out[rid] = requests[rid]["attempt_id"]
    require(set(out) <= {"ucal_%s_%d" % ("raw" if r["head"] == "raw_waypoint" else "out", r["seed"])
                         for r in roster.calibration_rows()}, "a run outside the calibration rows")
    return out''', '''def plan_rows(spec, requests):
    """{run_id: attempt_id} of the spec's runs; every run id must be a batch-E row (batch_row refuses otherwise)."""
    out = {}
    for run in spec["runs"]:
        rid = run["run_id"]
        batch_row(rid, requests)
        out[rid] = requests[rid]["attempt_id"]
    return out''')
swap('''            require(plan["payload"]["kind"] == "a4_s2u_plan", "upload scope differs")
            exact(plan["payload"]["files"], {"ucal_plan.json", "AMENDMENT_V6_ENTRY_EXCERPT_V2.md"}, "plan folder files")
            verify_files(plan["payload"]["files"])''', '''            require(plan["payload"]["kind"] == "a4_s2e_plan", "upload scope differs")
            files = plan["payload"]["files"]
            require(isinstance(files, dict) and "e_plan.json" in files, "the plan folder carries e_plan.json")
            verify_files(files)
            e_plan = json.loads(read_pin(files["e_plan.json"]))
            require(all(item["path"].rsplit("/", 1)[0] == path_for(WORK, PLAN_ENTRY)
                        for item in e_plan["u_sources"].values()), "the plan's U sources are not in the plan folder")
            names = {"e_plan.json"} | {item["path"].rsplit("/", 1)[1] for item in e_plan["u_sources"].values()}
            exact(files, names, "plan folder files")''')
swap('''        history, pending, _ = led.state(calibration_row(rid), plan_rulings(target).get(rid))''',
     '''        history, pending, _ = led.state(batch_row(rid, requests), plan_rulings(target).get(rid))''')
swap('''def ledger_for(spec, requests, ledger_root=None):
    import attempt_ledger_v1 as L
    import e_roster_v1 as roster
    shas = {r["e_plan"]["sha256"] for r in requests.values()}
    require(len(shas) == 1, "requests name different plans")
    return L.Ledger(ledger_root or LEDGER_ROOT, roster.PLAN_SCHEMA_UCAL, shas.pop(), roster.CALIBRATION_SEGMENT,
                    roster.CALIBRATION_ATTENTION, None)


def calibration_row(run_id):
    import e_roster_v1 as roster
    for row in roster.calibration_rows():
        if run_id == "ucal_%s_%d" % ("raw" if row["head"] == "raw_waypoint" else "out", row["seed"]):
            return dict(row, run_id=run_id)
    raise ValueError("not a calibration run: " + run_id)''', '''def ledger_for(spec, requests, ledger_root=None):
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
    return e_row(run_id, requests[run_id]["training"]["updates"])[1]''')
swap('''        row = calibration_row(rid)''', '''        row = batch_row(rid, requests)''')
swap(r'''a4_detached_supervisor_v16\.py watchdog''', r'''a4_detached_supervisor_v17\.py watchdog''')
swap(r'''a4_detached_supervisor_v16\.py supervise''', r'''a4_detached_supervisor_v17\.py supervise''')
swap(r'''a4_remote_stage_v19\.py batch''', r'''a4_remote_stage_v20\.py batch''')
swap(r'''a4_remote_stage_v19\.py run-one''', r'''a4_remote_stage_v20\.py run-one''')
dst.write_bytes(t.encode("utf-8"))
print(hashlib.sha256(t.encode("utf-8")).hexdigest())
