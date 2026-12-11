"""Exercise the normal entry with generated inputs and preserve every first receipt."""
import argparse
from collections import defaultdict
from contextlib import redirect_stderr, redirect_stdout
from dataclasses import replace
import json
import math
import os
from pathlib import Path
import shutil
import subprocess
import sys
import traceback

PROJECT = Path(__file__).resolve().parent
sys.path.insert(0, str(PROJECT))
from amendment01.common import digest, load, require, write_once
from amendment01.native_provider import BINDING_SHA, make_runtime, native_identity, stamp
from amendment01.same_arm import AccessLedger, SameArmError, convert_and_reconcile

METRICS = ("J", "H", "Hdel")
TARGET = Path("/tmp/cl770_cl417_real_entry_integration_01")
FAULTS = {
    "scene_digest": "manifest",
    "ego": "sdc differs",
    "anchor": "window-list identity or anchor",
    "future": "future_scoring_mask",
    "mask_mismatch": "center_gt_trajs_mask[:30]",
    "missing_field": "H5 field missing",
    "h5_external": "H5 group link is not local",
    "wrong_purpose": "registration identity, purpose or scope differs",
    "wrong_arm": "registration identity, purpose or scope differs",
}
EARLY = {"scene_digest", "ego", "anchor", "alias", "wrong_purpose", "wrong_arm", "missing_b3",
         "outside", "wrong_code", "new_registry", "live_mode", "p6_differs"}
F3_ANOMALIES = {"future", "mask_mismatch", "missing_field", "h5_external"}


def interpreter():
    import h5py
    import numpy
    python = Path(sys.executable).resolve()
    return {"python": sys.executable, "resolved": str(python), "sha256": digest(python),
            "isolated": sys.flags.isolated, "dont_write_bytecode": sys.dont_write_bytecode,
            "hdf5": h5py.version.hdf5_version,
            "packages": {
                name: {"origin": str(Path(module.__file__).resolve()), "version": module.__version__,
                       "sha256": digest(Path(module.__file__).resolve())}
                for name, module in (("numpy", numpy), ("h5py", h5py))}}


def opens(root, role):
    path = root / "parent_control" / role
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()] if path.exists() else []


def receipt(root, path):
    return load(root / path)


def private_reason(root, arm="first/M_X"):
    return "\n".join(path.read_text(encoding="utf-8") for path in
                     (root / arm / "f3/native_streams/stderr.txt", root / arm / "f3/process_streams/stderr.txt",
                      root / "entry_control/process_streams/stderr.txt", root / "parent_control/failure.txt") if path.is_file())


def verify_hierarchical(native):
    rows = [row for row in native["windows"] if row["reference_available"]]
    for column in ("d_top1_vs_cv", "d_minade6_vs_k6"):
        recordings = defaultdict(list)
        for row in rows:
            recordings[row["vehicle_id"], row["date"], row["recording_id"]].append(float(row[column]))
        days = defaultdict(list)
        for (vehicle, date, _), values in recordings.items():
            days[vehicle, date].append(math.fsum(values) / len(values))
        actual = native["aggregate"][column]
        expected = {"|".join(key): math.fsum(values) / len(values) for key, values in days.items()}
        require({"n_windows": len(rows), "n_recordings": len(recordings), "n_days": len(days)}
                == {key: actual[key] for key in ("n_windows", "n_recordings", "n_days")}, "native paired counts differ")
        require((len(rows), len(recordings), len(days)) == (20, 19, 18), "generated hierarchy did not exercise unequal windows")
        require(actual["days"] == expected, "vehicle-day aggregation differs from raw native windows")
        require(math.isclose(actual["total"], math.fsum(expected.values()) / len(expected), rel_tol=0.0, abs_tol=1e-11),
                "native total differs from equal-day hierarchy")


