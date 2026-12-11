"""R1 and post-hoc R2 tests on local unit fixtures with consistent input hashes."""

import argparse
from copy import deepcopy
from datetime import datetime, timedelta, timezone
import json
from pathlib import Path
import sys

import numpy as np


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from amendment01 import evidence, trigger
from amendment01.common import digest, load, object_digest, write_once


CHECKS = 0
FILES = 0


def check(name, actual, expected):
    global CHECKS
    if actual != expected:
        raise AssertionError(f"{name}: observed={actual!r}, expected={expected!r}")
    CHECKS += 1
    print("CHECK", json.dumps(dict(label=name, observed=actual, expected=expected), sort_keys=True), flush=True)


def ref(root, name, value, binary=False):
    path = root / name
    if binary:
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("xb") as stream:
            stream.write(value)
        sha = digest(path)
    else:
        sha = write_once(path, value)
    return dict(path=name, sha256=sha)


def identity(arm, seed):
    return dict(arm=arm, seed=seed, epoch=100, native_run_id=f"evidence_fixture_{arm}_{seed}",
                checkpoint_sha256=object_digest([arm, seed, "epoch100"]), cut_sha256=object_digest([arm, "cut"]),
                recipe_sha256=object_digest("recipe"), expected_windows=7)


def build_case(root, seed=20261007):
    root.mkdir()
    candidates = {arm: identity(arm, seed) for arm in evidence.ARMS}
    implementation, inputs = object_digest("implementation"), object_digest("inputs")
    pins = {}
    # These are explicitly synthetic event times, not a process timing witness.
    base = datetime.now(timezone.utc)
    for arm, candidate in candidates.items():
        arm_refs, history, previous = {}, {}, None
        for index, stage in enumerate(evidence.STAGES):
            start = (base + timedelta(seconds=10 * index)).isoformat()
            ended = (base + timedelta(seconds=10 * index + 1)).isoformat()
            created = (base + timedelta(seconds=10 * index + 2)).isoformat()
            folder = f"{arm}/{stage}"
            artifacts = {"raw_process": ref(root, folder + "/process.json", dict(
                producer="unit_fixture", rc=0, candidate=candidate, implementation_sha256=implementation,
                inputs_sha256=inputs, purpose=evidence.PURPOSES[stage], started_at=start, ended_at=ended))}
            record = dict(schema="cl417-arm-receipt-v1", stage=stage, purpose=evidence.PURPOSES[stage],
                          candidate=candidate, status="pass", implementation_sha256=implementation,
                          inputs_sha256=inputs, numpy=np.__version__, arithmetic=evidence.ARITHMETIC,
                          previous_sha256=previous, created_at=created)
            if stage == "identity":
                record.update(epoch=100, label_free_checks="pass")
                artifacts["identity_acceptance"] = ref(root, folder + "/identity.json", dict(
                    candidate=candidate, epoch=100,
                    checks={k: "pass" for k in ("T1", "T2", "T3", "T4", "T5", "permutation", "batch_flip")}))
            elif stage == "f3":
                record["support"] = "development_matched"
                artifacts["f3_result"] = ref(root, folder + "/F3.json", dict(minimum_usability_gate=dict(
                    passed=True, comparisons={k: dict(computable=True, mean_mm=-2.0, upper_mm=-1.0)
                                              for k in ("top1_vs_cv", "minade6_vs_k6")})))
            elif stage == "score":
                artifacts["score_summary"] = ref(root, folder + "/summary.json", dict(windows=7, scorable=7))
                artifacts["score_actions"] = ref(root, folder + "/actions.csv", b"window_id,J\nunit,0\n", True)
                artifacts["score_windows"] = ref(root, folder + "/windows.csv", b"window_id,J\nunit,0\n", True)
            elif stage == "t6":
                artifacts["t6_result"] = ref(root, folder + "/T6.json", dict(
                    **{"pass": True}, checked_windows=7, max_residual_mm=0.0))
            elif stage == "reconcile":
                artifacts["reconciliation"] = ref(root, folder + "/same_arm.json", dict(
                    status="pass", windows=7, structural_zeros_checked=True, keys_and_order_checked=True,
                    comparison={q: dict(equal_count=7, max_abs_diff_mm=0.0) for q in ("J", "H", "Hdel")}))
            else:
                artifacts["sealed_payload"] = ref(root, folder + "/payload.json", dict(stages=history))
                artifacts["seal_record"] = ref(root, folder + "/seal.json", dict(
                    state="sealed", payload_sha256=artifacts["sealed_payload"]["sha256"]))
                record.update(gate_receipts=dict(history), sealed_payload_sha256=artifacts["sealed_payload"]["sha256"])
            record["artifacts"] = artifacts
            pointer = ref(root, folder + "/receipt.json", record)
            arm_refs[stage] = pointer
            history[stage] = previous = pointer["sha256"]
        pins[arm] = arm_refs
    return candidates, pins, implementation, inputs


