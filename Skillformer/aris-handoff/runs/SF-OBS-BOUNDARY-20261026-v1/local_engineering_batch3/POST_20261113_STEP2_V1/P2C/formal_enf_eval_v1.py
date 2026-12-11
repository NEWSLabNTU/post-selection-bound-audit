# -*- coding: utf-8 -*-
"""E-nf (C10) read-only V0 evaluation entry: gate, bounded worker and parent acceptance (package 2c;
PACKAGE2C_ENF_DESIGN_V3.md sections 1-3, design PASS CODEX_REVIEW_ATTEMPT26; carry-forward P2C_DESIGN_CARRY_FORWARD_V1).

- enf_gate: a V0-only authorization under the loader's existing key `calibration_pilot` with purpose
  enf_readonly_eval and roles exactly ["V0"] (the frozen loader refuses any role not listed; boundary v17's training
  common_gate requires ["D0","V0"], so this authorization never passes a training gate). It checks the request,
  controls, tools, the pinned plan and lock, every target against the locked path and the checkpoint layout, the
  unevaluable list, exact coverage of the locked path, the SHA-only codec producer records (their V0 equal to the
  loaded V0) and the outstanding-decision records.
- enf_worker (bounded child, as run v17's training worker): loads V0 with formal_data_load_v5 (role V0), builds each
  target's SceneModel (native v4, attention qk_rms), verifies the checkpoint bytes before a weights_only load and a
  strict state dict, and counts with the frozen enf_count_v1 core. The codec is loaded by the FROZEN boundary v17
  load_codec_checkpoint on a scope VIEW whose request data_artifacts are the producer's SHA-only D0/V0 records (design
  V2 B1); actual data loading uses the original V0-only request. Writes only nonfinite_v0_report.json and
  enf_provenance.json in its own output directory.
- EnfDeadline(BaseException) is raised by the predict wrapper (before each batch) and the target loop (before each
  target); the per-target handler catches only ORDINARY_ERRORS, so a deadline escapes, the child exits without a
  completion message and the action fails with no report.
- supervise_and_accept_enf: bounded_call, then the parent re-reads both files, embeds the report in completion.json
  (schema skillformer_enf_completion_v1, at most RECEIPT_CAP = remote v18 META_CAP = 64 KiB) and publishes it after a
  final budget check. Any failure writes enf_failure.json (best effort) and re-raises.
"""
from __future__ import annotations

import io
import json
import os
import pickle
import re
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

from formal_data_boundary_v5 import (CONTRACT, BoundaryError, canonical, digest, read_verified, require,
                                     validate_frozen_roles, validate_tools)

PURPOSE = "enf_readonly_eval"
AUTH_KEY = "calibration_pilot"
ENF_FILES = ("formal_enf_eval_v1.py", "enf_count_v1.py")
REQUEST_KEYS = frozenset({"contract_id", "allocation_id", "attempt_id", "kind", "not_confirmatory", "engineering_only",
                          "e_plan", "e_plan_lock", "targets", "unevaluable", "data_artifacts", "code_sha256",
                          "enf_code_sha256", "model_sources", "codec", "codec_producer_data", "outstanding_decisions",
                          "limits", "output_dir", "device", "status"})
TARGET_KEYS = frozenset({"run_id", "category", "segment", "q", "head", "attention", "checkpoint", "e_attempt_id",
                         "e_request_sha256", "e_class", "outstanding"})
UNEVAL_KEYS = frozenset({"run_id", "status", "reason", "segment", "e_class", "e_attempt_id", "outstanding"})
PREP_STATUSES = ("UNEVALUABLE_NOT_STARTED", "UNEVALUABLE_NO_CHECKPOINT", "UNEVALUABLE_ERROR")
DECISION_KEYS = frozenset({"schema", "matter", "e_plan_sha256", "run_id", "history_sha256", "class", "decision",
                           "user_words_verbatim", "decided_at_utc"})
