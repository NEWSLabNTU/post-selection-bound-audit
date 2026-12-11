"""Native evaluator worker: admitted provider, ordered receipts and FIX02 disposition."""
from dataclasses import asdict
from datetime import datetime, timezone
import importlib.util
import hashlib
import json
import marshal
import os
from pathlib import Path
import sys
import time
import traceback

import numpy as np

from . import coordinator, evidence, publication, reporting, second_pair
from .common import digest, load, object_digest, require, write_once
from .native_inputs import InputInventory, MODE, PROJECT
from .native_provider import BINDING_SHA, NativeProvider, NativeTruth, stamp
from .private_io import private_streams
from .release import AMENDMENT, CONFIRMATION, DISPATCH, pinned_file, verify_implementation
from .same_arm import AccessLedger, ArmIdentity, convert_and_reconcile
from .sources import baseline
from .statistics import support_statistics


def now():
    return datetime.now(timezone.utc).isoformat()


def pin(root, path):
    path = Path(path)
    require(path.resolve().is_relative_to(root) and not path.is_symlink() and path.is_file(),
            "stage artifact escaped the restricted root")
    return {"path": path.relative_to(root).as_posix(), "sha256": digest(path)}


class Producer:
    def __init__(self, root, name, candidates, implementation, inputs, preaccess, provider_pin):
        self.root, self.name, self.candidates = root, name, candidates
        self.implementation, self.inputs = implementation, inputs
        self.preaccess, self.provider_pin = preaccess, provider_pin
        self.pins = {arm: {} for arm in evidence.ARMS}

    def stage(self, arm, stage, operation):
        candidate = self.candidates[arm]
        existing = self.pins[arm]
        index = evidence.STAGES.index(stage)
        require(tuple(existing) == evidence.STAGES[:index], "cannot skip a stage before executing the next")
        if stage != "identity":
            prior = load(pinned_file(self.root, existing[evidence.STAGES[index - 1]]))
            require(prior["status"] == "pass", "prior stage has not passed")
            state = evidence.verify_pair(self.root, self.candidates, self.pins, self.implementation, self.inputs,
                                         expected_seed=candidate["seed"])
            require(state.state != "integrity_stop", "existing producer evidence is damaged")
        destination = self.root / self.name / arm / stage
        destination.mkdir(parents=True)
        started, ticks = now(), time.monotonic_ns()
        rc, failure = 0, None
        result, additions = {}, {}
        with private_streams(destination / "process_streams"):
            try:
                result, additions = operation(destination)
            except Exception:
                rc, failure = 1, "private stage execution failed"
                traceback.print_exc()
        process = dict(rc=rc, candidate=candidate, purpose=evidence.PURPOSES[stage],
                       implementation_sha256=self.implementation, inputs_sha256=self.inputs,
                       provider=self.provider_pin, producer=__name__ + ":Producer.stage", stage=stage,
                       pid=os.getpid(), producer_source_sha256=digest(__file__),
                       operation_bytecode_sha256=hashlib.sha256(marshal.dumps(operation.__code__)).hexdigest(),
                       started_at=started, ended_at=now(), started_monotonic_ns=ticks,
                       ended_monotonic_ns=time.monotonic_ns(), previous_receipt=existing.get(evidence.STAGES[index - 1]) if index else None,
                       stdout_sha256=digest(destination / "process_streams/stdout.txt"),
                       stderr_sha256=digest(destination / "process_streams/stderr.txt"))
        write_once(destination / "process.json", process)
        if failure:
            raise ValueError(failure)
        artifacts = {key: pin(self.root, path) for key, path in result.items()}
        artifacts.update(raw_process=pin(self.root, destination / "process.json"),
                         stdout=pin(self.root, destination / "process_streams/stdout.txt"),
                         stderr=pin(self.root, destination / "process_streams/stderr.txt"))
        if stage == "identity":
            artifacts["preaccess"] = self.preaccess
        status = "fail" if stage == "f3" and not load(result["f3_result"])["minimum_usability_gate"]["passed"] else "pass"
        receipt = dict(schema="cl417-arm-receipt-v1", stage=stage, candidate=candidate,
                       purpose=evidence.PURPOSES[stage], status=status, implementation_sha256=self.implementation,
                       inputs_sha256=self.inputs, numpy=np.__version__, arithmetic=evidence.ARITHMETIC,
                       previous_sha256=existing[evidence.STAGES[index - 1]]["sha256"] if index else None,
                       created_at=now(), artifacts=artifacts, **additions)
        evidence.verify_stage(stage, receipt, {key: self.root / value["path"] for key, value in artifacts.items()},
                              candidate["expected_windows"])
        write_once(destination / "receipt.json", receipt)
        existing[stage] = pin(self.root, destination / "receipt.json")
        return receipt


