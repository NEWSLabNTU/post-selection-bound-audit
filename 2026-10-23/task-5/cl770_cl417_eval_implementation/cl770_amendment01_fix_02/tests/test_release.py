"""P1/P2/P3/P9/P10/P11 synthetic acceptance through the saved local entry."""

import argparse
from contextlib import redirect_stderr, redirect_stdout
from copy import deepcopy
from datetime import datetime, timezone
from io import StringIO
import itertools
import json
from pathlib import Path
import sys

import numpy as np


ROOT = Path(__file__).resolve().parents[1]
T5 = ROOT.parents[1]
sys.path.insert(0, str(ROOT))
from amendment01 import evidence, publication, release, reporting, second_pair, trigger, trigger_oracle
from amendment01.common import IntegrityError, digest, load, object_digest, write_once
from amendment01.sources import baseline


CHECKS = 0
SERIAL = 0
WORK = None


def check(label, observed, expected):
    global CHECKS
    if observed != expected:
        raise AssertionError(f"{label}: observed={observed!r}, expected={expected!r}")
    CHECKS += 1
    print("CHECK", json.dumps({"label": label, "observed": observed, "expected": expected},
                             sort_keys=True, default=lambda value: sorted(value) if isinstance(value, set) else repr(value)))


def rejects(label, call):
    try:
        call()
    except (ValueError, KeyError, FileExistsError):
        check(label, "rejected", "rejected")
    else:
        raise AssertionError(f"{label}: accepted")


def new_case(name):
    global SERIAL
    SERIAL += 1
    path = WORK / f"{SERIAL:04d}_{name}"
    path.mkdir()
    return path


def band(low=-1.0, high=1.0, point=0.0):
    return dict(usable=True, point=point, lower=float(low), upper=float(high), reason=None, discarded=0)


def no_band(reason="observed_se_zero"):
    return dict(usable=False, point=0.0, lower=None, upper=None, reason=reason, discarded=0)


