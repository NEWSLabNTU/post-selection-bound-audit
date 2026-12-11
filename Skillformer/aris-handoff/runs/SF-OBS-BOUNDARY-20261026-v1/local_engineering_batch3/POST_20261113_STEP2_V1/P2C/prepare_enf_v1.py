# -*- coding: utf-8 -*-
"""Deterministic generator of one E-nf action (package 2c; PACKAGE2C_ENF_DESIGN_V3.md sections 1, 2 and 6, design PASS
CODEX_REVIEW_ATTEMPT26; carry-forward P2C_DESIGN_CARRY_FORWARD_V1). Nothing it writes is edited by hand; the user
approves the generated set, compared byte for byte.

Reads (live path): the E plan and its U sources (u_approval_check_v2), the registered Q lock (q_lock_registry_v1,
verified with lock_q_grid_v3 from the ledger's Q1 histories, as prepare_step2_v2 does), attempt_ledger_v2 current
versions of every row of the locked path (Q1, Q1c, the lock's two stage-2 segments), eng_gates_v3.classify_segment per
segment, the stage-1 entries (STAGE1_SUMMARY.json: checkpoint observations, batch entry, prefix listing) and the
evidence entries (EVIDENCE_SUMMARY.json and returned/<run>/training/prefix/prefix_curve.json) under the local
ENTRIES_S2 root, the E requests of every attempt on the path (prepare_step2_v2 local/requests_by_sha), and the pinned
EVALUATE_AS_IS user records.

Eligibility (section 1 table, all twelve classes of eng_gates_v3.CLASSES; HANDLING below is checked against it):
- refuse: any pending launch; TRANSPORT_REREAD, AWAITING_EVIDENCE_READBACK, UNKNOWN_CONFIRM_FIRST, EVIDENCE_INCOMPLETE
  with its reread unused (closeout PENDING);
- record: NOT_STARTED, INFRA_RETRY_ONCE, LOW_END_AWAITING_REFERENCE, OTHER_STOP_REPORT with stop_reason
  MEMORY_LIKE_USER_RULING need the row's own EVALUATE_AS_IS record bound to its current history SHA and class. The
  reference of a LOW_END_AWAITING_REFERENCE row is itself a path row of the same segment, so its own class rule
  applies to it (it needs its record whenever its class needs one). A record discharges nothing: the ledger is only
  read, and the classes are carried unchanged into the targets file and the report;
- final: every other class (EVIDENCE_INCOMPLETE after its reread included).
Category, from the latest attempt that started training (stage-1 COMPLETE or FAILED) with settled stage-2 evidence,
never from the class:
- COMPLETE_ACCEPTED -> PRODUCT: <work>/<its stage-1 batch entry>/runs/<run>/training/checkpoint.pt, bytes and SHA
  from the stage-1 checkpoint observation (accept v17 bound it to the completion receipt);
- FAILED_ACCEPTED with a prefix curve among its accepted returned evidence -> CALIBRATION_PREFIX_ONLY:
  .../training/prefix/<curve.checkpoint.name>, name, bytes and SHA from the curve; the stage-1 prefix listing must
  name the file;
- FAILED_ACCEPTED without a prefix curve -> UNEVALUABLE_NO_CHECKPOINT;
- EVIDENCE_INCOMPLETE after its reread -> UNEVALUABLE_ERROR, reason EVIDENCE_INCOMPLETE_AFTER_REREAD (class kept);
- no attempt that started training -> UNEVALUABLE_NOT_STARTED.
The E requests must agree on data artifacts, codec, data-tool pins, E plan pin and model-source content (each model
source checked to lie in its own batch's bundle, the relocation rule of edet_report_v3); the E-nf request takes them,
with its model sources in its own bundle and SHA-only codec producer records for D0 and V0.

Writes, exclusively: task/task_spec.json (stage v21, one run "enf"), task/request_enf.json, task/policy_enf.json,
task/q_lock.json, task/targets.json (the frozen snapshot: targets, unevaluable list, per-row class, handling, history
SHA and record SHA), task/decision_<run>.json (one per record), PREPARE_MANIFEST.json.
Validation path: build(config, frozen={"targets": raw, "lock": raw}) reads neither the ledger, the registry nor the
entries; it regenerates every file from the pinned snapshot and the same local E requests and records.
usage: python -I -B prepare_enf_v1.py <config.json> <out folder (must not exist)>
"""
from __future__ import annotations

