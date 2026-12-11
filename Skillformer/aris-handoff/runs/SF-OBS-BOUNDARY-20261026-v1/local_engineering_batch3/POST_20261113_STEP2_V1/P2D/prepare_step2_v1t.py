# -*- coding: utf-8 -*-
"""prepare_step2_v1t (package 2d, 2026-11-15; PACKAGE2D_TIMELIMIT_DESIGN_V2.md section 3.4, design PASS
CODEX_REVIEW_ATTEMPT32; carry-forward items 2 and 4). Derived from the frozen prepare_step2_v1 (006b357f...) by
P2D_BUILD_PARTS/derive_stage_prepare_build_v1t.py. Changes:
- closure: stage v19t, attempt_ledger_v1t, e_attempt_schema_v1t, eng_gates_v2t;
- config keys `v62` (null or the pin of the amendment v6.2 V2 text, SHA 1a44d42b...) and `entries_root` (null or the
  local ENTRIES_S2 root);
- the cap rule (both directions): a batch with any row in V62_ROWS = {ucal_out_1001, ucal_out_1002, ucal_out_1003}
  must consist only of those rows, pin `v62` and use limits.seconds exactly 36,000; any other batch uses at most 21,600
  seconds and no `v62`;
- the time-limit extension may appear in the continuation rulings only for ucal_out_1001; then, in both the live and
  the frozen (validation) path, the ORIGINAL evidence is re-verified from the entries before any file is generated:
  the r1 stage-1 and e1 evidence summaries by their SHA constants, the evidence row of the original attempt, and the
  returned failure record file by the ORIGINAL failure SHA with its phase, error, class, kind and failure_evidence
  fields equal to the eligible values (round 1 B2: the top-level phase is checked here, before admission).

Predecessor text follows.

Deterministic generator of a step-2 calibration batch (package 2a; PACKAGE2_DESIGN_ADDENDUM_V2 sections 3.1, 3.5,
3.7; design PASS CODEX_REVIEW_ATTEMPT14; carry-forward P2_DESIGN_CARRY_FORWARD_V1 item 1).

What it generates (never edited by hand; the user approves the generated set, compared byte for byte):
- the pre-U calibration plan skillformer_ucal_plan_v1 (six registered rows, e_roster_v1.calibration_rows, run ids
  ucal_<raw|out>_<seed>, binding the reviewed amendment v6.1 excerpt AMENDMENT_V6_ENTRY_EXCERPT_V2.md);
- per row: the training request and the policy authorization for entry v2 (formal_eng_coverage_run_v2.eng_gate on
  boundary v17's common_gate), attempt id s2_k<k>_<run_id>;
- the stage v19 batch spec (skillformer_stage2_batch_v2, purpose u_calibration_2h, max_parallel 1);
- for a continuation batch: the stage v19 continuation record (skillformer_e_continuation_v1) holding the ledger's
  CURRENT history of each listed row byte-identically, the registered rulings, and a cover file naming each history's
  SHA and ledger version;
- PREPARE_MANIFEST.json: every generated file's SHA-256, the config SHA, this tool's SHA.

Sources (all pinned by SHA in the config; nothing is invented):
- the template request/policy/task of a reviewed 241 rerun binding (RERUN_V1_241/BINDINGS_*/task): contract and
  allocation, data artifacts (evo role stores), data tool SHAs (code_sha256 / tool_sha256), the codec-1 reference,
  model sources, role freeze, shared controls, the A4 native phase plan and its codec predecessor. Diagnostic-only
  fields are dropped; the training block becomes the calibration row; the closure becomes stage v19's REVIEWED set
  (training_code_sha256 = boundary v17 TRAINING_FILES, engineering_code_sha256 = entry v2 ENTRY_FILES);
- server paths: the plan folder <work_root>/a4_s2u_plan/ (ucal_plan.json and the excerpt; fixed, so the plan and its
  SHA are the same in every batch and continuation); the code bundle <work_root>/<entry>_bundle/ (module_root: the
  stage v19 closure, the shared controls, the model sources; written by the upload action); and the task root
  <work_root>/<entry>/ (launch controls task_spec.json, continuation.json, policy_<run>.json, request_<run>.json
  written flat by remote v17's launch; runs/<run_id>/training and batch/ by the stage);
- limits, expiry and scheduler controls given in the config (set by the user at batch approval).

Rules enforced here (code, not approval text):
- calibration is serial (amendment v6.1 "执行：串行"): max_parallel must be 1; no authorization carries
  edet_pair_parallel_authorized;
- rows with any attempt must be listed in the continuation (only the rows included in this batch; carry-forward item
  1); a first-attempt row must have the ledger's explicit empty history and k = 1; a continuation row must be launchable
  (attempt_ledger_v1.launchable: no pending launch, requeue-eligible) and k = attempts + 1;
- outputs are written into a new folder, exclusively, in canonical bytes.
usage: python -I -B prepare_step2_v1.py <config.json> <out folder (must not exist)>
       python -I -B prepare_step2_v1.py register <out folder> <ledger root>   (once per plan)
"""
from __future__ import annotations

