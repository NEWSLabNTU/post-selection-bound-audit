"""Local deterministic worker-path diagnostic. No target host or numeric acceptance."""
import argparse
import ast
from contextlib import redirect_stderr
from dataclasses import asdict
import json
import os
from pathlib import Path
import sys
import traceback
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
import formal_contract as contract
import formal_phases as phases
import formal_recovery as recovery
from amendment01 import evidence, workflow
from amendment01.common import digest, load, object_digest, write_once
from amendment01.same_arm import AccessLedger

CASES = {
    "normal_pending": (0, "pending", 0),
    "recover": (0, "pass", 1),
    "broken_formal_decision": (2, "integrity_stop", 0),
    "wrong_arm": (2, "integrity_stop", 0),
    "changed_claim_seed": (2, "integrity_stop", 0),
    "changed_run": (2, "integrity_stop", 0),
    "changed_store": (2, "integrity_stop", 0),
    "changed_score_receipt": (2, "integrity_stop", 0),
    "changed_spent_state": (2, "integrity_stop", 0),
    "wrong_source_root": (2, "integrity_stop", 0),
    "bad_failure_record": (2, "integrity_stop", 0),
    "writer_not_closed": (2, "integrity_stop", 0),
    "failed_prerequisite_receipt": (2, "integrity_stop", 0),
    "stale_failure_pin": (2, "integrity_stop", 0),
    "post_recovery_formal_decision": (2, "integrity_stop", 0),
}
REFUSALS = {
    "broken_formal_decision": "stage artifact escaped the restricted root",
    "wrong_arm": "operation names a different run",
    "changed_claim_seed": "original scoring consumption differs",
    "changed_run": "operation names a different run",
    "changed_store": "persisted score/store proof differs",
    "changed_score_receipt": "persisted score/store proof differs",
    "changed_spent_state": "original scoring consumption differs",
    "wrong_source_root": "recovery path differs: store",
    "bad_failure_record": "captured failure is not the original post-score conversion",
    "writer_not_closed": "captured failure is not the original post-score conversion",
    "failed_prerequisite_receipt": "existing stage evidence is damaged or inconsistent",
    "stale_failure_pin": "pinned bytes differ",
    "post_recovery_formal_decision": "stage artifact escaped the restricted root",
}


def apin(path):
    return {"path": str(path), "sha256": digest(path)}


def record(root, name, value):
    path = root / name
    write_once(path, value)
    return apin(path)


def replace_draft(path, value):
    path.write_text(json.dumps(value, sort_keys=True) + "\n", encoding="utf-8")


def production_work():
    source = ROOT / "production_entry.py"
    node, = [node for node in ast.parse(source.read_bytes()).body if isinstance(node, ast.FunctionDef) and node.name == "work"]
    values = dict(os=os, traceback=traceback, real=contract.real, check=contract.check,
                  json_pin=contract.json_pin, environment=lambda _: {"generated_test_boundary": True})
    exec(compile(ast.Module(body=[node], type_ignores=[]), str(source), "exec"), values)
    return values["work"]