def produce_pair(root, name, candidates, descriptors, request, provider, runtime, audit,
                 implementation, inputs_sha, inventory, *, activation=None):
    seed = 20261007 if name == "first" else 20261008
    require(tuple(candidates) == evidence.ARMS and all(c["seed"] == seed for c in candidates.values()),
            "the pair has the wrong registered role")
    registry = AccessLedger(request["registry"])
    require(registry.root == root / "registry", "registry identity differs from the preaccess root")
    producer = Producer(root, name, candidates, implementation, inputs_sha, request["preaccess"], request["provider"])
    require(set(descriptors) == set(evidence.ARMS), "native arm descriptors differ")
    files = {arm: inventory.arm_files(descriptors[arm], name, arm) for arm in evidence.ARMS}
    for arm in evidence.ARMS:
        candidate, source = candidates[arm], files[arm]
        require(candidate["access_registry"] == str(registry.root) and digest(source["checkpoint"]) == candidate["checkpoint_sha256"],
                "checkpoint or access registry changed")
        if activation is not None:
            second_pair.verify_activation(activation, candidate)

        def identity_operation(out):
            proof = provider.label_free(candidate, source)
            write_once(out / "identity.json", proof)
            return {"identity_acceptance": out / "identity.json"}, dict(epoch=100, label_free_checks="pass")

        producer.stage(arm, "identity", identity_operation)
        identity = ArmIdentity(**{key: candidate[key] for key in ("arm", "seed", "native_run_id", "checkpoint_sha256")})

        def f3_operation(out):
            coordinator.run_f3_after_audit(identity, registry, candidate["authorizations"]["minimum_usability_gate"],
                audit, candidate, lambda a1: provider.f3(candidate, source, out, a1), out / "f3.json", activation=activation,
                evidence_root=root, identity_pin=producer.pins[arm]["identity"],
                implementation_sha256=implementation, inputs_sha256=inputs_sha,
                prepare_gate=lambda: provider.a1(candidate, source, out))
            return {role: out / filename for role, filename in (
                ("f3_result", "f3.json"), ("a1", "A1.json"), ("f3_load", "f3_scorer_load.json"),
                ("truth_opened", "truth_opened.json"), ("truth_closed", "truth_closed.json"))}, dict(support="development_matched")

        producer.stage(arm, "f3", f3_operation)
    if any(load(pinned_file(root, producer.pins[arm]["f3"]))["status"] != "pass" for arm in evidence.ARMS):
        return producer.pins
    for arm in evidence.ARMS:
        candidate, source = candidates[arm], files[arm]
        identity = ArmIdentity(**{key: candidate[key] for key in ("arm", "seed", "native_run_id", "checkpoint_sha256")})
        scoring_path = root / name / arm / "score/native"

        def score_operation(out):
            f3 = coordinator.approve_f3(root, producer.pins[arm], candidate, implementation, inputs_sha)
            unlock = provider.authorize(candidate, "scoring", source)
            provider.with_score_output(out)
            coordinator.score_after_audit(runtime, identity, registry, candidate["authorizations"]["scoring"], audit, f3,
                source["ledger"], source["cache"], provider.scorer_dir,
                lambda: NativeTruth(provider, candidate, source, "scoring", unlock, out), scoring_path, activation=activation)
            require(provider.score_loads == 2, "registered native score/store did not load the pinned scorer twice")
            return {"score_summary": scoring_path / "score/SUMMARY.json", "score_actions": scoring_path / "score/actions.csv",
                    "score_windows": scoring_path / "score/windows.csv", "score_persisted": scoring_path / "score.persisted.json",
                    "store_persisted": scoring_path / "store.persisted.json", "store": scoring_path / "store.npz",
                    "truth_opened": out / "truth_opened.json", "truth_closed": out / "truth_closed.json",
                    "score_load_for_store": out / "score_scorer_load_1.json",
                    "score_load_for_scoring": out / "score_scorer_load_2.json"}, {}

        producer.stage(arm, "score", score_operation)

        def t6_operation(out):
            values = runtime.metrics.same_arm_extract(scoring_path / "score/windows.csv", scoring_path / "score/actions.csv", load(source["metadata"]))
            import csv
            with (scoring_path / "score/windows.csv").open(encoding="utf-8", newline="") as handle:
                windows = list(csv.DictReader(handle))
            residual = max(abs(float(row["T6_max_abs_mm"])) for row in windows if row["scorable"] == "True")
            proof = dict(pass_=residual <= runtime.metrics.T6_TOL, checked_windows=len(values), max_residual_mm=residual,
                         actions_sha256=digest(scoring_path / "score/actions.csv"), windows_sha256=digest(scoring_path / "score/windows.csv"))
            proof["pass"] = proof.pop("pass_")
            write_once(out / "t6.json", proof)
            return {"t6_result": out / "t6.json"}, {}

        producer.stage(arm, "t6", t6_operation)

        def reconcile_operation(out):
            convert_and_reconcile(runtime, identity, scoring_path, source["cache"], source["features"], load(source["metadata"]), out / "slice")
            return {"reconciliation": out / "slice/reconciliation.json", "per_window": out / "slice/window_metrics.json",
                    "slice_header": out / "slice/HEADER.json"}, {}

        producer.stage(arm, "reconcile", reconcile_operation)

        def seal_operation(out):
            references = {key: value["sha256"] for key, value in producer.pins[arm].items()}
            sha = write_once(out / "payload.json", dict(stages=references, candidate=candidate, implementation_sha256=implementation,
                                                        inputs_sha256=inputs_sha, preaccess=request["preaccess"]))
            write_once(out / "seal.json", dict(state="sealed", payload_sha256=sha))
            return {"sealed_payload": out / "payload.json", "seal_record": out / "seal.json"}, \
                   dict(sealed_payload_sha256=sha, gate_receipts=references)

        producer.stage(arm, "seal", seal_operation)
    return producer.pins