import copy
import hashlib
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

CONFIG_SCHEMA = "skillformer_step2_prepare_config_v1"
MANIFEST_SCHEMA = "skillformer_step2_prepare_manifest_v1"
COVER_SCHEMA = "skillformer_step2_continuation_cover_v1"
CONFIG_KEYS = frozenset({"schema", "purpose", "template", "work_root", "entry", "limits", "expires_at",
                         "poll_seconds", "max_admissions", "max_parallel", "continuation", "excerpt",
                         "v62", "entries_root"})  # v1t
V62_ROWS = frozenset({"ucal_out_1001", "ucal_out_1002", "ucal_out_1003"})  # v1t: amendment v6.2 section 2 item 1
V62_SECONDS = 36000  # v1t: T_out (amendment v6.2 section 2 item 2)
GENERAL_SECONDS_MAX = 6 * 3600  # v1t: the user's general per-run cap (common v25 RUN_SECONDS_MAX)
EXTENSION_ROWS = ("ucal_out_1001",)  # v1t: amendment v6.2 section 2 item 3
TEMPLATE_KEYS = frozenset({"request", "policy", "task"})
LIMIT_KEYS = frozenset({"seconds", "output_bytes", "gpu_memory_cap_mib"})
CONT_KEYS = frozenset({"ledger_root", "rows", "rulings"})
ENTRY_RE = re.compile(r"a4_s2u_[0-9a-f]{8}_b[1-9][0-9]{0,2}")  # v23 ROOT_NAME needs the a4_ prefix
DIAG_REQUEST_KEYS = ("diagnostic", "diagnostic_observation", "calibration_code_sha256", "calibration_stage",
                     "a4_designated", "a4_plan_phase", "a4_plan_sha256", "updates_are_provisional")
DIAG_TRAINING_KEYS = ("diagnostic_observation", "diagnostic_variant")
DIAG_POLICY_KEYS = ("calibration_tool_sha256",)
PURPOSE = "u_calibration_2h"
PLAN_DIR = "a4_s2u_plan"  # <work_root>/a4_s2u_plan/: ucal_plan.json and the v6.1 excerpt, shared by every batch


class PrepareError(ValueError):
    """A refused input: nothing is written."""


def require(ok, message):
    if not ok:
        raise PrepareError(message)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def modules():
    """The reviewed closure (imports deferred so the module can be compiled anywhere)."""
    import a4_remote_stage_v19t as stage
    import attempt_ledger_v1t as ledger
    import e_attempt_schema_v1t as sch
    import e_roster_v1 as roster
    import formal_eng_coverage_run_v2 as entry
    import formal_training_boundary_v17 as boundary
    from formal_data_boundary_v3 import canonical
    return stage, ledger, sch, roster, entry, boundary, canonical


def _read_pinned(item, label):
    require(isinstance(item, dict) and set(item) == {"path", "sha256"}, label + ": pin fields differ")
    raw = Path(item["path"]).read_bytes()
    require(sha(raw) == item["sha256"], label + ": file differs from its pin")
    return raw


def _json(raw, label):
    try:
        value = json.loads(raw)
    except ValueError as exc:
        raise PrepareError(label + " is not JSON: %s" % exc) from exc
    require(isinstance(value, dict), label + " is not an object")
    return value


def _rebase(path, old_root, new_root):
    """A template server path under the template bundle root moved to this batch's bundle (same file name)."""
    require(isinstance(path, str) and path.startswith(old_root + "/"), "template path outside its bundle: " + path)
    return new_root + "/" + path[len(old_root) + 1:]