import copy
import hashlib
import json
import posixpath
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

CONFIG_SCHEMA = "skillformer_enf_prepare_config_v1"
MANIFEST_SCHEMA = "skillformer_enf_prepare_manifest_v1"
TARGETS_SCHEMA = "skillformer_enf_targets_v1"
CONFIG_KEYS = frozenset({"schema", "template", "work_root", "entry", "limits", "expires_at", "poll_seconds",
                         "max_admissions", "plan", "u_local", "ledger_root", "rulings", "entries_root", "e_requests",
                         "decisions"})
TEMPLATE_KEYS = frozenset({"request", "policy", "task"})
LIMIT_KEYS = frozenset({"seconds", "output_bytes", "gpu_memory_cap_mib"})
TARGETS_KEYS = frozenset({"schema", "e_plan_sha256", "lock_sha256", "targets", "unevaluable", "rows"})
ROW_KEYS = frozenset({"segment", "class", "handling", "history_sha256", "decision_sha256"})
ENTRY_RE = re.compile(r"a4_s2n_([0-9a-f]{8})_b([1-9][0-9]{0,2})")
BATCH_RE = re.compile(r"a4_s2e_([0-9a-f]{8})_b[1-9][0-9]{0,2}")
PLAN_DIR = "a4_s2e_plan"
RUN_ID = "enf"
DECISION_SCHEMA = "skillformer_user_decision_v1"
DECISION_MATTER = "enf_evaluate_with_outstanding"
REFUSE = ("TRANSPORT_REREAD", "AWAITING_EVIDENCE_READBACK", "UNKNOWN_CONFIRM_FIRST")
RECORD = ("NOT_STARTED", "INFRA_RETRY_ONCE", "LOW_END_AWAITING_REFERENCE")
FINAL = ("ACCEPTED_PASS", "ACCEPTED_STABILITY_FAILURE", "LOW_END_NOT_LEARNING", "LOW_END_UNEVALUABLE")
CONDITIONAL = ("EVIDENCE_INCOMPLETE", "OTHER_STOP_REPORT")  # decided by closeout / stop_reason
TIER_B_OUTSTANDING = "tier-B memory-like failure awaiting the user's ruling (OOM tier B)"
REASONS = {"UNEVALUABLE_NOT_STARTED": "no attempt that started training",
           "UNEVALUABLE_NO_CHECKPOINT": "FAILED_ACCEPTED without a prefix product in its accepted evidence",
           "UNEVALUABLE_ERROR": "EVIDENCE_INCOMPLETE_AFTER_REREAD"}
REQUEST_STATUS = "LOCAL_DESIGN_VALIDATED_NOT_EXECUTION_AUTHORIZATION"


class PrepareError(ValueError):
    """A refused input: nothing is written."""


def require(ok, message):
    if not ok:
        raise PrepareError(message)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def modules():
    """The reviewed closure (imports deferred so the module can be compiled anywhere)."""
    import a4_remote_stage_v21 as stage
    import attempt_ledger_v2 as ledger
    import e_attempt_schema_v2 as sch
    import e_roster_v2 as roster
    import eng_gates_v3 as gates
    import formal_enf_eval_v1 as enf
    import prepare_step2_v2 as prep2
    import stabilization_artifacts_v8 as art
    import step2_entries_v1 as entries
    from formal_data_boundary_v3 import canonical
    missing = set(gates.CLASSES) ^ (set(REFUSE) | set(RECORD) | set(FINAL) | set(CONDITIONAL))
    require(not missing, "the E-nf handling table does not cover eng_gates_v3.CLASSES exactly: %s" % sorted(missing))
    return {"stage": stage, "ledger": ledger, "sch": sch, "roster": roster, "gates": gates, "enf": enf,
            "prep2": prep2, "art": art, "entries": entries, "canonical": canonical}