ATTEMPT_RE = re.compile(r"s2n_k([1-9][0-9]{0,2})_enf")
SHA_RE = re.compile(r"[0-9a-f]{64}")
RECEIPT_CAP = 64 << 10  # remote v18 META_CAP (stage-1 per-run return)
REPORT_NAME, PROVENANCE_NAME, RECEIPT_NAME, FAILURE_NAME = (
    "nonfinite_v0_report.json", "enf_provenance.json", "completion.json", "enf_failure.json")
RECEIPT_SCHEMA = "skillformer_enf_completion_v1"
REPORT_SCHEMA = "skillformer_enf_report_v1"
DEVICE = "cuda:0"  # the only authorized device (enf_gate); CPU tests patch this name, declared as a test-only patch


class EnfDeadline(BaseException):
    """The action's deadline was reached: never a per-target error, never a partial report."""


def _strict(raw, label):
    try:
        value = json.loads(raw)
    except ValueError as exc:
        raise BoundaryError("%s is not JSON: %s" % (label, exc)) from exc
    require(isinstance(value, dict) and canonical(value) == bytes(raw), label + " is not a canonical JSON object")
    return value


def _pin(item, label):
    require(isinstance(item, dict) and set(item) == {"path", "sha256"} and isinstance(item["path"], str)
            and Path(item["path"]).is_absolute() and SHA_RE.fullmatch(str(item["sha256"])) is not None,
            label + " pin malformed")
    return read_verified(item["path"], item["sha256"])


def _sha_only(records, label):
    require(isinstance(records, dict) and set(records) == {"inputs", "targets"}
            and all(isinstance(v, dict) and set(v) == {"sha256"} and SHA_RE.fullmatch(str(v["sha256"]))
                    for v in records.values()), label + " is not a SHA-only {inputs, targets} record")


def locked_segments(lock):
    require(isinstance(lock, dict) and lock.get("schema") == "skillformer_q_grid_lock_v3"
            and lock.get("decision") in ("Q-a", "Q-b"), "the pinned lock is not a decided v3 lock")
    stage2 = lock.get("stage2_segments")
    require(isinstance(stage2, list) and len(stage2) == 2, "the lock's stage-2 segments differ")
    return ("Q1", "Q1c") + tuple(stage2)


def _check_path(target, plan8, work):
    item = target["checkpoint"]
    require(isinstance(item, dict) and set(item) == {"path", "sha256", "bytes"} and isinstance(item["path"], str)
            and SHA_RE.fullmatch(str(item["sha256"])) and type(item["bytes"]) is int and item["bytes"] > 0,
            target["run_id"] + ": checkpoint pin malformed")
    tail = (r"checkpoint\.pt" if target["category"] == "PRODUCT"
            else r"prefix/prefix_best_checkpoint_u[1-9][0-9]*\.pt")
    pattern = r"%s/a4_s2e_%s_b[1-9][0-9]{0,2}/runs/%s/training/%s" % (re.escape(work), plan8,
                                                                       re.escape(target["run_id"]), tail)
    require(re.fullmatch(pattern, item["path"]) is not None,
            target["run_id"] + ": the checkpoint path is not the E layout for its category")


