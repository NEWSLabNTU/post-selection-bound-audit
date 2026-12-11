"""R2/R3/R5 acceptance through actual local synthetic stage producers."""
import argparse
from copy import deepcopy
from dataclasses import replace
from datetime import datetime, timezone
import importlib.util
import json
from pathlib import Path
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tests"))
from amendment01 import coordinator as C, evidence as E, second_pair as P, workflow as W
from amendment01.common import digest, load, object_digest, write_once
from amendment01.release import AMENDMENT, CONFIRMATION, DISPATCH
from amendment01.same_arm import AccessLedger, ArmIdentity, Runtime, convert_and_reconcile
from fixture_workflow import make_case

COUNT = 0


def check(label, observed, expected):
    global COUNT
    print("CHECK", json.dumps(dict(label=label, observed=observed, expected=expected), sort_keys=True), flush=True)
    assert observed == expected, label
    COUNT += 1


def refused(label, call, fragment=None):
    try:
        call()
    except (ValueError, KeyError, OSError, TypeError) as error:
        if fragment:
            assert fragment in str(error), (label, str(error))
        check(label, "refused_before_next_access", "refused_before_next_access")
        return
    raise AssertionError(label + " was accepted")


def reference(root, path):
    return {"path": Path(path).relative_to(root).as_posix(), "sha256": digest(path)}


def save(root, name, value):
    write_once(root / name, value)
    return reference(root, root / name)


def fixture(runtime, root, case, second, provider="synthetic/provider.py", *, fault=None):
    values = make_case(runtime, root, case=case, second=second)
    if fault == "conversion_features":
        original = root / values["arm_files"]["20261007"]["M_X"]["features"]
        altered = root / "inputs/intentionally_bad_features"
        shutil.copytree(original, altered)
        metadata = load(altered / "MANIFEST.json")
        metadata["x_oi.npy"]["sha256"] = "0" * 64
        # This is an explicitly bad, not-yet-bound synthetic input, before preaccess.
        (altered / "MANIFEST.json").write_text(json.dumps(metadata), encoding="utf-8")
        values["arm_files"]["20261007"]["M_X"]["features"] = altered.relative_to(root).as_posix()
    refs = {key: reference(root, root / path) for key, path in values["data"].items()}
    manifest = {p.name: digest(p) for p in sorted((ROOT / "amendment01").glob("*.py"))}
    provider_pin = reference(ROOT, ROOT / provider)
    plan = dict(first=values["first"], second=values["second_selection"], recovery_policy={"allow_resume": False})
    plan_pin = save(root, "plan.json", plan)
    first_pin = save(root, "first_candidates.json", values["first"])
    actual_second = save(root, "second_candidates.json", values["second"]) if values["second"] else None
    descriptors = save(root, "arm_files.json", values["arm_files"])
    historical = save(root, "historical_entries.json", values["historical_entries"])
    inventory = {path.relative_to(root).as_posix(): digest(path) for path in sorted(root.rglob("*")) if path.is_file()}
    inv_pin = save(root, "input_inventory.json", inventory)
    commitment = dict(schema="cl417-preaccess-v1", created_at=datetime.now(timezone.utc).isoformat(),
                      first_candidates_sha256=object_digest(values["first"]), plan_sha256=plan_pin["sha256"],
                      implementation_sha256=object_digest(manifest), provider_sha256=provider_pin["sha256"],
                      data_sha256=object_digest({key: value["sha256"] for key, value in refs.items()}))
    preaccess = save(root, "preaccess.json", commitment)
    request = dict(root=str(root), mode="synthetic", implementation_files=manifest, workspace=str(ROOT.parents[1]),
                   provider=provider_pin, inventory=inv_pin, data=refs, plan=plan_pin, preaccess=preaccess,
                   first_candidates=first_pin, second_candidates=actual_second, arm_files=descriptors,
                   historical_entries=historical, registry=str(root / "registry"),
                   second_observation=reference(root, root / values["second_observation"]),
                   profile=dict(amendment_sha256=AMENDMENT, confirmation_sha256=CONFIRMATION,
                                dispatch_sha256=DISPATCH, s3=True))
    return request