def verify_access(root, scenario, data, check):
    parent, worker = (opens(root, name) for name in ("input_opens.jsonl", "worker_input_opens.jsonl"))
    check(not parent and all(row["within_bundle"] for row in worker), "parent/outside generated data opens are absent")
    h5 = [row for row in worker if row["path"].endswith("/labels.h5")]
    if scenario in EARLY:
        check(not h5 and not list((root / "registry").glob("*/f3_started.json")), "early refusal did not open or spend H5")
    native_path = root / "entry_control/native_load.json"
    if native_path.is_file():
        native = load(native_path)
        child = receipt(root, "parent_control/child_started.json")
        launch = receipt(root, "parent_control/launch.json")
        check(native["pid"] == child["child_pid"] and native["parent_pid"] == launch["pid"] and native["isolated"] == 1
              and native["interpreter"] == data["python"] and native["interpreter_sha256"] == data["sha256"]
              and native["packages"] == data["packages"], "bound interpreter and imports in the real worker")
    else:
        check(scenario in EARLY, "native worker load exists when it should")
    parent_closed = root / "parent_control/child_closed.json"
    if parent_closed.is_file():
        before, after = (receipt(root, "parent_control/P6_" + phase + ".json") for phase in ("before", "after"))
        check(before["originals"] == after["originals"] and after["monotonic_ns"] >= load(parent_closed)["monotonic_ns"]
              and after["last_writer_receipt_sha256"] == digest(parent_closed), "P6 after the last writer and streams")
        check((root / "parent_control/worker.stderr.txt").stat().st_size == 0, "no worker stderr is public")
    if scenario in FAULTS:
        check(FAULTS[scenario] in private_reason(root), "exact private failure: " + FAULTS[scenario])
    if scenario in F3_ANOMALIES:
        check(len(h5) == 1 and (root / "first/M_X/f3/truth_closed.json").is_file()
              and not (root / "first/M_X/f3/receipt.json").exists(), "anomaly spent one F3 and has no lawful failure receipt")
        check(not (root / "first/M_X/score").exists(), "F3 anomaly did not start scoring")
    return worker


def verify_normal(root, scenario, worker, check):
    stage = root / "first/M_X"
    gate = load(stage / "f3/f3.json")
    check(gate["version"] == "cl101-ego-scorer-1" and gate["units"] == "mm", "native CL100 gate result")
    verify_hierarchical(gate)
    check(True, "native CL100 hierarchy independently reconstructed from raw rows")
    a1, opened, closed = (load(stage / "f3" / name) for name in ("A1.json", "truth_opened.json", "truth_closed.json"))
    h5_windows = [row for row in worker if row["path"] == "inputs/first_M_X/labels.h5"]
    scenes = [row for row in worker if row["path"].startswith("inputs/first_M_X/scenes/")]
    check(a1["history_only_h5_unopened"] and a1["eval_windows"] == 20 and
          a1["matched_recordings_in_eval_list"] == 19 and a1["matched_vehicle_days_in_eval_list"] == 18
          and gate["truth_windows_read"] == 20 and a1["all_30_scoring_frames_valid"] == 20,
          "A1 matched identity and A2 raw window counts")
    check(scenes and max(row["monotonic_ns"] for row in scenes) < a1["monotonic_ns"]
          < h5_windows[0]["monotonic_ns"] < opened["monotonic_ns"] < closed["monotonic_ns"],
          "actual scene opens precede A1 and first H5 open")
    claims = {digest(path): path.parent for path in (root / "registry").glob("*/claim.json")}
    spending = claims[opened["claim_sha256"]] / "f3_started.json"
    identity = stage / "identity/process.json"
    check(opened["split"] == "dev" and opened["purpose"] == "minimum_usability_gate"
          and opened["registration_sha256"] == a1["registration_sha256"] and opened["spent_sha256"] == digest(spending)
          and os.stat(root / "entry_control/B3.json").st_mtime_ns <= os.stat(identity).st_mtime_ns
          <= os.stat(spending).st_mtime_ns, "B3 and no-label identity precede durable purpose-bound H5 access")
    if scenario == "first_fail":
        check(not gate["minimum_usability_gate"]["passed"] and not (root / "trigger_control").exists()
              and len(h5_windows) == 1 and not (stage / "score").exists(), "first lawful F3 failure never triggers")
        return
    truth_score = load(stage / "score/truth_opened.json")
    score_claim = claims[truth_score["claim_sha256"]]
    score_closed = load(stage / "score/truth_closed.json")
    persisted = load(stage / "score/native/store.persisted.json")
    raw_score = load(stage / "score/native/score.persisted.json")
    check(len(h5_windows) == 2 and truth_score["purpose"] == "scoring" and truth_score["split"] == "dev"
          and truth_score["registration_sha256"] != opened["registration_sha256"]
          and truth_score["spent_sha256"] == digest(score_claim / "execution_started.json"),
          "one H5 handle per purpose with distinct durable registrations")
    check(score_closed["unique_windows"] == score_closed["reads"] == persisted["label_window_reads"] == 20
          and persisted["score_sha256"] == raw_score["sha256"] and persisted["store_sha256"] == digest(stage / "score/native/store.npz")
          and raw_score["scorer_binding"]["mode"] == "original_cl100"
          and raw_score["scorer_binding"] == persisted["scorer_binding"], "native CL131 persistence and buffered native CL169 store")
    a, b = (load(stage / "score" / f"score_scorer_load_{index}.json") for index in (1, 2))
    f3 = load(stage / "f3/f3_scorer_load.json")
    check(a["modules"]["ego_scorer"]["path"] == b["modules"]["ego_scorer"]["path"] == f3["modules"]["ego_scorer"]["path"]
          and a["modules"]["ego_scorer"]["sha256"] == b["modules"]["ego_scorer"]["sha256"] == f3["modules"]["ego_scorer"]["sha256"]
          and a["pid"] == b["pid"] == f3["pid"], "both real import paths share the same locked scorer file and worker")
    t6 = load(stage / "t6/t6.json")
    check(t6["pass"] and t6["max_residual_mm"] <= 1e-6, "native scorer T6 accepted before offline conversion")
    if scenario != "convert":
        check((stage / "reconcile/slice/reconciliation.json").is_file() and (stage / "seal/seal.json").is_file(),
              "native conversion and reconciled receipt precede seal")