def fixture(root, case, modules):
    output, ctrl, registry, history = (root / name for name in ("output", "control", "registry", "history"))
    for folder in (output, ctrl, registry, history):
        folder.mkdir(parents=True)
    source = {name: {"arm": name, "seed": 20261007, "epoch": 100, "native_run_id": "lab_" + name,
                     "checkpoint_sha256": "a" * 64 if name == "M_X" else "c" * 64,
                     "cut_sha256": "b" * 64, "recipe_sha256": "c" * 64, "expected_windows": 1, "access_registry": str(registry),
                     "authorizations": {"minimum_usability_gate": "d" * 64, "scoring": "e" * 64}}
              for name in evidence.ARMS}
    selection = {name: dict(part, seed=20261008, native_run_id="lab_2_" + name, checkpoint_sha256=None)
                 for name, part in source.items()}
    meta = {name: record(ctrl, name + ".json", {}) for name in ("authority", "roster", "identity_fields")}
    values = {"features/MANIFEST.json": {}, "cache/HEADER.json": {}, "cache/WINDOWS.jsonl": {"window_id": "fixture"},
              "metadata.json": {"fixture": {}}}
    pins = {name: record(history, name, value)["sha256"] for name, value in values.items()}
    index = record(ctrl, "history.json", pins)
    b3 = record(ctrl, "generated_b3.json", {"generated": True})
    plan = record(ctrl, "pair_plan.json", {"first": source, "second": selection})
    implementation = object_digest(modules)
    inputs = object_digest({"experiment_id": "fixture", "data": meta, "b3": b3,
                            "label_free_first": {name: index for name in evidence.ARMS}})
    pre = {"schema": "cl417-preaccess-v1", "plan_sha256": plan["sha256"],
           "first_candidates_sha256": object_digest(source), "inputs_sha256": inputs,
           "implementation_sha256": implementation, "data_sha256": object_digest(meta)}
    preaccess = record(ctrl, "preaccess.json", pre)
    record(output, "preaccess.json", pre)
    site = {"experiment_id": "fixture", "fixed_registry": str(registry), "input_roots": [str(history)],
            "experiment": record(ctrl, "experiment.json",
              {"first": {name: {"candidate": part, "label_free_index": index, "label_free_root": str(history)}
                         for name, part in source.items()},
               "pair_plan": plan, "experiment_id": "fixture", "implementation_sha256": implementation,
               "preaccess": preaccess, "inputs_sha256": inputs, "data": meta, "b3": b3})}
    producer = workflow.Producer(output, "first", source, implementation, inputs, workflow.pin(output, output / "preaccess.json"),
                                 {"path": "formal_phases.py", "sha256": digest(ROOT / "formal_phases.py")})
    for name, candidate in source.items():
        def identity(out):
            write_once(out / "identity.json", {"candidate": candidate, "epoch": 100, "checks":
                       {k: "pass" for k in ("T1", "T2", "T3", "T4", "T5", "permutation", "batch_flip")}})
            return {"identity_acceptance": out / "identity.json"}, {"epoch": 100, "label_free_checks": "pass"}

        def f3(out):
            write_once(out / "f3.json", {"minimum_usability_gate": {"passed": True, "comparisons": {
                  key: {"computable": True, "mean_mm": -1.0, "upper_mm": -0.5, "passed": True}
                  for key in ("top1_vs_cv", "minade6_vs_k6")}}})
            return {"f3_result": out / "f3.json"}, {"support": "development_matched"}

        producer.stage(name, "identity", identity)
        producer.stage(name, "f3", f3)

    arm = "M_X"
    ident = phases.native_identity(source[arm])
    score_dir = output / "first" / arm / "score/native"
    registry_claim = AccessLedger(registry).claim(ident, source[arm]["authorizations"]["scoring"])

    def score(out):
        registry_claim.start(score_dir)
        records = {"score/windows.csv": b"generated,csv\n", "score/actions.csv": b"generated,actions\n",
                   "score/SUMMARY.json": b'{"windows":1,"scorable":1}\n', "store.npz": b"generated store bytes"}
        for name, data in records.items():
            path = score_dir / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
        scores = {Path(name).name: digest(score_dir / name) for name in records if name.startswith("score/")}
        binding = {"mode": "original_cl100"}
        first = {"identity": asdict(ident), "sha256": scores, "access_key": registry_claim.key,
                 "scorer_binding": binding}
        store = {"identity": asdict(ident), "score_sha256": scores, "access_key": registry_claim.key,
                 "store_sha256": digest(score_dir / "store.npz"), "status": "score_store_persisted",
                 "scorer_binding": binding, "label_window_reads": 1}
        record(score_dir, "score.persisted.json", first)
        record(score_dir, "store.persisted.json", store)
        record(registry_claim.path, "score_store_completed.json", store)
        record(out, "truth_closed.json", {"stage": "native_h5_closed", "purpose": "scoring",
               "opened_handles": 1, "reads": 1, "unique_windows": 1, "fields": contract.FIELDS})
        return {"score_actions": score_dir / "score/actions.csv", "score_windows": score_dir / "score/windows.csv",
                "score_summary": score_dir / "score/SUMMARY.json", "store_persisted": score_dir / "store.persisted.json",
                "truth_closed": out / "truth_closed.json"}, {}

    def t6(out):
        record(out, "t6.json", {"pass": True, "checked_windows": 1, "max_residual_mm": 0})
        return {"t6_result": out / "t6.json"}, {}

    producer.stage(arm, "score", score)
    producer.stage(arm, "t6", t6)
    prefix = producer.pins[arm].copy()
    operation_id = "scoring_original"
    previous = output / "operations" / operation_id
    previous.mkdir(parents=True)
    (previous / "stdout.txt").write_text("", encoding="utf-8")
    (previous / "stderr.txt").write_text("Generated conversion failure\n", encoding="utf-8")
    failed = output / "first" / arm / "reconcile"
    if case != "normal_pending":
        def fail_after_score(out):
            (out / "partial.txt").write_text("Generated partial conversion", encoding="utf-8")
            raise ValueError("generated failure after real Producer.stage entered conversion")

        try:
            producer.stage(arm, "reconcile", fail_after_score)
        except ValueError as exc:
            if str(exc) != "private stage execution failed":
                raise
        else:
            raise AssertionError("injected conversion failure did not occur")
    record(previous, "closed.json", {"writer_pid": os.getpid(), "writers_closed": True, "status": 2,
           "closed_at_utc": workflow.now(), "stdout_sha256": digest(previous / "stdout.txt"),
           "stderr_sha256": digest(previous / "stderr.txt")})
    persisted = {role: apin(score_dir / rel) for role, rel in recovery.PERSISTED_FILES.items()}
    events = {"claim": "claim.json", "started": "execution_started.json", "completed": "score_store_completed.json"}
    failure = {"process": failed / "process.json", "stdout": failed / "process_streams/stdout.txt",
               "stderr": failed / "process_streams/stderr.txt", "closed": previous / "closed.json",
               "operation_stdout": previous / "stdout.txt", "operation_stderr": previous / "stderr.txt"}
    if case == "changed_claim_seed":
        changed = load(registry_claim.path / "claim.json")
        changed["identity"]["seed"] = 20261008
        replace_draft(registry_claim.path / "claim.json", changed)
    if case == "changed_store":
        (score_dir / "store.npz").write_bytes(b"modified fixture")
        persisted["store"] = apin(score_dir / "store.npz")
    if case == "changed_score_receipt":
        row = load(score_dir / "score.persisted.json")
        row["identity"]["checkpoint_sha256"] = "0" * 64
        replace_draft(score_dir / "score.persisted.json", row)
        persisted["score_receipt"] = apin(score_dir / "score.persisted.json")
    if case == "changed_spent_state":
        row = load(registry_claim.path / "execution_started.json")
        row["state"] = "unspent"
        replace_draft(registry_claim.path / "execution_started.json", row)
    if case == "wrong_source_root":
        other = root / "other.npz"
        other.write_bytes((score_dir / "store.npz").read_bytes())
        persisted["store"] = apin(other)
    if case == "bad_failure_record":
        row = load(failure["process"])
        row["previous_receipt"]["sha256"] = "0" * 64
        replace_draft(failure["process"], row)
    if case == "writer_not_closed":
        row = load(failure["closed"])
        row["writers_closed"] = False
        replace_draft(failure["closed"], row)
    if case == "failed_prerequisite_receipt":
        row = load(output / prefix["t6"]["path"])
        row["status"] = "fail"
        replace_draft(output / prefix["t6"]["path"], row)
        prefix["t6"] = workflow.pin(output, output / prefix["t6"]["path"])
    fault = {role: apin(path) for role, path in failure.items() if path.exists()}
    if case == "stale_failure_pin":
        fault["stderr"]["sha256"] = "0" * 64
    op = {"operation_id": "attempt", "phase": "offline_reconcile", "pair": "first",
          "arm": "M_Y" if case == "wrong_arm" else arm,
          "native_run_id": "other_run" if case == "changed_run" else ident.native_run_id,
          "persisted": persisted,
          "recovery_evidence": {"failed_operation_id": operation_id, "prefix_receipts": prefix, "failure_files": fault,
                                "registry_files": {role: apin(registry_claim.path / file) for role, file in events.items()}}}
    if case in ("normal_pending", "broken_formal_decision"):
        op["phase"] = "decision"
    return output, ctrl, registry, site, op, tuple(score_dir / file for file in recovery.PERSISTED_FILES.values()) + tuple(
        registry_claim.path / name for name in events.values()) + tuple(path for path in failure.values() if path.exists())


