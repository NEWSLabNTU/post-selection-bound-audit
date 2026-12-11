"""Exercise the registered repeat terminal branches through the normal CLI."""
import argparse
from copy import deepcopy
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tests"))

import test_fix_workflow as builder
from amendment01.common import canonical, digest, load, write_once
from amendment01.evidence import ARMS, verify_pair
from amendment01.same_arm import AccessLedger, ArmIdentity, Runtime, SameArmError

METRICS = ("J", "H", "Hdel")
COMPARISONS = ("minade6_vs_k6", "top1_vs_cv")
UNAVAILABLE_SENTENCE = "已触发，重复不可用，方向未定"
PROVIDER = "synthetic/provider_fix02.py"
CHECKS = 0


def compare(label, observed, expected):
    print("CHECK", json.dumps(dict(label=label, observed=observed, expected=expected), ensure_ascii=False, sort_keys=True), flush=True)
    return observed == expected


def check(label, observed, expected):
    global CHECKS
    if not compare(label, observed, expected):
        raise AssertionError(label)
    CHECKS += 1


def fixture(runtime, root, *, second="available", change=None, damage=False):
    original = builder.make_case

    def setup(*args, **kwargs):
        data = original(*args, **kwargs)
        # Change only the stated synthetic factors before input inventory or preaccess.
        if change is not None:
            seed, arm, kind = change
            target = root / data["arm_files"][seed][arm]["truth"]
            payload = load(target)
            for window in payload["windows"].values():
                if kind == "computable_fail":
                    for frame in window["gt"]:
                        frame[0] = .1
                else:
                    assert kind == "no_comparison_support"
                    window["mask"][:30] = [False] * 30
            target.write_bytes(canonical(payload) + b"\n")
        if damage:
            target = root / data["arm_files"]["20261008"]["M_Y"]["truth"]
            payload = load(target)
            payload["fixture_fault"] = "damage_own_identity_after_f3"
            target.write_bytes(canonical(payload) + b"\n")
        write_once(root / "fixture_intervention.json", {"target_change": change, "damage_opposite_identity": damage})
        return data

    builder.make_case = setup
    try:
        return builder.fixture(runtime, root, "append", second, PROVIDER)
    finally:
        builder.make_case = original


def execute(root, request, expected):
    req = root / "request.json"
    sha = write_once(req, request)
    command = [sys.executable, "-I", "-B", "-X", "utf8", str(ROOT / "entry.py"), str(req), "--expect-request-sha", sha]
    write_once(root / "invocation.json", {"command": command, "request_sha256": sha})
    result = subprocess.run(command, stdin=subprocess.DEVNULL, capture_output=True)
    for name, content in (("stdout", result.stdout), ("stderr", result.stderr)):
        with (root / ("cli." + name + ".txt")).open("xb") as handle:
            handle.write(content)
    check(root.name + ":cli", json.loads(result.stdout), expected)
    check(root.name + ":stderr", result.stderr.decode("utf-8"), "")
    check(root.name + ":exit", result.returncode, 2 if expected.get("status") == "integrity_stop" else 0)


def inspect_pair(root, pair, expected_f3, expected_scoring):
    seed = 20261007 if pair == "first" else 20261008
    index = load(root / f"{pair}_pair_index.json")
    access = {}
    for entry in (root / "registry").iterdir():
        claim = load(entry / "claim.json")
        if claim["identity"]["seed"] == seed:
            key = claim["identity"]["arm"], claim["purpose"]
            assert key not in access
            access[key] = (entry, claim)
    outcomes = {}
    for arm in ARMS:
        f3_pin = index[arm]["f3"]
        receipt = load(root / f3_pin["path"])
        result_pin = receipt["artifacts"]["f3_result"]
        result_path = root / result_pin["path"]
        output = load(result_path)
        outcomes[arm] = output["minimum_usability_gate"]["comparisons"]
        check(f"{root.name}:{arm}:native_F3", receipt["status"], expected_f3[arm])
        check(f"{root.name}:{arm}:result_pin", digest(result_path), result_pin["sha256"])
        check(f"{root.name}:{arm}:bound_CL149", output["native_run_gate_sha256"],
              "3233149544f42ee7047c720ef71b353b2bee778d127dec928b7281f836de45f8")
        check(f"{root.name}:{arm}:native_read_window_count", output["truth_windows_read"], receipt["candidate"]["expected_windows"])
        entry, claim = access[(arm, "minimum_usability_gate")]
        check(f"{root.name}:{arm}:F3_claim_identity", claim["identity"],
              {key: receipt["candidate"][key] for key in ("arm", "seed", "native_run_id", "checkpoint_sha256")})
        check(f"{root.name}:{arm}:F3_spent", load(entry / "f3_started.json")["state"], "spent")
        check(f"{root.name}:{arm}:F3_claim_result", load(entry / "f3_completed.json")["result_sha256"], result_pin["sha256"])
        check(f"{root.name}:{arm}:score_receipt", "score" in index[arm], expected_scoring)
        check(f"{root.name}:{arm}:score_started", (root / pair / arm / "score").exists(), expected_scoring)
        check(f"{root.name}:{arm}:score_claim", (arm, "scoring") in access, expected_scoring)
    return index, outcomes