def enf_gate(data, hashes, output):
    """Returns the E-nf scope. Refuses everything that is not an exact, V0-only E-nf request."""
    import e_roster_v2 as roster
    from formal_training_boundary_v17 import registered_constants
    roles = validate_frozen_roles(data, hashes)
    require(all(digest(data[key]) == hashes[key] for key in ("request", "preregistration", "old_assets")),
            "E-nf controls changed")
    request = _strict(data["request"], "the E-nf request")
    policy, prereg = (json.loads(data[key]) for key in ("policy", "preregistration"))
    auth = policy.get(AUTH_KEY, {})
    require(auth.get("purpose") == PURPOSE and auth.get("roles") == ["V0"], "not a V0-only E-nf authorization")
    require(auth.get("authorized") is True and auth.get("request_sha256") == hashes["request"],
            "the exact E-nf request is not approved")
    require(auth.get("control_sha256") == {key: hashes[key] for key in ("freeze", "parents", "contract")}
            and auth.get("preregistration_sha256") == hashes["preregistration"]
            and auth.get("old_assets_sha256") == hashes["old_assets"], "E-nf controls are not the approved ones")
    expiry = datetime.fromisoformat(auth.get("expires_at", ""))
    require(expiry.tzinfo is not None and datetime.now(timezone.utc) < expiry, "E-nf approval expired")
    require(set(request) == REQUEST_KEYS and request["kind"] == PURPOSE and request["contract_id"] == CONTRACT
            and prereg.get("contract_id") == CONTRACT and request["allocation_id"] == "run03"
            and request["not_confirmatory"] is True and request["engineering_only"] is True,
            "E-nf request identity differs")
    require(isinstance(request["attempt_id"], str) and ATTEMPT_RE.fullmatch(request["attempt_id"]) is not None,
            "the E-nf attempt id must be s2n_k<k>_enf")
    validate_tools(request, auth)
    codes = request["enf_code_sha256"]
    require(isinstance(codes, dict) and set(codes) == set(ENF_FILES) and codes == auth.get("enf_tool_sha256"),
            "E-nf tool authorization missing")
    here = Path(__file__).resolve().parent
    for name in ENF_FILES:
        read_verified(here / name, codes[name])
    registered_constants(prereg)
    require(request["device"] == "cuda:0" == auth.get("device") and auth.get("gpu_startup_queries_and_run_authorized")
            is True, "E-nf device or GPU authorization differs")
    artifacts = request["data_artifacts"]
    require(isinstance(artifacts, dict) and set(artifacts) == {"V0"} and set(artifacts["V0"]) == {"inputs", "targets"},
            "E-nf loads V0 inputs and targets only")
    for part in artifacts["V0"].values():
        parents = part.get("parent_logs", [])
        require(parents and len(set(parents)) == len(parents) and all(roles.get(p) == "V0" for p in parents),
                "a V0 artifact names a parent outside V0")
    output = Path(output)
    require(output.is_absolute() and str(output) == request["output_dir"] and not output.exists(),
            "unapproved or existing E-nf output path")
    limits = request["limits"]
    require(isinstance(limits, dict) and limits == auth.get("limits")
            and set(limits) == {"seconds", "output_bytes", "gpu_memory_cap_mib"}
            and type(limits["seconds"]) in (int, float) and 0 < limits["seconds"] < 86400
            and type(limits["output_bytes"]) is int and limits["output_bytes"] > 0
            and type(limits["gpu_memory_cap_mib"]) is int and 256 <= limits["gpu_memory_cap_mib"] <= 32768,
            "E-nf limits differ")
    sources = request["model_sources"]
    require(isinstance(sources, dict) and set(sources) == {"utils", "fourier", "state", "codec"}
            and all(Path(s["path"]).is_absolute() for s in sources.values()), "four explicit model sources required")
    producer = request["codec_producer_data"]
    require(isinstance(producer, dict) and set(producer) == {"D0", "V0"}, "codec producer records must name D0 and V0")
    for role in ("D0", "V0"):
        _sha_only(producer[role], "codec producer " + role)
    require({kind: producer["V0"][kind]["sha256"] for kind in ("inputs", "targets")}
            == {kind: artifacts["V0"][kind]["sha256"] for kind in ("inputs", "targets")},
            "the codec producer's V0 identity differs from the V0 evaluated here")
    plan_raw = _pin(request["e_plan"], "E plan")
    plan = json.loads(plan_raw)
    plan_sha = digest(plan_raw)
    require(plan.get("schema") == roster.PLAN_SCHEMA_E and plan.get("branch") == "Q" and plan.get("contract_id")
            == CONTRACT, "the pinned plan is not a v3 Q plan")
    index = roster.check_plan_roster(plan, {"selected_candidate": "Q", "U": plan.get("U")})
    lock_raw = _pin(request["e_plan_lock"], "Q lock")
    lock = json.loads(lock_raw)
    require(lock.get("e_plan_sha256") == plan_sha, "the lock belongs to another plan")
    segments = locked_segments(lock)
    path_rows = {rid for rid, (seg, _) in index.items() if seg in segments}
    work = str(output.parents[3])
    seen = set()
    targets, uneval = request["targets"], request["unevaluable"]
    require(isinstance(targets, list) and isinstance(uneval, list), "targets and unevaluable must be lists")
    for target in targets:
        require(isinstance(target, dict) and set(target) == TARGET_KEYS, "a target's keys differ")
        rid = target["run_id"]
        require(rid in path_rows and rid not in seen, "a target is not a locked-path row, or appears twice")
        seen.add(rid)
        segment, row = index[rid]
        require(target["segment"] == segment and target["q"] == row["q"] and target["head"] == row["head"]
                and target["attention"] == "qk_rms" and target["category"] in ("PRODUCT", "CALIBRATION_PREFIX_ONLY"),
                rid + ": the target differs from its plan row")
        require(isinstance(target["e_attempt_id"], str) and SHA_RE.fullmatch(str(target["e_request_sha256"]))
                and isinstance(target["e_class"], str) and isinstance(target["outstanding"], list),
                rid + ": target provenance fields malformed")
        _check_path(target, plan_sha[:8], work)
    for item in uneval:
        require(isinstance(item, dict) and set(item) == UNEVAL_KEYS and item["status"] in PREP_STATUSES,
                "an unevaluable entry's keys or status differ")
        rid = item["run_id"]
        require(rid in path_rows and rid not in seen and item["segment"] == index[rid][0],
                "an unevaluable entry is not a locked-path row, or appears twice")
        require(item["status"] != "UNEVALUABLE_ERROR" or item["reason"] == "EVIDENCE_INCOMPLETE_AFTER_REREAD",
                "a prepared UNEVALUABLE_ERROR must be EVIDENCE_INCOMPLETE_AFTER_REREAD")
        seen.add(rid)
    require(seen == path_rows, "targets and unevaluable entries must cover the locked path exactly")
    decisions = request["outstanding_decisions"]
    require(isinstance(decisions, list), "outstanding_decisions must be a list")
    for item in decisions:
        record = _strict(_pin(item, "outstanding decision"), "outstanding decision")
        require(set(record) == DECISION_KEYS and record["schema"] == "skillformer_user_decision_v1"
                and record["matter"] == "enf_evaluate_with_outstanding" and record["decision"] == "EVALUATE_AS_IS"
                and record["e_plan_sha256"] == plan_sha and record["run_id"] in path_rows,
                "an outstanding decision record differs")
    old = json.loads(data["old_assets"])
    deny = {row["sha256"] for row in old.get("assets", [])}
    require(deny and all(len(value) == 64 for value in deny), "old asset denylist is empty or malformed")
    return {"data": data, "hashes": hashes, "request": request, "auth": auth, "prereg": prereg, "output": str(output),
            "authorization_key": AUTH_KEY, "old_sha256": sorted(deny), "plan_sha256": plan_sha,
            "lock_sha256": digest(lock_raw)}