def invoke(work, modules, operation, output, ctrl, registry, site):
    path = output / "operations" / operation["operation_id"]
    path.mkdir()
    args = SimpleNamespace(operation_sha=object_digest(operation), site_sha=object_digest(site), source_lock_sha="f" * 64)
    args.parent_sha = record(path, "parent.json", {"parent_pid": os.getppid(), "operation_sha256": args.operation_sha,
        "site_sha256": args.site_sha, "source_lock_sha256": args.source_lock_sha})["sha256"]
    with (path / "diagnostic.stderr.txt").open("x", encoding="utf-8") as stream, redirect_stderr(stream):
        rc = work(args, site, operation, ctrl, output, registry, modules)
    result = load(path / "result.json") if rc == 0 else {"status": "integrity_stop"}
    return rc, result["status"]


def main(args):
    plan = load(args.plan)
    if digest(args.plan) != args.plan_sha or plan["cases"] != {key: list(val) for key, val in CASES.items()} or plan["refusals"] != REFUSALS:
        raise ValueError("diagnostic plan differs")
    modules = {Path(key).name: digest(ROOT / key) for key in load(ROOT / "records/baseline.json")["copies"]
               if key.startswith("amendment01/")}
    case_root = ROOT / "records/diagnostic_r1"
    case_root.mkdir()
    original_real = contract.real

    def fixture_real(path, directory=False, readonly=False):
        path = Path(path)
        if readonly and not path.is_relative_to(case_root):
            raise AssertionError("readonly projection does not belong to generated fixture")
        return original_real(path, directory=directory, readonly=False)

    contract.real = phases.real = fixture_real
    phases.baseline = lambda _: (None, None)
    work = production_work()
    for case, expected in CASES.items():
        calls = []
        output, ctrl, registry, site, op, protected = fixture(case_root / case, case, modules)
        before = {str(path): digest(path) for path in protected}

        def offline_leaf(runtime, ident, native, cache, features, metadata, out):
            calls.append((ident.native_run_id, str(native), str(out)))
            out.mkdir()
            result = {"status": "pass", "windows": 1, "generated_leaf": True}
            write_once(out / "reconciliation.json", result)
            return result

        def prohibited(*args, **kwargs):
            raise AssertionError("one-shot accessor reached during local recovery diagnostic")

        recovery.make_runtime = lambda: (SimpleNamespace(converter_common=SimpleNamespace(BINDING_FILES=())), {})
        recovery.convert_and_reconcile = offline_leaf
        real_claim = AccessLedger.claim
        AccessLedger.claim = prohibited
        phases.ProductionTruth = prohibited
        try:
            if case == "post_recovery_formal_decision":
                if invoke(work, modules, op, output, ctrl, registry, site) != (0, "pass"):
                    raise AssertionError("preceding generated recovery failed")
                calls.clear()
                op = dict(op, operation_id="decision_after_recovery", phase="decision")
            observed = (*invoke(work, modules, op, output, ctrl, registry, site), len(calls))
        finally:
            AccessLedger.claim = real_claim
        stable = before == {str(path): digest(path) for path in protected}
        no_formal = not any((output / name).exists() for name in ("trigger_control", "terminal_report.json", "P6_FINAL_CLOSED.json"))
        reason = REFUSALS.get(case)
        if reason:
            trace = output / "operations" / op["operation_id"] / "diagnostic.stderr.txt"
            if reason not in trace.read_text(encoding="utf-8"):
                raise AssertionError(f"{case}: expected refusal {reason}, see {trace}")
        if expected[2] == 1:
            handoff = load(output / "operations/attempt/recovery_review.json")
            if (handoff["status"], handoff["formal_consumable"], handoff["publishable"]) != ("review_pending", False, False):
                raise AssertionError("generated recovery crossed formal boundary")
        print(f"{case} observed={observed} expected={expected} preserved={stable} no_formal_outputs={no_formal}", flush=True)
        if observed != expected or not stable or not no_formal:
            raise AssertionError(case)
    print("LOCAL_CONTROL_FLOW_PASS cases=15 substituted=host_readonly_check,environment,offline_numeric_leaf generated_only=yes")


if __name__ == "__main__":
    parse = argparse.ArgumentParser(description=__doc__)
    parse.add_argument("--plan", type=Path, required=True)
    parse.add_argument("--plan-sha", required=True)
    main(parse.parse_args())