def verified_systems(root, candidates, pins, implementation, inputs, seed):
    state = evidence.verify_pair(root, candidates, pins, implementation, inputs, expected_seed=seed)
    if state.state != "ready":
        return state, []
    result = []
    for arm in evidence.ARMS:
        receipt = load(pinned_file(root, pins[arm]["reconcile"]))
        result.append(load(pinned_file(root, receipt["artifacts"]["per_window"])))
    return state, result


def observed_second_state(root, request, plan):
    observation = load(pinned_file(root, request["second_observation"]))
    require(observation.get("schema") == "cl417-synthetic-run-observation-v1"
            and set(observation["runs"]) == set(evidence.ARMS), "second run observation missing")
    states = []
    for arm in evidence.ARMS:
        row, selected = observation["runs"][arm], plan["second"][arm]
        require(row["native_run_id"] == selected["native_run_id"] and row["seed"] == 20261008
                and type(row["epoch_completed"]) is int and row["epoch_completed"] < 100,
                "second observation belongs to another candidate")
        require(row["state"] in {"waiting", "interrupted"}, "unknown second process state")
        states.append(row["state"])
    if "interrupted" in states:
        require(plan.get("recovery_policy") == {"allow_resume": False}, "lawful completion is not established unavailable")
        disposition = second_pair.incident(identity_known=True, access_known=True, recovery_authorized=False,
                                            run_matches=True, checkpoint_matches=False)
        require(disposition["state"] == "established_unavailable", "interruption is not final")
        return "unavailable", "bound_run_interrupted_without_preaccess_recovery_permission"
    return "waiting_start", None