def launch(root, request, expected):
    req = save(root, "request.json", request)
    command = [sys.executable, "-I", "-B", "-X", "utf8", str(ROOT / "entry.py"), str(root / req["path"]),
               "--expect-request-sha", req["sha256"]]
    write_once(root / "invocation.json", dict(command=command, request_sha256=req["sha256"]))
    result = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE, stdin=subprocess.DEVNULL)
    for key, content in (("stdout", result.stdout), ("stderr", result.stderr)):
        with (root / ("cli." + key + ".txt")).open("xb") as stream:
            stream.write(content)
    check(root.name + ":public", json.loads(result.stdout), expected)
    check(root.name + ":stderr", result.stderr.decode("utf-8"), "")
    check(root.name + ":rc", result.returncode, 2 if expected.get("status") == "integrity_stop" else 0)
    return result


def activation(root, request):
    decision = load(root / "trigger_control/decision.json")
    return P.SecondPairActivation(root, reference(root, root / "trigger_control/decision.json"),
        reference(root, root / "trigger_control/seal.json"), decision["binding_sha256"],
        root / request["plan"]["path"], request["plan"]["sha256"], request["preaccess"])


def check_producers(root, pair, candidates):
    pins = load(root / (pair + "_pair_index.json"))
    for arm in E.ARMS:
        previous = None
        for stage in E.STAGES:
            receipt = load(root / pins[arm][stage]["path"])
            process = load(root / receipt["artifacts"]["raw_process"]["path"])
            check(pair + arm + stage + ":actual_producer", process["producer"], "amendment01.workflow:Producer.stage")
            check(pair + arm + stage + ":native_rc", process["rc"], 0)
            check(pair + arm + stage + ":actual_ticks", process["ended_monotonic_ns"] >= process["started_monotonic_ns"], True)
            if previous:
                check(pair + arm + stage + ":actual_order", E.check_time(process["started_at"]) >= E.check_time(previous["created_at"]), True)
            previous = receipt
        score = load(root / pair / arm / "score/native/score.persisted.json")
        reconciled = load(root / pair / arm / "reconcile/slice/reconciliation.json")
        check(pair + arm + ":score_to_converter", reconciled["score"], score)
        check(pair + arm + ":three_metric_coverage", {q: row["equal_count"] for q, row in reconciled["comparison"].items()},
              {q: candidates[arm]["expected_windows"] for q in ("J", "H", "Hdel")})
        actual = load(root / pair / arm / "reconcile/slice/window_metrics.json")
        receipt = load(root / pins[arm]["reconcile"]["path"])
        check(pair + arm + ":actual_perwindow_consumed", digest(root / receipt["artifacts"]["per_window"]["path"]),
              reconciled["per_window_sha256"])