def check_first_trigger(root, reference_intervals):
    check(root.name + ":stored_first_append", load(root / "entry_control/public_decision.json"), {"append": True})
    decision = load(root / "trigger_control/decision.json")
    index = load(root / "first_pair_index.json")
    check(root.name + ":trigger_sources", decision["gate_receipts"],
          {arm: {stage: pin["sha256"] for stage, pin in index[arm].items()} for arm in ARMS})
    if reference_intervals is not None:
        check(root.name + ":first_intervals_identical", digest(root / "first_pair_intervals.json"), reference_intervals)


def check_failed_comparisons(root, arm, comparisons, computable):
    for name in COMPARISONS:
        result = comparisons[arm][name]
        check(root.name + ":" + name + ":computable", result["computable"], computable)
        if computable:
            check(root.name + ":" + name + ":native_threshold_failure",
                  [result["mean_mm"] >= 0, result["upper_mm"] >= 0], [True, True])
        else:
            check(root.name + ":" + name + ":native_unavailable",
                  [result["mean_mm"], result["upper_mm"], result["reason"]], [None, None, "no_common_scoring_frames"])


def check_failure_terminal(root, index, arm, computable, *, baseline):
    report = load(root / "terminal_report.json")
    statements = {q: report["metrics"][q]["main_statement"] for q in METRICS}
    observed = {"second_state": report["provenance"]["second_state"],
                "branches": {q: row["branch"] for q, row in statements.items()},
                "final": {q: row["final"] for q, row in statements.items()}}
    expected = dict(second_state="unavailable", branches=dict.fromkeys(METRICS, "repeat_unavailable"),
                    final=dict.fromkeys(METRICS, True))
    if baseline:
        check("baseline_expected_registered_terminal_mismatch",
              compare(root.name + ":registered_terminal", observed, expected), False)
        check("baseline_observed_original_mapping", observed,
              dict(second_state="acceptance", branches=dict.fromkeys(METRICS, "provisional"), final=dict.fromkeys(METRICS, False)))
        return
    check(root.name + ":registered_terminal", observed, expected)
    status = load(root / "entry_control/second_status.json")
    receipt = load(root / index[arm]["f3"]["path"])
    cause = "mean_and_upper_not_below_zero" if computable else "no_common_scoring_frames"
    kind = "threshold_not_met" if computable else "not_computable"
    failure = {arm: dict(receipt=index[arm]["f3"], result=receipt["artifacts"]["f3_result"],
                         comparisons={name: dict(kind=kind, reason=cause) for name in COMPARISONS})}
    check(root.name + ":verified_failure_witnesses", status["f3_failures"], failure)
    check(root.name + ":report_failure_witnesses", report["provenance"]["second_f3_failures"], failure)
    reason = "固定第二对 F3 未通过，" + arm + "（" + "、".join(f"{name} {cause}" for name in COMPARISONS) + "）"
    for q, row in statements.items():
        check(root.name + ":" + q + ":terminal_and_reason",
              [row["main_sentence"], row["reason"], row["direction"], row["direction_qualified"]],
              [UNAVAILABLE_SENTENCE, reason, None, False])
    missing = deepcopy(index)
    del missing[arm]["identity"]
    checked = verify_pair(root, load(root / "second_candidates.json"), missing,
                          receipt["implementation_sha256"], status["inputs_sha256"], expected_seed=20261008)
    check(root.name + ":unverified_prerequisite_only_pending", [checked.state, checked.f3_failures], ["pending", {}])
    candidate = receipt["candidate"]
    identity = ArmIdentity(**{key: candidate[key] for key in ("arm", "seed", "native_run_id", "checkpoint_sha256")})
    try:
        AccessLedger(root / "registry").claim(identity, candidate["authorizations"]["minimum_usability_gate"], purpose="minimum_usability_gate")
    except SameArmError as error:
        check(root.name + ":F3_repeat_narrow_refusal", "already claimed" in str(error), True)
    else:
        raise AssertionError("verified failed F3 was refunded")