def codec_view(scope):
    """The scope the FROZEN load_codec_checkpoint sees: identical except request.data_artifacts, which become the
    producer's SHA-only D0/V0 records (no path: nothing in them can be loaded)."""
    request = scope["request"]
    return dict(scope, request=dict(request, data_artifacts=request["codec_producer_data"]))


# The per-target handler: design V3's list plus the other errors the unpickler raises on bytes that match their pin
# but are not a loadable checkpoint (IndexError "pop from empty list", EOFError, TypeError, AttributeError; found by
# life2c t241nf4). EnfDeadline is a BaseException and is never caught here.
ORDINARY_ERRORS = (RuntimeError, ValueError, KeyError, OSError, pickle.UnpicklingError, IndexError, EOFError,
                   TypeError, AttributeError)


def _read_checkpoint(item):
    path = Path(item["path"])
    if not path.is_file() or path.is_symlink() or path.stat().st_size != item["bytes"]:
        return None, "file missing, not regular, or of another size"
    with path.open("rb") as stream:
        raw = stream.read(item["bytes"] + 1)
    if len(raw) != item["bytes"] or digest(raw) != item["sha256"]:
        return None, "SHA-256 differs from the pin"
    return raw, None


def _count_one(target, raw, inputs, n_records, device, check, build_model):
    """One target's build and count. The model and the prediction callback are locals of this call only, so both
    are released when it returns or raises (code review round 1 B1: a callback default argument kept the previous
    model alive into the next build)."""
    import enf_count_v1 as enf
    from formal_native_model_v4 import pack_inputs
    from formal_s6_train_v8 import EVAL_BATCH
    model = build_model(target, raw)

    def predict(batch):
        check()
        return model.predict(pack_inputs(batch, device))[0]
    return enf.count_target(predict, inputs, n_records, EVAL_BATCH)