def admission_checks(work, positive, request):
    candidate = load(positive / "first_candidates.json")["M_X"]
    audit_path = positive / "entry_control/B3.json"
    audit = C.HistoricalAudit(audit_path, digest(audit_path), (20261006, 20261007, 20261008))
    isolated = AccessLedger(work / "no_identity_registry")
    altered = dict(candidate, access_registry=str(isolated.root))
    identity = ArmIdentity(**{key: altered[key] for key in ("arm", "seed", "native_run_id", "checkpoint_sha256")})
    called = []
    refused("R2_missing_identity_before_claim", lambda: C.run_f3_after_audit(identity, isolated,
        candidate["authorizations"]["minimum_usability_gate"], audit, altered, lambda: called.append(True), work / "never_F3.json"),
        "identity premise missing")
    check("R2_missing_identity_calls", called, [])
    check("R2_missing_identity_consumed", len(list(isolated.root.iterdir())), 0)
    pins = load(positive / "first_pair_index.json")["M_X"]
    record = load(positive / pins["identity"]["path"])
    registry = AccessLedger(positive / "registry")
    identity = ArmIdentity(**{key: candidate[key] for key in ("arm", "seed", "native_run_id", "checkpoint_sha256")})
    refused("R2_wrong_purpose_before_claim", lambda: C.run_f3_after_audit(identity, registry, "0" * 64, audit, candidate,
        lambda: called.append(True), work / "never_wrong_purpose.json", evidence_root=positive,
        identity_pin=pins["identity"], implementation_sha256=record["implementation_sha256"], inputs_sha256=record["inputs_sha256"]),
        "preauthorised")
    check("R2_wrong_purpose_calls", called, [])
    check("R3_real_activation", P.verify_activation(activation(positive, request))["M_X"]["seed"], 20261008)
    # Both sides remain internally consistent, but this is another experiment.
    changed = load(positive / "plan.json")
    changed["first"]["M_X"]["cut_sha256"] = changed["second"]["M_X"]["cut_sha256"] = "f" * 64
    new_pin = save(positive, "unrelated_plan.json", changed)
    refused("R3_jointly_changed_cut", lambda: P.verify_activation(replace(activation(positive, request),
        plan_path=positive / new_pin["path"], plan_sha256=new_pin["sha256"])))
    changed = load(positive / "plan.json")
    changed["first"]["M_X"]["native_run_id"] += "_another"
    new_pin = save(positive, "unrelated_run.json", changed)
    refused("R3_another_first_run", lambda: P.verify_activation(replace(activation(positive, request),
        plan_path=positive / new_pin["path"], plan_sha256=new_pin["sha256"])))
    old_commitment = load(positive / "preaccess.json")
    old_commitment["plan_sha256"] = new_pin["sha256"]
    new_commit = save(positive, "posthoc_preaccess.json", old_commitment)
    refused("R3_posthoc_plan_and_commitment", lambda: P.verify_activation(replace(activation(positive, request),
        plan_path=positive / new_pin["path"], plan_sha256=new_pin["sha256"], preaccess_pin=new_commit)))
    selected = load(positive / "plan.json")["second"]["M_X"]
    check("R3_no_future_checkpoint_required", selected["checkpoint_sha256"], None)
    actual_second = load(positive / "second_candidates.json")["M_X"]
    check("R3_actual_last_checkpoint_bound", len(actual_second["checkpoint_sha256"]), 64)
    checkpoint_changed = dict(actual_second, epoch=99)
    refused("R3_epoch_selection", lambda: P.verify_activation(activation(positive, request), checkpoint_changed))
    # A conversion failure cannot reopen the persisted scoring access at a new root.
    refused("R5_access_not_refunded", lambda: registry.claim(identity, candidate["authorizations"]["scoring"]), "already claimed")
    # Perturb only an artifact; the real consumer refuses it before creating new outputs.
    badpins = deepcopy(load(positive / "first_pair_index.json"))
    del badpins["M_X"]["identity"]
    badpins["M_Y"]["seal"]["sha256"] = "0" * 64
    check("R1_actual_chain_mixed", E.verify_pair(positive, load(positive / "first_candidates.json"), badpins,
          record["implementation_sha256"], record["inputs_sha256"]).state, "integrity_stop")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    work = args.out.resolve()
    assert work.is_relative_to(ROOT)
    work.mkdir()
    runtime = Runtime.from_sources(ROOT.parents[1])
    positive = None
    positive_request = None
    cases = (("no_append", "no_append", "waiting", False, "precision_undetermined"),
             ("narrow_no_append", "no_append_band", "waiting", False, "single_pair"),
             ("repeat_available", "append", "available", True, "direction_qualified"),
             ("repeat_waiting", "append", "waiting", True, "provisional"),
             ("repeat_unavailable", "append", "unavailable", True, "repeat_unavailable"))
    for name, scenario, second, bit, branch in cases:
        root = work / name
        request = fixture(runtime, root, scenario, second)
        launch(root, request, {"append": bit})
        report = load(root / "terminal_report.json")
        check(name + ":J_main", report["metrics"]["J"]["main_statement"]["branch"], branch)
        check(name + ":all_Q", sorted(report["metrics"]), ["H", "Hdel", "J"])
        check(name + ":producer_consumer", report["provenance"]["first_pair_index"], reference(root, root / "first_pair_index.json"))
        check_producers(root, "first", load(root / "first_candidates.json"))
        if name == "repeat_available":
            positive, positive_request = root, request
            check_producers(root, "second", load(root / "second_candidates.json"))
            for q in ("J", "H", "Hdel"):
                row = report["metrics"][q]
                diff = row["supports"]["first_common"]["bands"]["e"]["point"] - row["supports"]["second_common"]["bands"]["e"]["point"]
                check("R4_actual_difference_" + q, row["difference_point"], diff)
                check("R4_actual_known_city_coverage_" + q, "coverage" in row["sensitivity"]["values"]["known_city"]["e"], True)
    admission_checks(work, positive, positive_request)
    wrong = work / "wrong_first_seed"
    request = fixture(runtime, wrong, "append", "waiting")
    candidates = load(wrong / "first_candidates.json")
    for candidate in candidates.values():
        candidate["seed"] = 20261008
    request["first_candidates"] = save(wrong, "wrong_role_candidates.json", candidates)
    launch(wrong, request, {"status": "integrity_stop"})
    check("R2_wrong_role_no_claims", (wrong / "registry").exists(), False)
    override = work / "caller_state_override"
    request = fixture(runtime, override, "append", "waiting")
    request["appended"] = False
    launch(override, request, {"status": "integrity_stop"})
    check("R5_caller_bit_not_consumed", (override / "registry").exists(), False)
    failed = work / "conversion_failure"
    request = fixture(runtime, failed, "append", "waiting", fault="conversion_features")
    launch(failed, request, {"status": "integrity_stop"})
    candidate = load(failed / "first_candidates.json")["M_X"]
    identity = ArmIdentity(**{key: candidate[key] for key in ("arm", "seed", "native_run_id", "checkpoint_sha256")})
    score = failed / "first/M_X/score/native"
    stored = {name: digest(score / name) for name in ("score/actions.csv", "score/windows.csv", "store.npz")}
    check("R5_conversion_score_preserved", len(stored), 3)
    check("R5_conversion_no_trigger", (failed / "trigger_control").exists(), False)
    refused("R5_conversion_failure_spent", lambda: AccessLedger(failed / "registry").claim(identity, candidate["authorizations"]["scoring"]), "already claimed")
    inputs = load(failed / "arm_files.json")["20261007"]["M_X"]
    recovered = convert_and_reconcile(runtime, identity, score, failed / inputs["cache"], failed / "inputs/first_M_X/features",
                                      load(failed / inputs["metadata"]), failed / "offline_conversion_recovery")
    check("R5_conversion_offline_recovery", recovered["status"], "pass")
    check("R5_conversion_score_not_rewritten", {name: digest(score / name) for name in stored}, stored)
    # Native descriptors, subprocess streams and Python exception contents all stay private.
    for provider_name, expected, marker in (("provider_streams.py", {"append": True}, "native_scientific=12.34"),
                                             ("provider_exception.py", {"status": "integrity_stop"}, "exception_scientific=12.34")):
        root = work / provider_name.removesuffix(".py")
        request = fixture(runtime, root, "append", "waiting", "synthetic/" + provider_name)
        result = launch(root, request, expected)
        check(provider_name + ":no_public_science", b"12.34" in result.stdout + result.stderr, False)
        native = list(root.glob("first/M_X/f3/native_streams/*.txt"))
        check(provider_name + ":private_science_retained", any(marker in path.read_text(encoding="utf-8") for path in native), True)
        if provider_name == "provider_streams.py":
            text = "".join(path.read_text(encoding="utf-8") for path in native)
            for label in ("python_scientific", "native_scientific", "native_error_scientific", "child_scientific"):
                check("R2_private_" + label, label + "=12.34" in text, True)
        if expected.get("status") == "integrity_stop":
            check("R2_exception_no_score", (root / "first/M_X/score").exists(), False)
    write_once(work / "RESULTS.json", dict(status="PASS", checks=COUNT, real_data_opened=0, remote_calls=0))
    print("NORMAL_WORKFLOW_PASS", COUNT, flush=True)


if __name__ == "__main__":
    main()