def replace_tail(root, pins, arm, first_stage, mutate):
    """Rebind all later receipts so a timing failure cannot hide behind SHA damage."""
    global FILES
    start = evidence.STAGES.index(first_stage)
    for index, stage in enumerate(evidence.STAGES[start:], start):
        FILES += 1
        record = deepcopy(load(root / pins[arm][stage]["path"]))
        previous = evidence.STAGES[index - 1] if index else None
        record["previous_sha256"] = pins[arm][previous]["sha256"] if previous else None
        if stage == first_stage:
            mutate(record)
        if stage == "seal":
            record["gate_receipts"] = {s: pins[arm][s]["sha256"] for s in evidence.STAGES[:-1]}
            record["artifacts"]["sealed_payload"] = ref(root, f"rebound/{FILES}_payload.json", dict(
                stages=record["gate_receipts"]))
            payload = record["artifacts"]["sealed_payload"]["sha256"]
            record["sealed_payload_sha256"] = payload
            record["artifacts"]["seal_record"] = ref(root, f"rebound/{FILES}_seal.json", dict(
                state="sealed", payload_sha256=payload))
        pins[arm][stage] = ref(root, f"rebound/{FILES}_receipt.json", record)


def set_f3_failed(root, pins, arm, *, malformed=False, inconsistent=False, unavailable=False, trim=True):
    def mutate(record):
        FILE = load(root / record["artifacts"]["f3_result"]["path"])
        gate = FILE["minimum_usability_gate"]
        gate["passed"] = False
        if unavailable:
            gate["comparisons"]["top1_vs_cv"] = dict(computable=False, mean_mm=None, upper_mm=None, reason="insufficient_support")
        elif not inconsistent:
            gate["comparisons"]["top1_vs_cv"]["mean_mm"] = 1.0
            gate["comparisons"]["top1_vs_cv"]["upper_mm"] = 2.0
        if malformed:
            gate["comparisons"]["minade6_vs_k6"]["mean_mm"] = "not_a_number"
        record["status"] = "fail"
        record["artifacts"]["f3_result"] = ref(root, f"f3_mutation/{arm}_{FILES}.json", FILE)
    replace_tail(root, pins, arm, "f3", mutate)
    if trim:
        for stage in evidence.STAGES[2:]:
            del pins[arm][stage]