def final_cases(runtime, work):
    root = work / "pass"
    execute(root, fixture(runtime, root), {"append": True})
    pass_index, _ = inspect_pair(root, "second", dict.fromkeys(ARMS, "pass"), True)
    check_first_trigger(root, None)
    reference = digest(root / "first_pair_intervals.json")
    report = load(root / "terminal_report.json")
    check("passing_repeat_available", report["provenance"]["second_state"], "available")
    check("passing_repeat_own_Q", {q: report["metrics"][q]["main_statement"]["branch"] for q in METRICS},
          {"J": "direction_qualified", "H": "precision_not_met", "Hdel": "precision_not_met"})
    pending_index = {arm: {"identity": pass_index[arm]["identity"]} for arm in ARMS}
    status = load(root / "entry_control/second_status.json")
    identity = load(root / pass_index["M_X"]["identity"]["path"])
    checked = verify_pair(root, load(root / "second_candidates.json"), pending_index,
                          identity["implementation_sha256"], status["inputs_sha256"], expected_seed=20261008)
    check("only_identity_keeps_acceptance_pending", [checked.state, checked.f3_failures], ["pending", {}])

    root = work / "wait"
    execute(root, fixture(runtime, root, second="waiting"), {"append": True})
    check_first_trigger(root, reference)
    report = load(root / "terminal_report.json")
    check("true_wait_state", report["provenance"]["second_state"], "waiting_start")
    check("true_wait_no_second_execution", (root / "second").exists(), False)
    check("true_wait_Q", {q: [report["metrics"][q]["main_statement"][key] for key in ("branch", "final", "reason")]
                         for q in METRICS}, dict.fromkeys(METRICS, ["provisional", False, "waiting_start"]))

    for name, arm, kind in (("fail_x", "M_X", "computable_fail"), ("fail_y", "M_Y", "computable_fail"),
                            ("no_support", "M_Y", "no_comparison_support")):
        root = work / name
        execute(root, fixture(runtime, root, change=("20261008", arm, kind)), {"append": True})
        check_first_trigger(root, reference)
        index, comparisons = inspect_pair(root, "second", {key: "fail" if key == arm else "pass" for key in ARMS}, False)
        check_failed_comparisons(root, arm, comparisons, kind == "computable_fail")
        check_failure_terminal(root, index, arm, kind == "computable_fail", baseline=False)

    root = work / "mixed"
    execute(root, fixture(runtime, root, change=("20261008", "M_X", "computable_fail"), damage=True), {"status": "integrity_stop"})
    check_first_trigger(root, reference)
    index, comparisons = inspect_pair(root, "second", {"M_X": "fail", "M_Y": "pass"}, False)
    check_failed_comparisons(root, "M_X", comparisons, True)
    victim = load(root / index["M_Y"]["identity"]["path"])["artifacts"]["identity_acceptance"]
    check("mixed_original_victim_pin", digest(root / "injected_fixture_fault/identity.before.json"), victim["sha256"])
    before, after = (load(root / "injected_fixture_fault" / name) for name in ("identity.before.json", "identity.after.json"))
    check("mixed_single_changed_field", [key for key in before if before[key] != after[key]], ["epoch"])
    check("mixed_artifact_now_wrong", digest(root / victim["path"]) == victim["sha256"], False)
    status = load(root / "entry_control/second_status.json")
    check("mixed_integrity_priority", [status["state"], status["f3_failures"]], ["integrity_stop", {}])
    check("mixed_no_conventional_terminal", (root / "terminal_report.json").exists(), False)

    root = work / "first_fail"
    execute(root, fixture(runtime, root, change=("20261007", "M_X", "computable_fail")), {"status": "pending"})
    inspect_pair(root, "first", {"M_X": "fail", "M_Y": "pass"}, False)
    check("first_failure_has_no_trigger_or_terminal",
          [(root / name).exists() for name in ("trigger_control", "terminal_report.json", "second")], [False, False, False])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--baseline", action="store_true")
    args = parser.parse_args()
    work = args.out.resolve()
    assert work.is_relative_to(ROOT / "records")
    work.mkdir()
    runtime = Runtime.from_sources(ROOT.parents[1])
    if args.baseline:
        root = work / "fail_x"
        execute(root, fixture(runtime, root, change=("20261008", "M_X", "computable_fail")), {"append": True})
        check_first_trigger(root, None)
        index, comparisons = inspect_pair(root, "second", {"M_X": "fail", "M_Y": "pass"}, False)
        check_failed_comparisons(root, "M_X", comparisons, True)
        check_failure_terminal(root, index, "M_X", True, baseline=True)
        state = "BASELINE_DEFECT_REPRODUCED"
    else:
        final_cases(runtime, work)
        state = "FIX02_NORMAL_ENTRY_PASS"
    write_once(work / "RESULTS.json", {"status": state, "checks": CHECKS, "mode": "synthetic"})
    print(state, CHECKS, flush=True)


if __name__ == "__main__":
    main()