def check_config(config):
    require(isinstance(config, dict) and set(config) == CONFIG_KEYS and config["schema"] == CONFIG_SCHEMA,
            "config keys or schema differ")
    require(config["purpose"] == PURPOSE, "this generator prepares only the pre-U calibration batch")
    require(type(config["max_parallel"]) is int and config["max_parallel"] == 1,
            "calibration is serial (amendment v6.1): max_parallel must be 1")
    require(isinstance(config["template"], dict) and set(config["template"]) == TEMPLATE_KEYS, "template pins differ")
    work = config["work_root"]
    require(isinstance(work, str) and work.startswith("/") and not work.endswith("/") and ".." not in work,
            "work_root must be an absolute server path")
    require(isinstance(config["entry"], str) and ENTRY_RE.fullmatch(config["entry"]) is not None,
            "entry must be a4_s2u_<plan8>_b<n>")
    limits = config["limits"]
    require(isinstance(limits, dict) and set(limits) == LIMIT_KEYS and all(type(v) is int and v > 0
            for v in limits.values()) and 256 <= limits["gpu_memory_cap_mib"] <= 32768, "limits malformed")
    require(type(config["poll_seconds"]) is int and 30 <= config["poll_seconds"] <= 600
            and type(config["max_admissions"]) is int and 1 <= config["max_admissions"] <= 5,
            "scheduler controls malformed")
    require(isinstance(config["expires_at"], str) and re.fullmatch(
        r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d\+00:00", config["expires_at"]) is not None, "expires_at must be UTC +00:00")
    cont = config["continuation"]
    require(cont is None or (isinstance(cont, dict) and set(cont) == CONT_KEYS), "continuation fields differ")
    require(isinstance(config["excerpt"], dict) and set(config["excerpt"]) == {"path", "sha256"},
            "excerpt pin differs")
    require(config["v62"] is None or (isinstance(config["v62"], dict) and set(config["v62"]) == {"path", "sha256"}),
            "v62 pin differs")
    require(config["entries_root"] is None or isinstance(config["entries_root"], str), "entries_root differs")


def verify_original_evidence(entries_root, sch):
    """v1t (round 1 B2): the ORIGINAL attempt's accepted evidence, re-verified from the write-once entries and the
    returned failure record bytes before admission; refuses on a missing entry, another SHA or a contradictory field."""
    import step2_entries_v1 as E
    import stabilization_artifacts_v8 as art
    o = sch.ORIGINAL
    require(isinstance(entries_root, str) and entries_root, "the time-limit extension needs entries_root")
    try:
        _, s1_sha, _ = E.load_stage1(entries_root, o["stage1"]["readback_entry"])
        evidence, ev_sha, folder = E.load_evidence(entries_root, o["stage2"]["evidence_entry"])
        require(s1_sha == o["stage1"]["summary_sha256"] and ev_sha == o["stage2"]["summary_sha256"],
                "the original stage-1 or evidence summary differs from its constant")
        run = evidence["runs"].get(o["run_id"])
        require(isinstance(run, dict) and run["attempt_id"] == o["attempt_id"]
                and run["request_sha256"] == o["request_sha256"] and run["status"] == "FAILED_ACCEPTED"
                and run["returned"].get(art.FAILURE_PATH) == o["failure_record_sha256"],
                "the original evidence row differs")
        path = E.returned_path(folder, o["run_id"], art.FAILURE_PATH)
        E.pinned_file(path, o["failure_record_sha256"], E.RETURNED_CAP)
        record = json.loads(path.read_bytes())
    except (OSError, ValueError, KeyError, TypeError) as exc:
        raise PrepareError("the original time-limit evidence cannot be re-verified: %s" % exc) from exc
    evidence_fields = record.get("failure_evidence") if isinstance(record, dict) else None
    require(isinstance(record, dict) and record.get("phase") == o["failure_file_phase"]
            and record.get("error") == o["error"] and record.get("failure_class") == o["failure_class"]
            and record.get("failure_kind") == o["failure_kind"] and isinstance(evidence_fields, dict)
            and all(evidence_fields.get(k) == v for k, v in o["failure_evidence"].items()),
            "the original failure record is not the eligible time-limit failure")


def build(config, frozen=None):
    """{relative name: bytes} of every generated file. Pure apart from reading the pinned inputs and the ledger."""
    stage, ledger_mod, sch, roster, entry, boundary, canonical = modules()
    check_config(config)
    require(config["excerpt"]["sha256"] == entry.AMENDMENT_V61_EXCERPT_SHA256
            and Path(config["excerpt"]["path"]).name == roster.CALIBRATION_EXCERPT_NAME,
            "the excerpt is not the reviewed amendment v6.1 text")
    excerpt_raw = _read_pinned(config["excerpt"], "excerpt")
    t_request = _json(_read_pinned(config["template"]["request"], "template request"), "template request")
    t_policy = _json(_read_pinned(config["template"]["policy"], "template policy"), "template policy")
    t_task = _json(_read_pinned(config["template"]["task"], "template task"), "template task")
    old_root = t_task.get("module_root")
    require(isinstance(old_root, str) and old_root.startswith("/"), "template module_root differs")
    work, name = config["work_root"], config["entry"]
    base = work + "/" + name
    bundle, batch_dir = base + "_bundle", base + "/batch"  # code bundle (upload) apart from the task root (launch)
    plan_dir = work + "/" + PLAN_DIR  # fixed: the plan never depends on a batch (same plan in every continuation)

    rows = [dict(row, run_id="ucal_%s_%d" % ("raw" if row["head"] == "raw_waypoint" else "out", row["seed"]))
            for row in roster.calibration_rows()]
    roster.check_calibration_rows(rows)
    plan = {"schema": roster.PLAN_SCHEMA_UCAL, "contract_id": t_request["contract_id"], "purpose": PURPOSE,
            "candidate": "Q", "amendment_excerpt": {"path": plan_dir + "/" + roster.CALIBRATION_EXCERPT_NAME,
                                                    "sha256": config["excerpt"]["sha256"]},
            "rows": rows}
    plan_raw = canonical(plan)
    plan_sha = sha(plan_raw)
    require(name.startswith("a4_s2u_%s_" % plan_sha[:8]), "entry must carry the plan's first 8 hex: " + plan_sha[:8])

    # attempt index per row (first batch: k = 1 and no ledger read). A continuation reads the LIVE ledger only when it
    # is generated (frozen is None); validation re-runs it from the FROZEN snapshot (the pinned continuation record),
    # never from the live ledger, which the launch itself changes (code review round 1 B3). Rows not listed in this
    # batch are never read or rescheduled (carry-forward item 1; round 1 B4 second part).
    attempts_k, cont_histories, cont_rulings, cover_rows = {}, {}, {}, {}
    cont = config["continuation"]
    if cont is not None:
        listed = cont["rows"]
        require(isinstance(listed, list) and listed and len(set(listed)) == len(listed)
                and set(listed) <= {r["run_id"] for r in rows}, "continuation rows differ")
        rulings_all = cont["rulings"] or {}
        require(isinstance(rulings_all, dict) and set(rulings_all) <= set(listed), "rulings name unlisted rows")
        if frozen is None:
            led = ledger_mod.Ledger(cont["ledger_root"], roster.PLAN_SCHEMA_UCAL, plan_sha, roster.CALIBRATION_SEGMENT,
                                    roster.CALIBRATION_ATTENTION, None)
        else:
            require(isinstance(frozen, dict) and set(frozen) == {"histories", "rulings"}
                    and set(frozen["histories"]) <= set(listed) and set(frozen["rulings"]) <= set(frozen["histories"])
                    and frozen["rulings"] == {k: v for k, v in rulings_all.items() if k in frozen["histories"] and v},
                    "the frozen continuation snapshot differs from the config")
    else:
        listed, rulings_all = [], {}
        require(frozen is None, "a first batch has no continuation snapshot")
    batch_rows = []
    for row in rows:
        rid = row["run_id"]
        if cont is None:
            batch_rows.append(row)
            attempts_k[rid] = 1
            continue
        if rid not in listed:
            continue
        row_rulings = rulings_all.get(rid)
        identity = sch.history_identity(roster.PLAN_SCHEMA_UCAL, plan_sha, roster.CALIBRATION_SEGMENT, row,
                                        roster.CALIBRATION_ATTENTION)
        if frozen is None:
            history, pending, _ = led.state(row, row_rulings)
            require(pending is None and led.launchable(row, row_rulings), "row %s is not launchable" % rid)
        else:
            history = frozen["histories"].get(rid) or sch.make_history(identity, [])
        import eng_gates_v2t as gates  # v1t
        require(gates.requeue_eligible(history, identity, row_rulings) is True,
                "row %s is not requeue-eligible in the snapshot" % rid)
        batch_rows.append(row)
        attempts_k[rid] = len(history["attempts"]) + 1
        if history["attempts"]:
            raw = canonical(history)
            cont_histories[rid] = gates.validate_history(history, identity, row_rulings)
            cover_rows[rid] = {"history_sha256": sha(canonical(cont_histories[rid]))}
            if row_rulings:
                cont_rulings[rid] = row_rulings
    require(batch_rows, "no row to launch")
    batch_ids = {row["run_id"] for row in batch_rows}  # v1t: the cap rule and the extension (design V2 section 3.4)
    seconds = config["limits"]["seconds"]
    if batch_ids & V62_ROWS:
        require(batch_ids <= V62_ROWS and config["v62"] is not None and seconds == V62_SECONDS,
                "the output_only rows of amendment v6.2 run alone, with the v6.2 pin and exactly 36,000 s")
        require(sha(_read_pinned(config["v62"], "amendment v6.2")) == sch.V62_EXCERPT_SHA256,
                "the v62 pin is not the confirmed amendment v6.2 V2 text")
    else:
        require(config["v62"] is None and seconds <= GENERAL_SECONDS_MAX,
                "a batch without the v6.2 rows uses at most 21,600 s and no v62 pin")
    extended = sorted(rid for rid in batch_ids
                      if any(sch.is_extension(v) for v in (rulings_all.get(rid) or {}).values()))
    require(set(extended) <= set(EXTENSION_ROWS), "a time-limit extension is allowed only for ucal_out_1001")
    if extended:
        verify_original_evidence(config["entries_root"], sch)

    files = {"plan/ucal_plan.json": plan_raw,
             "plan/" + roster.CALIBRATION_EXCERPT_NAME: excerpt_raw}
    closure = {k: v for k, v in stage.REVIEWED.items()}
    training_codes = {n: closure[n] for n in boundary.TRAINING_FILES}
    require(all(n in closure for n in entry.ENTRY_FILES), "an entry v2 file is outside stage v19's REVIEWED closure")
    engineering_codes = {n: closure[n] for n in entry.ENTRY_FILES}
    model_sources = {k: {"path": _rebase(v["path"], old_root, bundle), "sha256": v["sha256"]}
                     for k, v in t_request["model_sources"].items()}
    shared = {k: {"path": _rebase(v["path"], old_root, bundle), "sha256": v["sha256"]}
              for k, v in t_task["shared"].items()}
    plan_pin_a4 = {"path": _rebase(t_task["plan"]["path"], old_root, bundle), "sha256": t_task["plan"]["sha256"]}
    run_entries = []
    for row in batch_rows:
        rid, k = row["run_id"], attempts_k[row["run_id"]]
        attempt_id = "s2_k%d_%s" % (k, rid)
        output = base + "/runs/" + rid + "/training"
        request = copy.deepcopy(t_request)
        for key in DIAG_REQUEST_KEYS:
            request.pop(key, None)
        training = {key: value for key, value in request["training"].items() if key not in DIAG_TRAINING_KEYS}
        training.update({"q": row["q"], "head": row["head"], "learning_rate": row["learning_rate"],
                         "seed": row["seed"], "updates": row["updates"], "attention": row["attention"],
                         "registered_learning_rates": [roster.CALIBRATION_LR], "kind": "s6", "device": "cuda:0",
                         "resume": False, "codec_id": "codec-1"})
        request.update({"attempt_id": attempt_id, "output_dir": output, "limits": dict(config["limits"]),
                        "training": training, "training_code_sha256": training_codes,
                        "engineering_code_sha256": engineering_codes, "not_confirmatory": True,
                        "engineering_only": True, "e_run_id": rid,
                        "e_plan": {"path": plan_dir + "/ucal_plan.json", "sha256": plan_sha},
                        "q_lock": None, "joint_identity_decision": None, "recorder": dict(boundary.RECORDER_BLOCK),
                        "model_sources": model_sources,
                        "status": "LOCAL_DESIGN_VALIDATED_NOT_EXECUTION_AUTHORIZATION"})
        request_raw = canonical(request)
        auth = copy.deepcopy(t_policy["calibration_pilot"])
        for key in DIAG_POLICY_KEYS:
            auth.pop(key, None)
        auth.update({"authorized": True, "purpose": PURPOSE, "request_sha256": sha(request_raw),
                     "expires_at": config["expires_at"], "limits": dict(config["limits"]),
                     "training_tool_sha256": training_codes, "engineering_tool_sha256": engineering_codes,
                     "e_plan_sha256": plan_sha, "q_lock_sha256": None, "device": "cuda:0",
                     "gpu_startup_queries_and_run_authorized": True})
        require("edet_pair_parallel_authorized" not in auth, "calibration carries no E-det parallel authorization")
        policy = copy.deepcopy(t_policy)
        policy["calibration_pilot"] = auth
        policy_raw = canonical(policy)
        files["task/request_%s.json" % rid] = request_raw
        files["task/policy_%s.json" % rid] = policy_raw
        files["local/requests_by_sha/%s.json" % sha(request_raw)] = request_raw
        run_entries.append({"run_id": rid, "output_dir": output,
                            "request": {"path": base + "/request_%s.json" % rid, "sha256": sha(request_raw)},
                            "policy": {"path": base + "/policy_%s.json" % rid, "sha256": sha(policy_raw)}})
    continuation = None
    if cont_histories:
        record = {"schema": stage.CONTINUATION_SCHEMA, "plan_sha256": plan_sha,
                  "segment": roster.CALIBRATION_SEGMENT, "histories": cont_histories, "rulings": cont_rulings}
        record_raw = canonical(record)
        files["task/continuation.json"] = record_raw
        continuation = {"path": base + "/continuation.json", "sha256": sha(record_raw)}
        files["local/CONTINUATION_COVER.json"] = canonical({"schema": COVER_SCHEMA, "continuation_sha256":
                                                            sha(record_raw), "rows": cover_rows})
    spec = {"schema": stage.SPEC_SCHEMA, "status": "READY_FOR_SEPARATE_USER_APPROVAL", "stage": stage.STAGE,
            "purpose": PURPOSE, "not_confirmatory": True, "module_sha256": closure, "module_root": bundle,
            "runs": run_entries, "plan": plan_pin_a4, "predecessor": copy.deepcopy(t_task["predecessor"]),
            "shared": shared, "max_parallel": 1, "poll_seconds": config["poll_seconds"],
            "max_admissions": config["max_admissions"], "per_task_user_execution_authorized": True,
            "batch_output_dir": batch_dir, "continuation": continuation}
    require(spec["max_parallel"] == 1, "calibration is serial")
    files["task/task_spec.json"] = canonical(spec)
    manifest = {"schema": MANIFEST_SCHEMA, "tool_sha256": sha(Path(__file__).read_bytes()),
                "config_sha256": sha(canonical(config)), "plan_sha256": plan_sha, "entry": name,
                "attempts": {r["run_id"]: "s2_k%d_%s" % (attempts_k[r["run_id"]], r["run_id"]) for r in batch_rows},
                "files": {key: sha(value) for key, value in sorted(files.items())}}
    files["PREPARE_MANIFEST.json"] = canonical(manifest)
    return files


def write(files, out):
    out = Path(out)
    require(not out.exists(), "the output folder exists already")
    for name, raw in sorted(files.items()):
        path = out / name
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("xb") as handle:
            handle.write(raw)


def register(out, ledger_root):
    """register_plan (explicit empty history, version 0) for the six rows of a generated plan; once per plan."""
    stage, ledger_mod, sch, roster, entry, boundary, canonical = modules()
    out = Path(out)
    plan_raw = (out / "plan" / "ucal_plan.json").read_bytes()
    manifest = json.loads((out / "PREPARE_MANIFEST.json").read_bytes())
    require(manifest["files"]["plan/ucal_plan.json"] == sha(plan_raw) == manifest["plan_sha256"],
            "the plan differs from the generated manifest")
    plan = json.loads(plan_raw)
    led = ledger_mod.Ledger(ledger_root, roster.PLAN_SCHEMA_UCAL, sha(plan_raw), roster.CALIBRATION_SEGMENT,
                            roster.CALIBRATION_ATTENTION, None)
    for row in plan["rows"]:
        led.register_plan(row)
    return sha(plan_raw)


def main(argv):
    if len(argv) == 3 and argv[0] == "register":
        print(json.dumps({"registered_plan_sha256": register(argv[1], argv[2])}))
        return 0
    if len(argv) != 2:
        raise SystemExit(__doc__)
    config = json.loads(Path(argv[0]).read_bytes())
    files = build(config)
    write(files, argv[1])
    print(json.dumps({"out": argv[1], "files": len(files),
                      "manifest_sha256": sha(files["PREPARE_MANIFEST.json"])}, indent=1))
    return 0


if __name__ == "__main__":
    sys.path[:0] = [str(HERE), str(HERE.parent), str(HERE.parent.parent / "POST_20261110_FORMAL_CHAIN_V1")]
    import s2_paths_v1  # v1t: the verified closure path (the 2026-11-15 rehearsal gap)
    s2_paths_v1.setup()
    raise SystemExit(main(sys.argv[1:]))