def fixture_values():
    authority, roster, identities = {}, {}, {}
    models = [{}, {}, {}, {}]
    for block, count in (("X", 8), ("Y", 7), ("other", 5)):
        for i in range(count):
            day = f"2026.01.{i + 1:02d}_veh-{block}{i % 2}"
            roster[day] = block
            identities[day] = dict(vehicle=f"{block}{i % 2}", date=f"2026.01.{i + 1:02d}")
            for rec in range(2):
                for window in range(rec + 1):
                    wid = f"{day}|recording{rec}|{window}"
                    authority[wid] = dict(recording=f"{day}_r{rec}", vehicle_day=day, block=block)
                    for system, rows in enumerate(models):
                        positive = block == ("X" if system % 2 == 0 else "Y")
                        error = 20.0 + (2 + i * 0.15 + rec * 0.1) * positive + (system // 2) * 0.01
                        rows[wid] = dict(recording=authority[wid]["recording"], vehicle_day=day,
                                         J=error, H=error / 3, Hdel=error / 7)
    return authority, roster, identities, models


def candidates(seed=20261007):
    return {arm: dict(arm=arm, seed=seed, epoch=100, native_run_id=f"synthetic_{arm}_{seed}",
                     checkpoint_sha256=object_digest([arm, seed, "last"]), cut_sha256=object_digest(["cut", arm]),
                     recipe_sha256=object_digest("frozen_recipe"), expected_windows=60)
            for arm in evidence.ARMS}


def file_ref(root, relative, value, binary=False):
    path = root / relative
    if binary:
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("xb") as out:
            out.write(value)
        sha = digest(path)
    else:
        sha = write_once(path, value)
    return {"path": relative, "sha256": sha}


def arm_chain(root, arm, candidate, implementation, inputs, per_window=None):
    pins, refs = {}, {}
    previous = None
    expected = candidate["expected_windows"]
    for stage in evidence.STAGES:
        folder = f"{arm}/{stage}"
        timestamp = datetime.now(timezone.utc).isoformat()
        assets = {"raw_process": file_ref(root, folder + "/process.json",
                   {"rc": 0, "producer": "generated_synthetic", "candidate": candidate,
                    "implementation_sha256": implementation, "inputs_sha256": inputs,
                    "purpose": evidence.PURPOSES[stage], "started_at": timestamp, "ended_at": timestamp})}
        record = {"schema": "cl417-arm-receipt-v1", "stage": stage, "purpose": evidence.PURPOSES[stage],
                  "status": "pass", "candidate": candidate, "implementation_sha256": implementation,
                  "inputs_sha256": inputs, "numpy": np.__version__, "arithmetic": evidence.ARITHMETIC,
                  "previous_sha256": previous, "created_at": datetime.now(timezone.utc).isoformat()}
        if stage == "identity":
            record.update(epoch=100, label_free_checks="pass")
            assets["identity_acceptance"] = file_ref(root, folder + "/identity.json",
                {"candidate": candidate, "epoch": 100,
                 "checks": {key: "pass" for key in ("T1", "T2", "T3", "T4", "T5", "permutation", "batch_flip")}})
        elif stage == "f3":
            result = {"minimum_usability_gate": {"passed": True,
                      "comparisons": {key: {"computable": True, "mean_mm": -2.0, "upper_mm": -1.0}
                                      for key in ("top1_vs_cv", "minade6_vs_k6")}}}
            record["support"] = "development_matched"
            assets["f3_result"] = file_ref(root, folder + "/f3.json", result)
        elif stage == "score":
            assets["score_summary"] = file_ref(root, folder + "/SUMMARY.json", {"windows": expected, "scorable": expected})
            assets["score_actions"] = file_ref(root, folder + "/actions.csv", b"window_id,J\ngenerated,0\n", True)
            assets["score_windows"] = file_ref(root, folder + "/windows.csv", b"window_id,J\ngenerated,0\n", True)
        elif stage == "t6":
            assets["t6_result"] = file_ref(root, folder + "/t6.json", {"pass": True, "checked_windows": expected, "max_residual_mm": 0.0})
        elif stage == "reconcile":
            values = {"status": "pass", "windows": expected, "structural_zeros_checked": True,
                      "keys_and_order_checked": True,
                      "comparison": {q: {"equal_count": expected, "max_abs_diff_mm": 0.0} for q in ("J", "H", "Hdel")}}
            assets["reconciliation"] = file_ref(root, folder + "/reconcile.json", values)
            assets["per_window"] = file_ref(root, folder + "/per_window.json", {} if per_window is None else per_window)
        elif stage == "seal":
            assets["sealed_payload"] = file_ref(root, folder + "/payload.json", {"stages": refs})
            assets["seal_record"] = file_ref(root, folder + "/seal.json", {"state": "sealed", "payload_sha256": assets["sealed_payload"]["sha256"]})
            record.update(sealed_payload_sha256=assets["sealed_payload"]["sha256"], gate_receipts=dict(refs))
        record["artifacts"] = assets
        ref = file_ref(root, folder + "/receipt.json", record)
        pins[stage] = ref
        refs[stage] = ref["sha256"]
        previous = ref["sha256"]
    return pins


def fixture_chain(name, intervals=None, *, cli=False):
    root = new_case(name)
    spec = candidates()
    impl_files = {path.name: digest(path) for path in (ROOT / "amendment01").glob("*.py")}
    impl = object_digest(impl_files)
    authority, roster, identities, systems = fixture_values()
    inputs = {key: file_ref(root, key + ".json", value) for key, value in
              (("authority", authority), ("roster", roster), ("identity_fields", identities))}
    inputs_hash = object_digest({key: item["sha256"] for key, item in sorted(inputs.items())})
    for c in spec.values():
        c["expected_windows"] = len(authority)
    pins = {arm: arm_chain(root, arm, spec[arm], impl, inputs_hash, systems[i])
            for i, arm in enumerate(evidence.ARMS)}
    value = {q: band() for q in trigger.METRICS} if intervals is None else intervals
    interval = file_ref(root, "intervals.json", value)
    request = dict(root=str(root.resolve()), candidates=spec, pins=pins,
                   implementation_sha256=impl, inputs_sha256=inputs_hash, intervals_pin=interval)
    if cli:
        registration = file_ref(root, "registration.json", {
            "profile": dict(amendment_sha256=release.AMENDMENT, confirmation_sha256=release.CONFIRMATION,
                            dispatch_sha256=release.DISPATCH, s3=True), "candidates": spec, "mode": "synthetic"})
        request = dict(root=str(root.resolve()), registration=registration, pins=pins,
                       implementation_files=impl_files, data=inputs, workspace=str(T5))
    return root, spec, pins, impl, inputs_hash, interval, request


def trigger_checks():
    styles = [band(), band(1, 2, 1.5), band(-2, -1, -1.5), band(0, 1, 0.5), no_band()]
    for selected in itertools.product(styles, repeat=3):
        intervals = dict(zip(trigger.METRICS, selected))
        for state in ("integrity_stop", "pending", "ready"):
            expected = trigger_oracle.expected(intervals, damaged=state == "integrity_stop", complete=state != "pending")
            actual = trigger.decide(intervals, state)
            check(f"M3_{CHECKS}", (actual["state"], actual["append"]), expected)
    for width in (np.nextafter(trigger.DELTA_MM, -np.inf), trigger.DELTA_MM, np.nextafter(trigger.DELTA_MM, np.inf)):
        intervals = dict(J=band(-width, width), H=no_band(), Hdel=no_band())
        check("M3_unrounded_delta", trigger.decide(intervals, "ready")["append"], bool(width > trigger.DELTA_MM))
    for reason in trigger.NO_BAND_REASONS:
        check("J_no_band_aux_cannot_trigger", trigger.decide(dict(J=no_band(reason), H=band(1, 2), Hdel=no_band()), "ready")["append"], False)
    check("unavailable_aux_not_zero", trigger.decide(dict(J=band(), H=no_band(), Hdel=band()), "ready")["auxiliary_availability"]["H"],
          {"usable": False, "reason": "observed_se_zero"})
    for field in ("point", "lower", "upper"):
        intervals = dict(J=band(), H=band(), Hdel=band())
        intervals["H"][field] = float("nan")
        check("nonfinite_is_integrity", trigger.decide(intervals, "ready")["state"], "integrity_stop")


def receipt_checks():
    root, spec, pins, impl, inputs, interval, _ = fixture_chain("evidence")
    check("actual_two_chains", evidence.verify_pair(root, spec, pins, impl, inputs).state, "ready")
    for changed in ({}, {"M_X": pins["M_X"]}):
        check("empty_or_missing_arm_pending", evidence.verify_pair(root, spec, changed, impl, inputs).state, "pending")
    for arm, stage in itertools.product(evidence.ARMS, evidence.STAGES):
        missing = deepcopy(pins)
        del missing[arm][stage]
        check("each_receipt_required", evidence.verify_pair(root, spec, missing, impl, inputs).state, "pending")
    swapped = {"M_X": pins["M_Y"], "M_Y": pins["M_X"]}
    check("cross_arm_receipts_refused", evidence.verify_pair(root, spec, swapped, impl, inputs).state, "integrity_stop")
    wrong = deepcopy(pins)
    wrong["M_X"]["score"]["sha256"] = "0" * 64
    check("receipt_digest_refused", evidence.verify_pair(root, spec, wrong, impl, inputs).state, "integrity_stop")
    for key, value in (("purpose", "unrelated"), ("numpy", "unregistered"), ("previous_sha256", "0" * 64),
                       ("created_at", "missing offset"), ("arithmetic", {})):
        clone, s, p, im, ins, _, _ = fixture_chain("wrong_receipt_" + key)
        original = load(clone / p["M_X"]["t6"]["path"])
        original[key] = value
        changed = file_ref(clone, "changed_receipt.json", original)
        p["M_X"]["t6"] = changed
        check("receipt_field_" + key, evidence.verify_pair(clone, s, p, im, ins).state, "integrity_stop")
    broken, s, p, im, ins, _, _ = fixture_chain("artifact")
    f3 = load(broken / p["M_X"]["f3"]["path"])
    result_path = broken / f3["artifacts"]["f3_result"]["path"]
    result_path.write_text('{"passed":true}', encoding="utf-8")
    check("artifact_content_refused", evidence.verify_pair(broken, s, p, im, ins).state, "integrity_stop")
    bad_seal, s, p, im, ins, _, _ = fixture_chain("seal")
    seal = load(bad_seal / p["M_X"]["seal"]["path"])
    artifact_path = bad_seal / seal["artifacts"]["sealed_payload"]["path"]
    artifact_path.write_text("changed payload", encoding="utf-8")
    check("seal_payload_refused", evidence.verify_pair(bad_seal, s, p, im, ins).state, "integrity_stop")


def publish_case(label, intervals, *, damage=False, fail_seal=False):
    root, spec, pins, impl, inputs, interval, _ = fixture_chain(label, intervals)
    if damage:
        pins["M_Y"]["f3"]["sha256"] = "0" * 64
    def sealer(path, record):
        if fail_seal:
            raise OSError("synthetic failure with secret=3.7 and scientific mean=9")
        return write_once(path, record)
    public_out, public_err = StringIO(), StringIO()
    with redirect_stdout(public_out), redirect_stderr(public_err):
        published = publication.evaluate(root, spec, pins, impl, inputs, interval, sealer)
    check("science_stdout_private", public_out.getvalue(), "")
    check("science_stderr_private", public_err.getvalue(), "")
    return root, published


def publication_checks():
    wide = dict(J=band(-10, 10), H=band(), Hdel=no_band())
    s3 = dict(J=band(), H=band(1, 2), Hdel=no_band())
    root, first = publish_case("wide", wide)
    _, second = publish_case("s3", s3)
    check("two_append_reasons_identical_public", first, second)
    check("decision_only_one_bit", first, {"append": True})
    _, no = publish_case("no_append", dict(J=band(), H=no_band(), Hdel=band()))
    check("not_append_is_real_bit", no, {"append": False})
    _, bad = publish_case("bad_gate", s3, damage=True)
    check("gate_failure_never_publish", bad, {"status": "integrity_stop"})
    _, fail = publish_case("seal_fail", s3, fail_seal=True)
    check("seal_failure_never_publish", fail, {"status": "integrity_stop"})
    decision = root / "trigger_control/decision.json"
    seal = root / "trigger_control/seal.json"
    stamp = load(decision)
    check("trigger_receipt_has_no_endpoints", bool({"point", "lower", "upper"} & stamp.keys()), False)
    rejects("forged_decision_pin", lambda: publication.publish(root, {"path": str(decision.relative_to(root)), "sha256": "0" * 64},
                                                             {"path": str(seal.relative_to(root)), "sha256": digest(seal)},
                                                             stamp["binding_sha256"]))
    child = new_case("child")
    script = child / "leaking_child.py"
    script.write_text('import sys\nprint("mean=123.456")\nraise ValueError("upper=987.65")\n', encoding="utf-8")
    saved = StringIO()
    with redirect_stdout(saved), redirect_stderr(saved):
        state = publication.run_restricted_child(child / "captured", (sys.executable, str(script)))
    check("exception_path_status", state, {"status": "fail"})
    check("exception_output_stays_private", saved.getvalue(), "")
    check("scientific_stdout_preserved", "mean=123.456" in (child / "captured/stdout.txt").read_text(), True)
    check("scientific_traceback_preserved", "upper=987.65" in (child / "captured/stderr.txt").read_text(), True)


def scheduling_checks():
    first, second = candidates(), candidates(20261008)
    check("second_fixed_plan", second_pair.validate_plan(first, second, candidate_plan_sha256="a" * 64)["state"], "bound")
    for field, change in (("seed", 20261009), ("epoch", 99), ("cut_sha256", "f" * 64), ("recipe_sha256", "f" * 64)):
        altered = deepcopy(second)
        altered["M_X"][field] = change
        rejects("second_candidate_" + field, lambda: second_pair.validate_plan(first, altered, candidate_plan_sha256="a" * 64))
    check("empty_gpu_but_main_queued", second_pair.scheduling_state(signed=True, walk_approved=True, idle_gpu=True,
          main_queue_empty=False, triggered=False), "wait_for_valid_trigger")
    check("early_only_after_all_conditions", second_pair.scheduling_state(signed=True, walk_approved=True, idle_gpu=True,
          main_queue_empty=True, triggered=False), "early_training_permitted")
    check("signature_required", second_pair.scheduling_state(signed=False, walk_approved=True, idle_gpu=True,
          main_queue_empty=True, triggered=False), "awaiting_approval")
    check("no_trigger_no_second_evaluation", second_pair.activate({"append": False}, trigger_verified=True, plan_verified=True),
          "second_pair_unused")
    rejects("forged_activation", lambda: second_pair.activate({"append": True}, trigger_verified=False, plan_verified=True))
    rejects("acceptance_order", lambda: second_pair.acceptance_next(["identity", "score"]))
    check("unknown_access_preserved", second_pair.incident(identity_known=True, access_known=False, recovery_authorized=True,
          run_matches=True, checkpoint_matches=True), {"state": "preserve_and_report", "new_candidate": False})
    check("recovery_needs_prior_authority", second_pair.incident(identity_known=True, access_known=True, recovery_authorized=False,
          run_matches=True, checkpoint_matches=True), {"state": "established_unavailable", "new_candidate": False})
    check("same_run_resume", second_pair.incident(identity_known=True, access_known=True, recovery_authorized=True,
          run_matches=True, checkpoint_matches=True), {"state": "resume_same_bound_run", "new_candidate": False})


def reporting_checks():
    authority, roster, identities, systems = fixture_values()
    d5, reports = baseline(T5)
    all_days = set(roster)
    record = reporting.report(systems, authority, roster, identities, d5, reports, known_city_days=all_days,
                              exclusion_hits={"tight": set(), "wide": set()}, official_systems=systems[:3],
                              appended=True, second_state="available")
    check("all_three_metrics_reported", set(record["metrics"]), {"J", "H", "Hdel"})
    for metric, rows in record["metrics"].items():
        check("all_four_supports", set(rows["supports"]), {"first_original", "first_common", "second_common", "pooled"})
        for key in ("sensitivity", "exclusion", "placebo"):
            check("descriptive_rows_have_no_direction", rows[key]["direction_qualified"], False)
        check("all_three_placebo_pairs", len(rows["placebo"]["values"]["pairs"]), 3)
        check("both_exclusions", set(rows["exclusion"]["values"]), {"tight", "wide"})
    rejects("cannot_hide_placebo", lambda: reporting.report(systems, authority, roster, identities, d5, reports,
            known_city_days=all_days, exclusion_hits={"tight": set(), "wide": set()}, official_systems=systems[:2],
            appended=True, second_state="available"))
    write_once(WORK / "REGISTERED_SYNTHETIC_REPORT.json", record)


def normal_entry():
    root, _, _, _, _, _, request = fixture_chain("normal_entry", cli=True)
    path = root / "request.json"
    expected = write_once(path, request)
    saved = StringIO()
    with redirect_stdout(saved), redirect_stderr(saved):
        result = release.run_request(path, expected)
    check("normal_entry_stdout_private", saved.getvalue(), "")
    check("normal_entry_valid_bit", result, {"append": True})
    unsafe_root, _, _, _, _, _, unsafe_request = fixture_chain("live_privacy_refusal", cli=True)
    unsafe_root.chmod(0o755)
    reg = load(unsafe_root / unsafe_request["registration"]["path"])
    reg["mode"] = "live"
    unsafe_request["registration"] = file_ref(unsafe_root, "live_registration.json", reg)
    bad_file = unsafe_root / "live_request.json"
    bad_sha = write_once(bad_file, unsafe_request)
    check("live_privacy_must_be_measured", release.run_request(bad_file, bad_sha), {"status": "integrity_stop"})
    child = new_case("entry_cli")
    from amendment01.publication import run_restricted_child
    # A different synthetic invocation tests the exact public executable and its generic failure path.
    bad_request = file_ref(child, "bad_request.json", {"root": str(child)})
    command = (sys.executable, "-B", "-c",
               'import runpy,sys;sys.path.insert(0,sys.argv.pop(1));runpy.run_module("amendment01.release",run_name="__main__")',
               str(ROOT), str(child / bad_request["path"]), "--expect-request-sha", bad_request["sha256"])
    status = run_restricted_child(child / "capture", command)
    check("normal_cli_failed_request_state", status, {"status": "fail"})
    line = (child / "capture/stdout.txt").read_text().strip()
    check("normal_cli_failed_request_only_status", json.loads(line), {"status": "integrity_stop"})


def coordinator_checks():
    import importlib.util
    from amendment01 import coordinator
    from amendment01.same_arm import Runtime, ArmIdentity, AccessLedger

    fixture_path = ROOT / "tests/test_same_arm_v2.py"
    spec = importlib.util.spec_from_file_location("cl770_synthetic_only_fixture", fixture_path)
    fixtures = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(fixtures)
    runtime = Runtime.from_sources(T5)
    case = new_case("coordinator")
    identity = ArmIdentity("M_X", 20261007, "local_coordinator", "c" * 64)
    ledger, cache, features, metadata, targets = fixtures.fixture(runtime, case / "new_arm_fixture", identity)
    prior = ROOT / "records/same_arm_02/M_X_score"
    original_fixture = ROOT / "records/same_arm_02/M_X_fixture"
    prior_metadata = {}
    for line in (original_fixture / "cache/WINDOWS.jsonl").read_text().splitlines():
        row = json.loads(line)
        item = load(original_fixture / "cache" / row["meta_file"])
        prior_metadata[item["window_id"]] = item
    entries = []
    for seed in (20261006, 20261007, 20261008):
        arrays, info = runtime.converter.build_slice(seed, str(prior / "score/actions.csv"),
            str(prior / "score/windows.csv"), str(prior / "store.npz"), str(original_fixture / "cache"),
            str(original_fixture / "features"))
        destination = case / f"historical_{seed}"
        runtime.converter.write_slice(str(destination), seed, "synthetic", arrays, {}, str(original_fixture / "features"), info)
        entry = dict(system=seed, actions=prior / "score/actions.csv", windows=prior / "score/windows.csv",
                     slice=destination, features=original_fixture / "features", metadata=prior_metadata)
        paths = {"windows": entry["windows"], "actions": entry["actions"], "slice_header": destination / "HEADER.json",
                 "features": entry["features"] / "MANIFEST.json"}
        entry["expected_sources"] = {key: digest(path) for key, path in paths.items()}
        entries.append(entry)
    audit = coordinator.audit_historical(runtime, entries, case / "B3.json")
    check("B3_all_three_before_new_reads", audit.systems, (20261006, 20261007, 20261008))
    registry = AccessLedger(case / "independent_access_registry")
    count = dict(reads=0, closes=0, factories=0)
    def factory():
        count["factories"] += 1
        return fixtures.TrackedTruth(targets, count)
    options = dict(synthetic_scorer=fixtures.SyntheticScorer(), synthetic_scorer_identity=digest(fixture_path))
    rejects("missing_B3_prevents_truth", lambda: coordinator.score_after_audit(runtime, identity, registry, "e" * 64,
             None, None, ledger, cache, "synthetic-provider", factory, case / "must_not_score", **options))
    check("B3_failure_consumes_no_new_read", count["factories"], 0)
    changed = deepcopy(entries)
    changed[0]["expected_sources"]["actions"] = "0" * 64
    rejects("wrong_B3_pin_prevents_new_access", lambda: coordinator.audit_historical(runtime, changed, case / "wrong_B3.json"))
    check("B3_wrong_pin_no_claim", len(list(registry.root.iterdir())), 0)
    require_candidate = dict(candidates()["M_X"], native_run_id=identity.native_run_id,
                             checkpoint_sha256=identity.checkpoint_sha256, expected_windows=5,
                             access_registry=str(registry.root))
    impl, inputs = object_digest("synthetic_coordinator"), object_digest("synthetic_coordinator_inputs")
    pins = arm_chain(case, "M_X", require_candidate, impl, inputs)
    f3 = coordinator.approve_f3(case, pins, require_candidate, impl, inputs)
    other_registry = AccessLedger(case / "different_access_registry")
    rejects("changed_registry_cannot_refund", lambda: coordinator.score_after_audit(runtime, identity, other_registry,
             "e" * 64, audit, f3, ledger, cache, "synthetic-provider", factory, case / "no_other_score", **options))
    later_identity = ArmIdentity("M_X", 20261008, "local_second", "d" * 64)
    later_candidate = dict(require_candidate, seed=20261008, native_run_id=later_identity.native_run_id,
                           checkpoint_sha256=later_identity.checkpoint_sha256)
    rejects("second_F3_requires_valid_trigger", lambda: coordinator.run_f3_after_audit(later_identity, registry,
             "f" * 64, audit, later_candidate, lambda: {"passed": True}, case / "must_not_read_second.json"))
    check("second_F3_rejection_did_not_consume", len(list(registry.root.iterdir())), 0)
    trigger_root, trigger_public = publish_case("second_activation_source",
                                               dict(J=band(-10, 10), H=no_band(), Hdel=no_band()))
    trigger_record = load(trigger_root / "trigger_control/decision.json")
    first_plan = candidates()
    second_plan = candidates(20261008)
    first_plan["M_X"] = require_candidate
    second_plan["M_X"] = later_candidate
    plan_path = case / "bound_second_plan.json"
    plan_sha = write_once(plan_path, {"first": first_plan, "second": second_plan})
    activation = second_pair.SecondPairActivation(trigger_root,
        {"path": "trigger_control/decision.json", "sha256": digest(trigger_root / "trigger_control/decision.json")},
        {"path": "trigger_control/seal.json", "sha256": digest(trigger_root / "trigger_control/seal.json")},
        trigger_record["binding_sha256"], plan_path, plan_sha)
    check("second_actual_trigger_capability", second_pair.verify_activation(activation)["M_X"], later_candidate)
    f3_calls = []
    approved = coordinator.run_f3_after_audit(later_identity, registry, "f" * 64, audit, later_candidate,
               lambda: f3_calls.append("once") or {"generated_gate": "pass"}, case / "second_f3_result.json",
               activation=activation)
    check("second_F3_only_after_verified_bit", (f3_calls, approved), (["once"], {"generated_gate": "pass"}))
    receipt = coordinator.score_after_audit(runtime, identity, registry, "e" * 64, audit, f3, ledger, cache,
                                           "synthetic-provider", factory, case / "score", **options)
    check("actual_score_after_historical_and_F3", receipt["status"], "score_store_persisted")
    check("coordinator_single_source_read", count, dict(reads=5, closes=1, factories=1))


def main():
    global WORK
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    WORK = args.out.resolve()
    if not WORK.is_relative_to(ROOT):
        raise ValueError("synthetic output outside local task")
    WORK.mkdir()
    trigger_checks()
    receipt_checks()
    publication_checks()
    scheduling_checks()
    reporting_checks()
    coordinator_checks()
    normal_entry()
    print("RELEASE_SYNTHETIC_PASS", CHECKS)
    return 0


if __name__ == "__main__":
    sys.exit(main())