def handling(out):
    """('refuse' | 'record' | 'final', outstanding obligations) for one classify_segment row (section 1 table)."""
    klass = out["class"]
    if klass in REFUSE:
        return "refuse", []
    if klass == "EVIDENCE_INCOMPLETE":
        return ("refuse", []) if out["closeout"] == "PENDING" else ("final", [])
    if klass in RECORD:
        return "record", [out["close_out_means"]]
    if klass == "OTHER_STOP_REPORT":
        return ("record", [TIER_B_OUTSTANDING]) if out["stop_reason"] == "MEMORY_LIKE_USER_RULING" else ("final", [])
    require(klass in FINAL, "unknown class: %r" % (klass,))
    return "final", []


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


def check_config(config):
    require(isinstance(config, dict) and set(config) == CONFIG_KEYS and config["schema"] == CONFIG_SCHEMA,
            "config keys or schema differ")
    require(isinstance(config["template"], dict) and set(config["template"]) == TEMPLATE_KEYS, "template pins differ")
    work = config["work_root"]
    require(isinstance(work, str) and work.startswith("/") and not work.endswith("/") and ".." not in work,
            "work_root must be an absolute server path")
    require(isinstance(config["entry"], str) and ENTRY_RE.fullmatch(config["entry"]) is not None,
            "entry must be a4_s2n_<plan8>_b<k>")
    limits = config["limits"]
    require(isinstance(limits, dict) and set(limits) == LIMIT_KEYS and all(type(v) is int and v > 0
            for v in limits.values()) and 256 <= limits["gpu_memory_cap_mib"] <= 32768
            and limits["seconds"] < 86400, "limits malformed")
    require(type(config["poll_seconds"]) is int and 30 <= config["poll_seconds"] <= 600
            and type(config["max_admissions"]) is int and 1 <= config["max_admissions"] <= 5,
            "scheduler controls malformed")
    require(isinstance(config["expires_at"], str) and re.fullmatch(
        r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d\+00:00", config["expires_at"]) is not None, "expires_at must be UTC +00:00")
    require(config["rulings"] is None or isinstance(config["rulings"], dict), "rulings malformed")
    require(isinstance(config["e_requests"], list) and config["e_requests"], "e_requests is a non-empty list of pins")
    require(isinstance(config["decisions"], list), "decisions is a list of pins")
    require(isinstance(config["entries_root"], str), "entries_root must be the local ENTRIES_S2 path")


def locked_path(m, lock_raw, plan):
    """{run_id: (segment, row)} of the E rows of the locked path."""
    lock = m["sch"].strict_loads(lock_raw)
    segments = m["enf"].locked_segments(lock)
    out = {}
    for segment in segments:
        require(segment in plan["segments"], "a locked segment is not in the plan: " + segment)
        for row in plan["segments"][segment]["rows"]:
            out[row["run_id"]] = (segment, row)
    return out, segments


def _batch_of(rid, entry_name, plan8):
    match = BATCH_RE.fullmatch(entry_name) if isinstance(entry_name, str) else None
    require(match is not None and match.group(1) == plan8, rid + ": the stage-1 batch entry is not an E batch of "
                                                                 "this plan")
    return entry_name


def _stage1_run(m, entries_root, rid, attempt):
    s1 = attempt["stage1"]
    summary, digest, _ = m["entries"].load_stage1(entries_root, s1["readback_entry"])
    require(digest == s1["summary_sha256"], rid + ": the stage-1 summary differs from the ledger's SHA")
    run = summary["runs"].get(rid)
    require(isinstance(run, dict) and run["attempt_id"] == attempt["attempt_id"]
            and run["request_sha256"] == attempt["request_sha256"] and run["status"] == s1["status"],
            rid + ": the stage-1 summary row differs from the ledger attempt")
    return summary, run


def category(m, entries_root, work, plan8, rid, history):
    """The section 1 category of one row: ('PRODUCT' | 'CALIBRATION_PREFIX_ONLY', checkpoint pin, attempt) or
    (unevaluable status, None, attempt or None). Raises on unsettled or inconsistent evidence."""
    art, entries, sch = m["art"], m["entries"], m["sch"]
    for attempt in reversed(history["attempts"]):
        if attempt["transport_failed"] or attempt["stage1"] is None:
            raise PrepareError(rid + ": an attempt without stage-1 evidence (unsettled)")
        status1 = attempt["stage1"]["status"]
        if status1 in sch.NEVER_STARTED:
            continue
        require(status1 in ("COMPLETE", "FAILED") and attempt["stage2"] is not None,
                rid + ": the latest started attempt has no settled stage-2 evidence")
        stage2 = attempt["stage2"]
        status2 = stage2["status"]
        if status2 == "EVIDENCE_INCOMPLETE":
            require(stage2["evidence_rereads_used"] >= sch.EVIDENCE_REREAD_LIMIT,
                    rid + ": EVIDENCE_INCOMPLETE before its reread is unsettled")
            return "UNEVALUABLE_ERROR", None, attempt
        summary, run = _stage1_run(m, entries_root, rid, attempt)
        batch = _batch_of(rid, summary["batch_entry"], plan8)
        training = posixpath.join(work, batch, "runs", rid, "training")
        if status2 == "COMPLETE_ACCEPTED":
            ckpt = run["checkpoint"]
            require(status1 == "COMPLETE" and isinstance(ckpt, dict) and ckpt["present"] is True,
                    rid + ": a COMPLETE_ACCEPTED attempt without an observed checkpoint")
            return "PRODUCT", {"path": training + "/checkpoint.pt", "sha256": ckpt["sha256"],
                               "bytes": ckpt["bytes"]}, attempt
        require(status2 == "FAILED_ACCEPTED" and status1 == "FAILED", rid + ": unexpected stage pair")
        evidence, digest, folder = entries.load_evidence(entries_root, stage2["evidence_entry"])
        require(digest == stage2["summary_sha256"] and evidence["stage1_entry"] == attempt["stage1"]["readback_entry"],
                rid + ": the evidence summary differs from the ledger attempt")
        run2 = evidence["runs"].get(rid)
        require(isinstance(run2, dict) and run2["attempt_id"] == attempt["attempt_id"]
                and run2["request_sha256"] == attempt["request_sha256"] and run2["status"] == "FAILED_ACCEPTED",
                rid + ": the evidence row differs from the ledger attempt")
        curve_sha = run2["returned"].get(art.CURVE_PATH)
        if curve_sha is None:
            return "UNEVALUABLE_NO_CHECKPOINT", None, attempt
        path = entries.returned_path(folder, rid, art.CURVE_PATH)
        entries.pinned_file(path, curve_sha, entries.RETURNED_CAP)
        curve = art.strict_json(path.read_bytes(), canonical_bytes=False)
        point = curve.get("checkpoint") if isinstance(curve, dict) else None
        require(isinstance(curve, dict) and curve.get("schema") == "skillformer_calibration_prefix_v1"
                and curve.get("status") == "CALIBRATION_PREFIX_ONLY" and isinstance(point, dict)
                and set(point) == {"name", "sha256", "bytes", "best_update"} and type(point["best_update"]) is int
                and point["best_update"] > 0 and point["name"] == "prefix_best_checkpoint_u%d.pt" % point["best_update"]
                and isinstance(point["sha256"], str) and sch.SHA_RE.fullmatch(point["sha256"]) is not None
                and type(point["bytes"]) is int and point["bytes"] > 0, rid + ": the accepted prefix curve differs")
        require(isinstance(run["prefix_names"], list) and point["name"] in run["prefix_names"],
                rid + ": the stage-1 prefix listing does not name the curve's checkpoint")
        return "CALIBRATION_PREFIX_ONLY", {"path": training + "/prefix/" + point["name"], "sha256": point["sha256"],
                                           "bytes": point["bytes"]}, attempt
    return "UNEVALUABLE_NOT_STARTED", None, None


def read_decisions(m, config, plan_sha):
    out = {}
    for item in config["decisions"]:
        raw = _read_pinned(item, "EVALUATE_AS_IS record")
        record = m["sch"].strict_loads(raw)
        require(isinstance(record, dict) and m["canonical"](record) == raw and set(record) == m["enf"].DECISION_KEYS
                and record["schema"] == DECISION_SCHEMA and record["matter"] == DECISION_MATTER
                and record["decision"] == "EVALUATE_AS_IS" and record["e_plan_sha256"] == plan_sha
                and isinstance(record["user_words_verbatim"], str) and record["user_words_verbatim"].strip()
                and isinstance(record["decided_at_utc"], str) and isinstance(record["run_id"], str),
                "an EVALUATE_AS_IS record is malformed")
        require(record["run_id"] not in out, "two EVALUATE_AS_IS records for one row")
        out[record["run_id"]] = (record, raw)
    return out


def snapshot(m, config, plan_raw, plan, plan_sha, approval):
    """The live path: (targets record, lock bytes) from the registry, the ledger and the entries."""
    prep2, gates, canonical = m["prep2"], m["gates"], m["canonical"]
    root, work = config["ledger_root"], config["work_root"]
    rulings = config["rulings"] or {}
    m2 = prep2.modules()
    lock_raw, lock_sha, _ = prep2._lock(m2, plan_raw, plan_sha, approval, root, plan, rulings, None)
    path, segments = locked_path(m, lock_raw, plan)
    require(set(rulings) <= set(path), "rulings name a run outside the locked path")
    decisions = read_decisions(m, config, plan_sha)
    targets, uneval, rows = [], [], {}
    for segment in segments:
        histories, pending = prep2._segment_histories(m2, root, plan, plan_sha, segment, rulings)
        require(not pending, "a row of %s has a pending launch: %s" % (segment, sorted(pending)))
        result = gates.classify_segment(plan_raw, plan_sha, approval, segment, histories,
                                        {k: v for k, v in rulings.items() if k in histories} or None)
        for rid in sorted(result["runs"]):
            out = result["runs"][rid]
            kind, outstanding = handling(out)
            require(kind != "refuse", "row %s is %s: unsettled evidence, E-nf refused" % (rid, out["class"]))
            hist_sha = sha(canonical(histories[rid]))
            record_sha = None
            if kind == "record":
                require(rid in decisions, "row %s is %s (%s): E-nf needs its pinned EVALUATE_AS_IS record"
                        % (rid, out["class"], outstanding[0]))
                record, raw = decisions[rid]
                require(record["history_sha256"] == hist_sha and record["class"] == out["class"],
                        "the EVALUATE_AS_IS record for %s names another history or class" % rid)
                record_sha = sha(raw)
            rows[rid] = {"segment": segment, "class": out["class"], "handling": kind, "history_sha256": hist_sha,
                         "decision_sha256": record_sha}
            cat, checkpoint, attempt = category(m, config["entries_root"], work, plan_sha[:8], rid, histories[rid])
            row = path[rid][1]
            common = {"run_id": rid, "segment": segment, "e_class": out["class"], "outstanding": outstanding,
                      "e_attempt_id": attempt["attempt_id"] if attempt else None}
            if checkpoint is None:
                uneval.append(dict(common, status=cat, reason=REASONS[cat]))
            else:
                targets.append(dict(common, category=cat, q=row["q"], head=row["head"], attention=plan["attention"],
                                    checkpoint=checkpoint, e_request_sha256=attempt["request_sha256"]))
    require(set(decisions) <= {rid for rid, row in rows.items() if row["handling"] == "record"},
            "an EVALUATE_AS_IS record names a row that needs none")
    record = {"schema": TARGETS_SCHEMA, "e_plan_sha256": plan_sha, "lock_sha256": lock_sha,
              "targets": sorted(targets, key=lambda t: t["run_id"]),
              "unevaluable": sorted(uneval, key=lambda t: t["run_id"]), "rows": dict(sorted(rows.items()))}
    return record, lock_raw


def _check_frozen(m, frozen, plan, plan_sha, config):
    require(isinstance(frozen, dict) and set(frozen) == {"targets", "lock"}, "the frozen snapshot fields differ")
    record = m["sch"].strict_loads(frozen["targets"])
    require(isinstance(record, dict) and set(record) == TARGETS_KEYS and record["schema"] == TARGETS_SCHEMA
            and record["e_plan_sha256"] == plan_sha and record["lock_sha256"] == sha(frozen["lock"])
            and m["canonical"](record) == frozen["targets"], "the frozen targets file differs")
    path, _ = locked_path(m, frozen["lock"], plan)
    rows = record["rows"]
    require(isinstance(rows, dict) and set(rows) == set(path) and all(
        isinstance(r, dict) and set(r) == ROW_KEYS and r["handling"] in ("record", "final") for r in rows.values()),
        "the frozen rows differ from the locked path")
    decisions = read_decisions(m, config, plan_sha)
    for rid, row in rows.items():
        if row["handling"] == "record":
            require(rid in decisions and sha(decisions[rid][1]) == row["decision_sha256"]
                    and decisions[rid][0]["history_sha256"] == row["history_sha256"]
                    and decisions[rid][0]["class"] == row["class"], "the frozen record binding differs: " + rid)
        else:
            require(row["decision_sha256"] is None and rid not in decisions, "a final row carries a record: " + rid)
    return record, frozen["lock"]


def e_configuration(m, config, record, plan_sha):
    """The E requests of the path, checked to agree (relocation rule); returns the shared configuration."""
    work = config["work_root"]
    wanted = {t["e_request_sha256"] for t in record["targets"]}
    requests = {}
    for item in config["e_requests"]:
        raw = _read_pinned(item, "E request")
        request = _json(raw, "E request")
        require(m["canonical"](request) == raw, "an E request is not canonical bytes")
        requests[item["sha256"]] = request
    require(wanted <= set(requests), "an evaluated attempt's E request is not among e_requests")
    shared = None
    for digest, request in sorted(requests.items()):
        require(request.get("e_plan", {}).get("sha256") == plan_sha, "an E request names another plan")
        out = request.get("output_dir")
        parts = posixpath.normpath(out).split("/") if isinstance(out, str) else []
        require(len(parts) >= 4 and parts[-1] == "training" and parts[-3] == "runs"
                and BATCH_RE.fullmatch(parts[-4] or "") is not None and parts[-4][7:15] == plan_sha[:8]
                and posixpath.dirname(posixpath.dirname(posixpath.dirname(posixpath.dirname(out)))) == work,
                "an E request's output is not <work>/a4_s2e_<plan8>_b<n>/runs/<run>/training")
        bundle = posixpath.join(work, parts[-4] + "_bundle")
        sources = request.get("model_sources")
        require(isinstance(sources, dict) and set(sources) == {"utils", "fourier", "state", "codec"}, "E model sources")
        located = {}
        for name, value in sources.items():
            base = posixpath.basename(value["path"])
            require(base and value["path"] == bundle + "/" + base,
                    "an E request's model source %s is not in its batch's bundle" % name)
            located[name] = {"file": base, "sha256": value["sha256"]}
        artifacts = request.get("data_artifacts")
        require(isinstance(artifacts, dict) and set(artifacts) == {"D0", "V0"}, "E data artifacts differ")
        content = {"data_artifacts": artifacts, "codec": request.get("codec"), "code_sha256": request.get("code_sha256"),
                   "e_plan": request.get("e_plan"), "model_sources": located}
        require(shared is None or content == shared, "the E requests disagree on data, codec, tools, plan or "
                                                     "model-source content")
        shared = content
    return shared


def build(config, frozen=None):
    """{relative name: bytes} of every generated file."""
    m = modules()
    stage, sch, roster, canonical, enf = m["stage"], m["sch"], m["roster"], m["canonical"], m["enf"]
    check_config(config)
    plan_raw = _read_pinned(config["plan"], "E plan")
    plan = sch.strict_loads(plan_raw)
    require(canonical(plan) == plan_raw and plan.get("schema") == roster.PLAN_SCHEMA_E and plan.get("branch") == "Q"
            and plan.get("attention") == "qk_rms", "not a canonical v3 Q plan with qk_rms attention")
    plan_sha = sha(plan_raw)
    match = ENTRY_RE.fullmatch(config["entry"])
    require(match.group(1) == plan_sha[:8], "entry must carry the plan's first 8 hex: " + plan_sha[:8])
    k = int(match.group(2))
    approval, _ = m["prep2"]._approval(config, plan, m["prep2"].modules())
    roster.check_plan_roster(plan, approval)
    if frozen is None:
        record, lock_raw = snapshot(m, config, plan_raw, plan, plan_sha, approval)
    else:
        record, lock_raw = _check_frozen(m, frozen, plan, plan_sha, config)
    decisions = read_decisions(m, config, plan_sha)
    shared = e_configuration(m, config, record, plan_sha)

    work, name = config["work_root"], config["entry"]
    base = work + "/" + name
    bundle, output = base + "_bundle", base + "/runs/" + RUN_ID + "/training"
    t_request = _json(_read_pinned(config["template"]["request"], "template request"), "template request")
    t_policy = _json(_read_pinned(config["template"]["policy"], "template policy"), "template policy")
    t_task = _json(_read_pinned(config["template"]["task"], "template task"), "template task")
    old_root = t_task.get("module_root")
    require(isinstance(old_root, str) and old_root.startswith("/"), "template module_root differs")
    t_auth = t_policy.get(enf.AUTH_KEY)
    require(isinstance(t_auth, dict) and t_request.get("allocation_id") == "run03"
            and t_request.get("contract_id") == enf.CONTRACT, "template request or authorization differs")
    shared_pins = {key: {"path": m["prep2"]._rebase(v["path"], old_root, bundle), "sha256": v["sha256"]}
                   for key, v in t_task["shared"].items()}
    require(set(shared_pins) == stage.SHARED_KEYS
            and t_auth.get("control_sha256") == {key: shared_pins[key]["sha256"]
                                                 for key in ("freeze", "parents", "contract")}
            and t_auth.get("preregistration_sha256") == shared_pins["preregistration"]["sha256"]
            and t_auth.get("old_assets_sha256") == shared_pins["old_assets"]["sha256"],
            "the template authorization's controls differ from the template task's shared pins")
    require(shared["code_sha256"] == t_request.get("code_sha256") == t_auth.get("tool_sha256"),
            "the E requests' data-tool pins differ from the template's")
    closure = dict(stage.REVIEWED)
    enf_codes = {n: closure[n] for n in enf.ENF_FILES}
    files = {"task/q_lock.json": lock_raw, "task/targets.json": canonical(record)}
    decision_pins = []
    for rid in sorted(decisions):
        raw = decisions[rid][1]
        files["task/decision_%s.json" % rid] = raw
        decision_pins.append({"path": base + "/decision_%s.json" % rid, "sha256": sha(raw)})
    artifacts = shared["data_artifacts"]
    request = {"contract_id": enf.CONTRACT, "allocation_id": "run03", "attempt_id": "s2n_k%d_enf" % k,
               "kind": enf.PURPOSE, "not_confirmatory": True, "engineering_only": True,
               "e_plan": copy.deepcopy(shared["e_plan"]),
               "e_plan_lock": {"path": base + "/q_lock.json", "sha256": sha(lock_raw)},
               "targets": record["targets"], "unevaluable": record["unevaluable"],
               "data_artifacts": {"V0": copy.deepcopy(artifacts["V0"])},
               "code_sha256": copy.deepcopy(shared["code_sha256"]), "enf_code_sha256": enf_codes,
               "model_sources": {n: {"path": bundle + "/" + v["file"], "sha256": v["sha256"]}
                                 for n, v in sorted(shared["model_sources"].items())},
               "codec": copy.deepcopy(shared["codec"]),
               "codec_producer_data": {role: {kind: {"sha256": artifacts[role][kind]["sha256"]}
                                              for kind in ("inputs", "targets")} for role in ("D0", "V0")},
               "outstanding_decisions": decision_pins, "limits": dict(config["limits"]), "output_dir": output,
               "device": "cuda:0", "status": REQUEST_STATUS}
    require(set(request) == enf.REQUEST_KEYS, "the generated request keys differ from formal_enf_eval_v1")
    request_raw = canonical(request)
    auth = {"authorized": True, "purpose": enf.PURPOSE, "roles": ["V0"], "request_sha256": sha(request_raw),
            "control_sha256": copy.deepcopy(t_auth["control_sha256"]),
            "preregistration_sha256": t_auth["preregistration_sha256"],
            "old_assets_sha256": t_auth["old_assets_sha256"], "expires_at": config["expires_at"],
            "limits": dict(config["limits"]), "device": "cuda:0", "gpu_startup_queries_and_run_authorized": True,
            "tool_sha256": copy.deepcopy(shared["code_sha256"]), "enf_tool_sha256": enf_codes}
    policy = copy.deepcopy(t_policy)
    policy[enf.AUTH_KEY] = auth
    policy_raw = canonical(policy)
    files["task/request_enf.json"] = request_raw
    files["task/policy_enf.json"] = policy_raw
    spec = {"schema": stage.SPEC_SCHEMA, "status": "READY_FOR_SEPARATE_USER_APPROVAL", "stage": stage.STAGE,
            "purpose": stage.PURPOSE_ENF, "not_confirmatory": True, "module_sha256": closure, "module_root": bundle,
            "runs": [{"run_id": RUN_ID, "output_dir": output,
                      "request": {"path": base + "/request_enf.json", "sha256": sha(request_raw)},
                      "policy": {"path": base + "/policy_enf.json", "sha256": sha(policy_raw)}}],
            "plan": copy.deepcopy(shared["e_plan"]), "predecessor": None, "shared": shared_pins, "max_parallel": 1,
            "poll_seconds": config["poll_seconds"], "max_admissions": config["max_admissions"],
            "per_task_user_execution_authorized": True, "batch_output_dir": base + "/batch", "continuation": None}
    require(set(spec) == stage.SPEC_KEYS, "the generated spec keys differ from stage v21")
    require(spec["plan"]["path"] == work + "/" + PLAN_DIR + "/e_plan.json", "the E plan pin is not the plan folder's")
    files["task/task_spec.json"] = canonical(spec)
    manifest = {"schema": MANIFEST_SCHEMA, "tool_sha256": sha(Path(__file__).read_bytes()),
                "config_sha256": sha(canonical(config)), "plan_sha256": plan_sha, "entry": name,
                "attempt_id": request["attempt_id"], "targets_sha256": sha(files["task/targets.json"]),
                "files": {key: sha(value) for key, value in sorted(files.items())}}
    files["PREPARE_MANIFEST.json"] = canonical(manifest)
    return files


def write(files, out):
    out = Path(out)
    require(not out.exists(), "the output folder exists already")
    for fname, raw in sorted(files.items()):
        path = out / fname
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("xb") as handle:
            handle.write(raw)


def main(argv):
    if len(argv) != 2:
        raise SystemExit(__doc__)
    config = json.loads(Path(argv[0]).read_bytes())
    files = build(config)
    write(files, argv[1])
    print(json.dumps({"out": argv[1], "files": len(files),
                      "manifest_sha256": sha(files["PREPARE_MANIFEST.json"])}, indent=1))
    return 0


if __name__ == "__main__":
    STEP2 = HERE.parent
    sys.path[:0] = [str(HERE), str(STEP2 / "P2B"), str(STEP2), str(STEP2.parent / "POST_20261110_FORMAL_CHAIN_V1")]
    import s2_paths_v1  # noqa: E402
    s2_paths_v1.setup()
    raise SystemExit(main(sys.argv[1:]))