def execute(root, request):
    require(set(request) == {"root", "mode", "implementation_files", "workspace", "provider", "inventory", "data", "plan",
                             "preaccess", "first_candidates", "second_candidates", "arm_files", "historical_entries", "registry",
                             "second_observation", "profile", "model_fixture", "p6_baseline"},
            "request has unregistered decision or stage-state fields")
    require(request.get("mode") == MODE and request["root"] == str(root), "request is not the bound local rehearsal")
    require(request["workspace"] == str(PROJECT / "upstream") and request["registry"] == str(root / "registry"),
            "staged source or fixed registry differs")
    require(request.get("profile") == dict(amendment_sha256=AMENDMENT, confirmation_sha256=CONFIRMATION,
                                          dispatch_sha256=DISPATCH, s3=True), "confirmed profile differs")
    implementation = verify_implementation(request["implementation_files"])
    inventory = InputInventory(root, request["inventory"])
    data = {name: load(inventory.ref(ref)) for name, ref in request["data"].items()}
    require(set(data) == {"authority", "roster", "identity_fields", "known_city_days", "exclusion_hits", "official_systems"},
            "registered report input set incomplete")
    data_sha = object_digest({name: ref["sha256"] for name, ref in request["data"].items()})
    first_candidates = load(inventory.ref(request["first_candidates"]))
    inventory.ref(request["plan"])
    inventory.ref(request["preaccess"])
    plan, commitment = second_pair.verify_preaccess(root, request["plan"], request["preaccess"], first_candidates, implementation, data_sha)
    require(commitment.get("provider_sha256") == request["provider"]["sha256"]
            and commitment.get("model_fixture_sha256") == request["model_fixture"]["sha256"]
            and commitment.get("source_binding_sha256") == BINDING_SHA, "provider or dependency was not prebound before access")
    inputs_sha = object_digest(dict(data_sha256=data_sha, inventory_sha256=request["inventory"]["sha256"],
                                   plan_sha256=request["plan"]["sha256"], preaccess_sha256=request["preaccess"]["sha256"],
                                   provider_sha256=request["provider"]["sha256"], model_fixture_sha256=request["model_fixture"]["sha256"],
                                   source_binding_sha256=BINDING_SHA))
    require(request["provider"]["path"] == "amendment01/native_provider.py"
            and request["provider"]["sha256"] == request["implementation_files"]["native_provider.py"],
            "native provider is not the locked implementation")
    pinned_file(PROJECT, request["provider"])
    require(request["model_fixture"]["path"] == "fixtures/model_forward.py", "model boundary is not the local forward fixture")
    model_file = pinned_file(PROJECT, request["model_fixture"])
    spec = importlib.util.spec_from_file_location("cl770_local_model_boundary", model_file)
    model = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(model)
    descriptors = load(inventory.ref(request["arm_files"]))
    require(set(descriptors) == {"20261007", "20261008"}, "candidate sets differ")
    for seed, heading in (("20261007", "first"), ("20261008", "second")):
        for arm, descriptor in descriptors[seed].items():
            require(arm in evidence.ARMS, "unknown arm")
            inventory.arm_files(descriptor, heading, arm)
    if request["second_candidates"] is not None:
        inventory.ref(request["second_candidates"])
    inventory.ref(request["second_observation"])
    provider = NativeProvider(root, inventory, implementation, model.ForwardFixture)
    runtime = provider.runtime
    import h5py
    packages = {name: {"origin": str(Path(module.__file__).resolve()),
                       "sha256": digest(Path(module.__file__).resolve()), "version": module.__version__}
                for name, module in (("numpy", np), ("h5py", h5py))}
    write_once(root / "entry_control/native_load.json", dict(stamp(), provider=request["provider"],
               model_fixture=request["model_fixture"], implementation_sha256=implementation, source_binding_sha256=BINDING_SHA,
               modules=provider.loaded, numpy=np.__version__, packages=packages,
               interpreter=sys.executable, interpreter_sha256=digest(Path(sys.executable).resolve()),
               isolated=sys.flags.isolated, runtime_mode=MODE))
    historical = load(inventory.ref(request["historical_entries"]))
    # Historical source paths are also prebound files under this restricted root.
    for row in historical:
        for key in ("windows", "actions", "features", "slice"):
            path = Path(row[key])
            require(path.is_absolute() and path.is_relative_to(root / "inputs/historical"),
                    "B3 source escaped the generated history")
            if key in {"windows", "actions"}:
                inventory.file(path.relative_to(root).as_posix())
            else:
                inventory.check_tree(path)
    audit = coordinator.audit_historical(runtime, historical, root / "entry_control/B3.json")
    pins = produce_pair(root, "first", first_candidates, descriptors["20261007"], request, provider, runtime, audit,
                        implementation, inputs_sha, inventory)
    first_index_path = root / "first_pair_index.json"
    write_once(first_index_path, pins)
    first_index = pin(root, first_index_path)
    state, systems = verified_systems(root, first_candidates, pins, implementation, inputs_sha, 20261007)
    write_once(root / "entry_control/first_status.json", asdict(state))
    if state.state != "ready":
        return publication.status(state.state)
    d5, reports_module = baseline(request["workspace"])
    stats = support_statistics(systems, data["authority"], data["roster"], data["identity_fields"], d5)
    intervals = {q: stats[q]["first_original"]["bands"]["e"] for q in ("J", "H", "Hdel")}
    write_once(root / "first_pair_statistics.json", stats)
    write_once(root / "first_pair_intervals.json", intervals)
    experiment = dict(plan_sha256=request["plan"]["sha256"], preaccess_sha256=request["preaccess"]["sha256"],
                      first_candidates_sha256=object_digest(first_candidates))
    answer = publication.evaluate(root, first_candidates, pins, implementation, inputs_sha,
             pin(root, root / "first_pair_intervals.json"), write_once, experiment_binding=experiment, first_pair_index=first_index)
    if set(answer) != {"append"}:
        return answer
    # This is the only pre-terminal scientific publication, before observing the second pair.
    write_once(root / "entry_control/public_decision.json", answer)
    second_state, unavailable_reason, second_pins = "unused", None, None
    second_f3_failures = {}
    if answer["append"]:
        decision_pin, seal_pin = (pin(root, root / "trigger_control" / name) for name in ("decision.json", "seal.json"))
        activation = second_pair.SecondPairActivation(root, decision_pin, seal_pin, load(root / "trigger_control/decision.json")["binding_sha256"],
                                                      root / request["plan"]["path"], request["plan"]["sha256"], request["preaccess"])
        second_pair.verify_activation(activation)
        if request.get("second_candidates") is None:
            second_state, unavailable_reason = observed_second_state(root, request, plan)
        else:
            candidates = load(pinned_file(root, request["second_candidates"]))
            second_pins = produce_pair(root, "second", candidates, descriptors["20261008"], request, provider, runtime,
                                       audit, implementation, inputs_sha, inventory, activation=activation)
            write_once(root / "second_pair_index.json", second_pins)
            checked, second_systems = verified_systems(root, candidates, second_pins, implementation, inputs_sha, 20261008)
            write_once(root / "entry_control/second_status.json", asdict(checked))
            if checked.state == "integrity_stop":
                return publication.status("integrity_stop")
            if checked.state == "ready":
                second_state = "available"
                systems += second_systems
            elif checked.f3_failures:
                second_state = "unavailable"
                second_f3_failures = checked.f3_failures
                reasons = []
                for arm, failed in sorted(second_f3_failures.items()):
                    comparisons = "、".join(f"{name} {value['reason']}" for name, value in sorted(failed["comparisons"].items()))
                    reasons.append(f"{arm}（{comparisons}）")
                unavailable_reason = "固定第二对 F3 未通过，" + "、".join(reasons)
            else:
                second_state = "acceptance"
    # Reverify the actual first evidence and trigger after all downstream work.
    require(verified_systems(root, first_candidates, pins, implementation, inputs_sha, 20261007)[0].state == "ready",
            "first evidence changed before terminal consumption")
    require(publication.publish(root, pin(root, root / "trigger_control/decision.json"), pin(root, root / "trigger_control/seal.json"),
                                load(root / "trigger_control/decision.json")["binding_sha256"]) == answer, "trigger changed")
    result = reporting.report(systems, data["authority"], data["roster"], data["identity_fields"], d5, reports_module,
            known_city_days=set(data["known_city_days"]), exclusion_hits=data["exclusion_hits"], official_systems=data["official_systems"],
            appended=answer["append"], second_state=second_state, unavailable_reason=unavailable_reason)
    result["provenance"] = dict(first_pair_index=first_index, second_pair_index=pin(root, root / "second_pair_index.json") if second_pins else None,
                                trigger=pin(root, root / "trigger_control/decision.json"), trigger_seal=pin(root, root / "trigger_control/seal.json"),
                                second_observation=request.get("second_observation"), second_state=second_state,
                                preaccess=request["preaccess"], implementation_sha256=implementation, inputs_sha256=inputs_sha)
    if second_f3_failures:
        result["provenance"]["second_f3_failures"] = second_f3_failures
    write_once(root / "terminal_report.json", result)
    return answer


def run_request(path, expected_sha, parent_pin):
    require(digest(path) == expected_sha, "request bytes differ")
    request = load(path)
    root = path.parent
    require(request["root"] == str(root) and request["mode"] == MODE, "worker request root or authority differs")
    parent = root / "parent_control/launch.json"
    require(digest(parent) == parent_pin, "actual parent launch bind differs")
    launch = load(parent)
    require(launch["request_sha256"] == expected_sha and launch["pid"] == os.getppid(),
            "request was not started by the recorded parent")
    control = root / "entry_control"
    control.mkdir()
    with private_streams(control / "process_streams"):
        try:
            answer = execute(root, request)
        except Exception:
            traceback.print_exc()
            answer = publication.status("integrity_stop")
        write_once(control / "disposition.json", answer)
    return answer