def recover_conversion(runtime, root, check):
    arm = root / "inputs/first_M_X"
    native = root / "first/M_X/score/native"
    candidate = load(root / "inputs/first_candidates.json")["M_X"]
    identity = native_identity(candidate)
    registry = AccessLedger(root / "registry")
    for purpose, pin in candidate["authorizations"].items():
        try:
            registry.claim(replace(identity, checkpoint_sha256="a" * 64), pin, purpose)
        except SameArmError as error:
            check("claimed" in str(error), "changed checkpoint/external output cannot re-claim " + purpose)
        else:
            raise AssertionError("a second access was accepted")
    corrected = root / "offline_recovery/features"
    corrected.parent.mkdir()
    shutil.copytree(arm / "features", corrected)
    old = corrected / "MANIFEST.json"
    before = load(old)
    before["x_oi.npy"]["sha256"] = digest(corrected / "x_oi.npy")
    old.write_text(json.dumps(before, sort_keys=True) + "\n", encoding="utf-8")
    files = {"store": native / "store.npz", "actions": native / "score/actions.csv", "windows": native / "score/windows.csv"}
    before = {key: digest(path) for key, path in files.items()}
    convert_and_reconcile(runtime, identity, native, arm / "cache", corrected, load(arm / "metadata.json"),
                          root / "offline_recovery/slice")
    check(before == {key: digest(path) for key, path in files.items()} and
          (root / "offline_recovery/slice/reconciliation.json").is_file(), "offline conversion consumed unchanged persisted sources")


def verify_case(runtime, root, test, result, data, check):
    case = test["case"]
    check(result == test["public"], "expected public result")
    worker = verify_access(root, case, data, check)
    if case in {"pass", "wait", "repeat_fail", "no_support", "mixed", "first_fail", "convert"}:
        verify_normal(root, case, worker, check)
    if case == "convert":
        recover_conversion(runtime, root, check)
    if case == "mixed":
        check(load(root / "entry_control/public_decision.json") == {"append": True},
              "mixed integrity stop preserved original first-pair bit")
        first_failure = load(root / "second/M_X/f3/f3.json")
        check(not first_failure["minimum_usability_gate"]["passed"] and
              "center_gt_trajs_mask[:30]" in private_reason(root, "second/M_Y"), "lawful failure and anomaly are both raw")
    report_path = root / "terminal_report.json"
    if test.get("terminal") is None:
        check(not report_path.exists(), "no terminal report")
        return
    report = load(report_path)
    expected = test["terminal"]
    check(report["provenance"]["second_state"] == expected, "second-pair disposition")
    check(set(report["metrics"]) == set(METRICS), "three metrics reported")
    if expected == "available":
        for metric, rows in report["metrics"].items():
            supports = rows["supports"]
            check(set(supports) == {"first_original", "first_common", "second_common", "pooled"} and
                  all("se_mm" in row["jackknife"] and row["direction_qualified"] is False for row in supports.values()),
                  "four descriptive SE supports: " + metric)
    elif expected == "waiting_start":
        check(all(row["main_statement"]["branch"] == "provisional" for row in report["metrics"].values()),
              "waiting preserves provisional state")
    elif expected == "unavailable":
        check(all(row["main_statement"]["branch"] == "repeat_unavailable" and not row["main_statement"]["direction"]
                  for row in report["metrics"].values()), "lawful unavailability preserves undetermined direction")
        failures = report["provenance"]["second_f3_failures"]["M_Y"]["comparisons"]
        branch = "not_computable" if case == "no_support" else "threshold_not_met"
        check(all(value["kind"] == branch for value in failures.values()), "native comparison kind: " + branch)
        check(not any((root / "second" / arm / "score").exists() for arm in ("M_X", "M_Y")), "second pair did not score")
        if case == "no_support":
            comparisons = load(root / "second/M_Y/f3/f3.json")["minimum_usability_gate"]["comparisons"]
            check(all(value["n_days"] == 1 and not value["computable"] for value in comparisons.values()),
                  "native CL100 reported one vehicle-day without computation")