def evaluate_targets(scope, inputs, n_records, device, check, build_model):
    """The target loop (separate so tests can drive it on CPU). `build_model(target, raw)` returns a model on
    `device` with the checkpoint's state loaded strictly. Returns {run_id: count entry}.
    Lifetime (code review round 1 B1): every per-target reference (the checkpoint bytes, the model and its callback,
    held only inside _count_one, and a caught exception) is gone when the target ends, on success, on a build or count
    error and on a deadline; then gc.collect() and, on CUDA, empty_cache() run before the next target's build."""
    import gc
    import torch
    import enf_count_v1 as enf
    out = {}
    for target in scope["request"]["targets"]:
        check()
        rid = target["run_id"]
        base = {"category": target["category"], "segment": target["segment"], "e_class": target["e_class"],
                "e_attempt_id": target["e_attempt_id"], "outstanding": list(target["outstanding"]),
                "checkpoint_sha256": target["checkpoint"]["sha256"]}
        raw, problem = _read_checkpoint(target["checkpoint"])
        if raw is None:
            out[rid] = dict(base, status="UNEVALUABLE_PIN_MISMATCH", reason=problem)
            continue
        try:
            out[rid] = dict(base, **_count_one(target, raw, inputs, n_records, device, check, build_model), reason=None)
        except ORDINARY_ERRORS + (enf.CountError,) as exc:
            out[rid] = dict(base, status="UNEVALUABLE_ERROR", reason=(type(exc).__name__ + ": " + str(exc))[:400])
        finally:
            raw = None
            gc.collect()
            if device.type == "cuda":
                torch.cuda.empty_cache()
    return out


def build_report(scope, counted, n_records):
    import enf_count_v1 as enf
    request = scope["request"]
    rows = dict(counted)
    for item in request["unevaluable"]:
        rows[item["run_id"]] = {"category": None, "segment": item["segment"], "e_class": item["e_class"],
                                "e_attempt_id": item["e_attempt_id"], "outstanding": list(item["outstanding"]),
                                "checkpoint_sha256": None, "status": item["status"], "reason": item["reason"]}
    aggregate = enf.aggregate({rid: row for rid, row in rows.items()})
    evaluated = sum(bucket["evaluated"] for bucket in aggregate["categories"].values())
    return {"schema": REPORT_SCHEMA, "contract_id": CONTRACT, "attempt_id": request["attempt_id"],
            "request_sha256": scope["hashes"]["request"], "e_plan_sha256": scope["plan_sha256"],
            "lock_sha256": scope["lock_sha256"], "records": n_records,
            "v0_artifacts_sha256": {k: request["data_artifacts"]["V0"][k]["sha256"] for k in ("inputs", "targets")},
            "enf_code_sha256": request["enf_code_sha256"], "rows": dict(sorted(rows.items())), "aggregate": aggregate,
            "all_unevaluable": evaluated == 0,
            "outstanding_rows": sorted(rid for rid, row in rows.items() if row["outstanding"])}