def actual_time_violation(root, pins, arm, stage, predecessor, *, before_receipt=False):
    def mutate(record):
        source = load(root / record["artifacts"]["raw_process"]["path"])
        prior = load(root / pins[arm][predecessor]["path"])
        process = load(root / prior["artifacts"]["raw_process"]["path"])
        time = datetime.fromisoformat(prior["created_at"] if before_receipt else process["ended_at"])
        source["started_at"] = (time - timedelta(microseconds=1)).isoformat()
        record["artifacts"]["raw_process"] = ref(root, f"time_mutation/{arm}_{stage}_{FILES}.json", source)
    replace_tail(root, pins, arm, stage, mutate)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    args.out.mkdir()

    def case(name, seed=20261007):
        path = args.out / name
        return path, build_case(path, seed)

    def state(path, args, seed=20261007):
        return evidence.verify_pair(path, *args, expected_seed=seed).state

    path, data = case("complete")
    check("complete_first_pair_ready", state(path, data), "ready")
    # Default role is the registered first seed.
    path8, data8 = case("second", 20261008)
    check("seed08_default_first_role_refused", evidence.verify_pair(path8, *data8).state, "integrity_stop")
    check("explicit_second_role_ready", state(path8, data8, 20261008), "ready")
    check("seed07_second_role_refused", state(path, data, 20261008), "integrity_stop")

    for missing_arm in evidence.ARMS:
        root, values = case("mixed_missing_" + missing_arm)
        spec, pins, imp, ins = values
        other = evidence.ARMS[1 - evidence.ARMS.index(missing_arm)]
        del pins[missing_arm]["identity"]
        pins[other]["seal"]["sha256"] = "0" * 64
        check("missing_cannot_hide_other_seal_damage_" + missing_arm, state(root, values), "integrity_stop")
        del pins[other]
        check("missing_arm_without_damage_pending_" + missing_arm, state(root, values), "pending")

    for failed_arm in evidence.ARMS:
        root, values = case("legal_F3_fail_" + failed_arm)
        spec, pins, imp, ins = values
        set_f3_failed(root, pins, failed_arm)
        check("legal_F3_fail_is_pending_" + failed_arm, state(root, values), "pending")
        result = trigger.decide({q: dict(usable=True, point=1., lower=.5, upper=1.5, reason=None, discarded=0)
                                 for q in ("J", "H", "Hdel")}, "pending")
        check("F3_pending_never_publishes_bit_" + failed_arm, result["append"], None)
        other = evidence.ARMS[1 - evidence.ARMS.index(failed_arm)]
        pins[other]["t6"]["sha256"] = "f" * 64
        check("legal_fail_cannot_hide_corruption_" + failed_arm, state(root, values), "integrity_stop")

    root, values = case("unavailable_F3")
    set_f3_failed(root, values[1], "M_X", unavailable=True)
    check("unavailable_comparison_is_legal_F3_failure", state(root, values), "pending")
    for flag in ("malformed", "inconsistent"):
        root, values = case(flag + "_F3")
        set_f3_failed(root, values[1], "M_X", **{flag: True})
        check(flag + "_F3_failure_still_integrity", state(root, values), "integrity_stop")
    root, values = case("score_after_failed_F3")
    set_f3_failed(root, values[1], "M_X", trim=False)
    check("score_after_scientific_F3_failure_is_integrity", state(root, values), "integrity_stop")

    for earlier in ("ended_at", "receipt_created"):
        root, values = case("score_time_" + earlier)
        actual_time_violation(root, values[1], "M_X", "score", "f3", before_receipt=earlier == "receipt_created")
        check("actual_score_start_before_F3_" + earlier, state(root, values), "integrity_stop")
    for stage in evidence.STAGES[1:]:
        root, values = case("actual_order_" + stage)
        predecessor = evidence.STAGES[evidence.STAGES.index(stage) - 1]
        actual_time_violation(root, values[1], "M_Y", stage, predecessor)
        check("actual_order_checked_" + stage, state(root, values), "integrity_stop")
    root, values = case("missing_F3_later_reversed")
    actual_time_violation(root, values[1], "M_X", "score", "identity")
    del values[1]["M_X"]["f3"]
    check("missing_stage_cannot_hide_known_time_contradiction", state(root, values), "integrity_stop")
    root, values = case("malformed_raw_process")
    def malformed(record):
        record["artifacts"]["raw_process"] = ref(root, "malformed_process.json", [])
    replace_tail(root, values[1], "M_Y", "reconcile", malformed)
    check("malformed_process_is_integrity", state(root, values), "integrity_stop")
    root, values = case("missing_pinned_file")
    values[1]["M_X"]["score"] = {"path": "not_written.json", "sha256": "a" * 64}
    check("missing_pinned_file_without_corruption_pending", state(root, values), "pending")

    write_once(args.out / "RESULTS.json", dict(status="PASS", checks=CHECKS, input_kind="local_generated_unit_fixtures"))
    print("EVIDENCE_FIX_PASS", json.dumps(dict(checks=CHECKS, original_data_reads=0, remote_calls=0), sort_keys=True))


if __name__ == "__main__":
    main()