def run(args):
    os.umask(0o077)
    require(args.plan == PROJECT / "records/acceptance_plan.json" and digest(args.plan) == args.plan_sha,
            "acceptance plan bytes differ")
    plan = load(args.plan)
    actual = interpreter()
    require(PROJECT.parent == TARGET and PROJECT.name == plan["target"]["directory"] and
            actual == plan["target"]["interpreter"] and os.environ.get("CUDA_VISIBLE_DEVICES") == "",
            "target interpreter, host run directory or CPU scope differs")
    require(BINDING_SHA == plan["preflight_binding_sha256"], "original source binding differs")
    runtime, _ = make_runtime()
    from fixtures.bundle import build
    run_root = PROJECT / "records/target_acceptance"
    run_root.mkdir()
    sentinel = run_root / "unadmitted.h5"
    import h5py
    with h5py.File(sentinel, "x") as handle:
        handle.create_group("unadmitted_fixture_group")
    sentinel_sha = digest(sentinel)
    write_once(run_root / "environment.json", dict(stamp(), **actual))
    cases = []
    for test in plan["cases"]:
        case = test["case"]
        root = run_root / case
        status = run_root / (case + ".result.json")
        notes = []

        def check(value, purpose):
            require(value, purpose)
            notes.append(purpose)

        try:
            with (run_root / (case + ".harness.txt")).open("x", encoding="utf-8") as stream:
                with redirect_stdout(stream), redirect_stderr(stream):
                    request = build(runtime, root, case, sentinel)
                    path = root / "request.json"
                    request_sha = write_once(path, request)
                    command = [sys.executable, "-I", "-B", "-X", "utf8", str(PROJECT / "entry.py"), str(path),
                               "--expect-request-sha", request_sha]
                    write_once(root / "harness_launch.json", dict(stamp(), argv=command, request_sha256=request_sha))
                    with (root / "harness.stdout.txt").open("xb") as out, (root / "harness.stderr.txt").open("xb") as err:
                        process = subprocess.run(command, stdin=subprocess.DEVNULL, stdout=out, stderr=err, cwd=PROJECT,
                                                 timeout=plan["target"]["per_case_seconds"], check=False)
                    write_once(root / "harness_exit.json", dict(stamp(), returncode=process.returncode))
                    result = load(root / "harness.stdout.txt")
                    check(process.returncode == (2 if result.get("status") == "integrity_stop" else 0)
                          and (root / "harness.stderr.txt").stat().st_size == 0, "normal entry rc and public stream")
                    verify_case(runtime, root, test, result, actual, check)
                    check(digest(sentinel) == sentinel_sha, "generation-only outside sentinel unchanged")
            row = {"case": case, "result": "PASS", "checks": notes}
        except Exception:
            with (run_root / (case + ".first_failure.txt")).open("x", encoding="utf-8") as stream:
                traceback.print_exc(file=stream)
            row = {"case": case, "result": "FAIL", "checks": notes}
        write_once(status, row)
        cases.append(row)
        print(f"{case} {row['result']} {len(notes)}", flush=True)
        if case == "pass" and row["result"] == "FAIL":
            break
    succeeded = len(cases) == len(plan["cases"]) and all(row["result"] == "PASS" for row in cases)
    if succeeded:
        first_pairs = ("pass", "wait", "repeat_fail", "no_support", "mixed")
        hashes = {case: digest(run_root / case / "first_pair_intervals.json") for case in first_pairs}
        succeeded = len(set(hashes.values())) == 1
        write_once(run_root / "first_pair_invariance.json", {"first_interval_sha256": hashes, "same": succeeded})
    write_once(run_root / "summary.json", dict(stamp(), pass_=succeeded, plan_sha256=args.plan_sha,
               planned=len(plan["cases"]), completed=len(cases), case_results=cases))
    return 0 if succeeded else 2


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plan", type=Path, required=True)
    parser.add_argument("--plan-sha", required=True)
    sys.exit(run(parser.parse_args()))