def reserve_gpu(scope, cap, soft_deadline, check):
    """run v17's GPU admission inside the child: the post-load observation under the GPU check lock, the per-process
    memory cap and the reserve allocation (CPU tests patch this name, declared)."""
    import torch
    from formal_training_run_v17 import GPU_RESERVE_MIB, gpu_check_lock, wait_for_post_load
    with gpu_check_lock(scope.get("gpu_lock_path"), check):
        gpu = wait_for_post_load(cap, scope["gpu_evidence_dir"], soft_deadline, check)
        torch.cuda.init()
        torch.cuda.set_per_process_memory_fraction(cap / gpu["memory_total_mib"], 0)
        hold = torch.empty(GPU_RESERVE_MIB << 20, dtype=torch.uint8, device="cuda:0")
        del hold


def model_builder(scope, ns, config, device):
    """build_model(target, raw) for evaluate_targets: the codec through the FROZEN load_codec_checkpoint on the codec
    view (any head but raw_waypoint), SceneModel on `device`, a weights_only load of the verified bytes, strict state."""
    import torch
    from formal_native_model_v4 import SceneModel
    from formal_training_boundary_v17 import load_codec_checkpoint
    request = scope["request"]

    def build_model(target, raw):
        codec = None
        if target["head"] != "raw_waypoint":
            codec = load_codec_checkpoint(codec_view(scope), ns["TrajectoryVAE"](), request["codec"])
        model = SceneModel(ns, config, target["q"], target["head"], codec, attention=target["attention"]).to(device)
        state = torch.load(io.BytesIO(raw), map_location=device, weights_only=True)
        model.load_state_dict(state, strict=True)
        model.eval()
        return model
    return build_model


def enf_worker(scope, deadline):
    """Bounded child: V0 only, read-only checkpoints, writes the report and provenance in its output directory."""
    from formal_training_boundary_v17 import check_budget
    from formal_training_run_v17 import reserve_ok, soft_limits
    reserve_ok(deadline, scope["auth"]["expires_at"])
    os.environ["OMP_NUM_THREADS"] = "1"
    os.environ["MKL_NUM_THREADS"] = "1"
    import torch
    from formal_data_load_v5 import InputSequence, load_targets
    from formal_native_model_v2 import native_types
    from formal_prefix_artifacts_v3 import _atomic_write as publish
    torch.set_num_threads(1)
    torch.set_float32_matmul_precision("highest")
    torch.backends.cuda.matmul.allow_tf32 = False
    soft_deadline, soft_expiry = soft_limits(deadline, scope["auth"]["expires_at"])
    soft_expiry_at = datetime.fromisoformat(soft_expiry)

    def check():
        if time.monotonic() >= soft_deadline or datetime.now(timezone.utc) >= soft_expiry_at:
            raise EnfDeadline("E-nf deadline reached")
    check()
    request = scope["request"]
    cap = request["limits"]["gpu_memory_cap_mib"]
    startup = scope.get("gpu_startup_observation")
    require(isinstance(startup, dict) and startup.get("decision") == "PASS" and startup.get("cap_mib") == cap,
            "the worker needs the stage's PASS startup GPU observation")
    kwargs = dict(role="V0", authorization_key=AUTH_KEY)
    inputs = InputSequence(scope["data"], scope["hashes"], **kwargs)
    n_records = len(inputs)
    require(n_records > 0, "V0 has no records")
    load_targets(scope["data"], scope["hashes"], inputs=inputs, **kwargs)  # the loader's pairing check only
    ns, config = native_types(request["model_sources"])
    check()
    reserve_gpu(scope, cap, soft_deadline, check)
    device = torch.device(DEVICE)
    output = Path(scope["output"])
    output.mkdir(parents=False, exist_ok=False)
    counted = evaluate_targets(scope, inputs, n_records, device, check, model_builder(scope, ns, config, device))
    check()
    report = build_report(scope, counted, n_records)
    report_raw = canonical(dict(report, device=str(device), torch_version=torch.__version__))
    provenance_raw = canonical({"schema": "skillformer_enf_provenance_v1", "attempt_id": request["attempt_id"],
                                "request_sha256": scope["hashes"]["request"],
                                "preregistration_sha256": scope["hashes"]["preregistration"],
                                "input_control_sha256": {k: scope["hashes"][k] for k in sorted(scope["hashes"])},
                                "report_sha256": digest(report_raw)})
    require(len(report_raw) + len(provenance_raw) + RECEIPT_CAP <= request["limits"]["output_bytes"],
            "E-nf outputs exceed the output budget")
    check_budget(deadline, scope["auth"]["expires_at"])
    publish(output / REPORT_NAME, report_raw)
    publish(output / PROVENANCE_NAME, provenance_raw)
    return {"status": "CANDIDATE_WRITTEN", "report_sha256": digest(report_raw),
            "provenance_sha256": digest(provenance_raw)}


def receipt_bytes(scope, report_raw, provenance_sha256):
    return canonical({"schema": RECEIPT_SCHEMA, "contract_id": CONTRACT, "status": "ACCEPTED_BY_PARENT_SUPERVISOR",
                      "parent_supervision": "SUCCESS", "child_exit_code": 0,
                      "attempt_id": scope["request"]["attempt_id"], "request_sha256": scope["hashes"]["request"],
                      "report_sha256": digest(report_raw), "provenance_sha256": provenance_sha256,
                      "report": json.loads(report_raw)})


def _write_failure(scope, exc):
    try:
        output = Path(scope["output"])
        if not output.is_dir():
            return
        raw = canonical({"schema": "skillformer_enf_failure_v1", "attempt_id": scope["request"]["attempt_id"],
                         "failure_class": "OTHER", "type": type(exc).__name__, "error": str(exc)[:1000]})
        with (output / FAILURE_NAME).open("xb") as stream:
            stream.write(raw)
    except BaseException as record_error:  # never masks the original failure
        print("E-nf failure record could not be written: %s" % str(record_error)[:300])


def supervise_and_accept_enf(scope, deadline):
    """bounded_call(enf_worker), then parent acceptance and the receipt (the report embedded)."""
    from formal_data_supervisor_v3 import bounded_call
    from formal_training_boundary_v17 import check_budget
    try:
        candidate = bounded_call(enf_worker, (scope, deadline), deadline)
        require(isinstance(candidate, dict) and candidate.get("status") == "CANDIDATE_WRITTEN",
                "the E-nf child did not produce a candidate")
        output = Path(scope["output"])
        report_raw = (output / REPORT_NAME).read_bytes()
        provenance_raw = (output / PROVENANCE_NAME).read_bytes()
        require(digest(report_raw) == candidate["report_sha256"]
                and digest(provenance_raw) == candidate["provenance_sha256"],
                "the E-nf outputs differ from the child's candidate")
        encoded = receipt_bytes(scope, report_raw, candidate["provenance_sha256"])
        require(len(encoded) <= RECEIPT_CAP, "the E-nf receipt exceeds the 64 KiB stage-1 cap")
        pending, final = output / ".completion.pending", output / RECEIPT_NAME
        require(not pending.exists() and not final.exists(), "the E-nf receipt already exists")
        check_budget(deadline, scope["auth"]["expires_at"])
        with pending.open("xb") as stream:
            stream.write(encoded)
        check_budget(deadline, scope["auth"]["expires_at"])
        pending.rename(final)
        return {"status": "COMPLETE", "completion_sha256": digest(encoded), "report_sha256": digest(report_raw)}
    except BaseException as exc:
        _write_failure(scope, exc)
        raise


def main(argv=None):
    """No standalone route: E-nf executes only through stage v21 run-one."""
    print("formal_enf_eval_v1 executes only through a4_remote_stage_v21 run-one")
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
