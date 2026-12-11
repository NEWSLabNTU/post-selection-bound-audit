"""Individual operations of the production workflow. The entry admits one phase."""
from dataclasses import asdict
import importlib
import json
import os
from pathlib import Path

import numpy as np

from amendment01 import coordinator, evidence, publication, reporting, second_pair
from amendment01.common import load, object_digest, write_once
from amendment01.native_provider import NativeProvider, NativeTruth, make_runtime, native_identity, stamp
from amendment01.release import pinned_file
from amendment01.same_arm import AccessLedger, bind_identity, convert_and_reconcile
from amendment01.sources import baseline
from amendment01.statistics import support_statistics
from amendment01.workflow import Producer, pin, verified_systems
from formal_contract import FIELDS, HistoricalFiles, ROOT, check, digest, json_pin, pinned, real, sha, stat_token
from formal_model import claim_resources, label_free, smoke


class A1Files:
    def __init__(self, scene_root, members, refs):
        self.scene_root, self.members = scene_root, members
        self.pins = {row["path"]: row["sha256"] for row in refs}

    def path_pin(self, file):
        if file.is_relative_to(self.scene_root):
            return self.members[file.relative_to(self.scene_root).as_posix()]
        return self.pins[str(file)]

    def nested(self, root, name, *, realm, content):
        check(root == self.scene_root and realm == "scene" and content is False
              and Path(name).name == name and sha(self.members.get(name)), "scene not admitted in A1")
        return real(root / name, readonly=True)


def sync_directory(path):
    fd = os.open(path, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def attest_truth(registration, truth_root):
    attestation = registration["truth"]
    nominal = Path(attestation["path"])
    check(nominal.is_relative_to(truth_root) and attestation["split"] == "dev"
          and attestation["fields"] == FIELDS and sha(attestation["authority_container_sha256"]),
          "formal truth scope differs")
    path = real(nominal, readonly=True)
    check(stat_token(path.stat()) == attestation["stat"], "formal truth object identity differs")
    return path


class ProductionTruth(NativeTruth):
    """Reuse native H5Truth fields and link checks after the durable purpose seal."""

    def __init__(self, provider, candidate, files, purpose, unlock, out):
        self.out, self.reads, self.closed = out, [], False
        self.purpose = purpose
        ident = native_identity(candidate)
        registry = provider.registry
        key = object_digest(AccessLedger.native_key(ident, purpose))
        directory = registry / key
        claim = directory / "claim.json"
        spent = directory / ("f3_started.json" if purpose == "minimum_usability_gate" else "execution_started.json")
        header = load(claim)
        check(header["identity"] == asdict(ident) and header["purpose"] == purpose
              and header["authorization_sha256"] == unlock["registration_sha256"] and load(spent)["state"] == "spent",
              "registered purpose has no spent marker")
        sync_directory(directory)
        sync_directory(registry)
        attestation = provider.registration["truth"]
        path = attest_truth(provider.registration, provider.truth_root)
        self.gate = provider.runtime.common.check_split("dev", purpose, unlock)
        self.native = provider.runtime.scoring.H5Truth.__new__(provider.runtime.scoring.H5Truth)
        self.raw = os.fdopen(os.open(path, os.O_RDONLY | os.O_NOFOLLOW), "rb")
        try:
            check(stat_token(os.fstat(self.raw.fileno())) == attestation["stat"], "opened descriptor differs")
            # The full-container SHA is from the approved immutable snapshot's provenance.
            # This worker does not stream-hash unregistered datasets in the production H5.
            self.native.__init__("dev", self.raw, str(files["cache"]), purpose, unlock)
            check(self.native.gate == self.gate, "native split gate differs")
            write_once(out / "truth_opened.json",
                       dict(stamp(), purpose=purpose, split="dev", fields=FIELDS,
                            authority_container_sha256=attestation["authority_container_sha256"],
                            opened_stat=attestation["stat"], claim_sha256=digest(claim), spent_sha256=digest(spent)))
        except Exception:
            if getattr(self.native, "f", None) is not None:
                self.native.f.close()
            self.raw.close()
            raise


class ProductionProvider(NativeProvider):
    def __init__(self, root, implementation, registry, truth_root, registration, registration_ref):
        super().__init__(root, None, implementation, None)
        self.registry, self.truth_root = registry, truth_root
        self.registration, self.registration_ref = registration, registration_ref

    def authorize(self, candidate, purpose, files):
        check(self.registration["purpose"] == purpose, "trusted registration has a different role")
        path, digest_value = self.registration_ref["path"], self.registration_ref["sha256"]
        unlock = {"purpose": purpose, "registration_sha256": digest_value, "registration_path": path,
                  "phrase": f"DEV-UNBLIND:{purpose}:{digest_value}"}
        self.runtime.common.check_split("dev", purpose, unlock)
        return unlock

    def real_gate(self, candidate, files, out, prepared):
        scorer, assembled, unlock = prepared
        a1 = load(out / "A1.json")
        check(a1["identities_sha256"] == assembled["identities_sha256"] ==
              self.registration["expected_A1_identities_sha256"]
              and a1["registration_sha256"] == unlock["registration_sha256"], "A1/A2 identity differs")
        truth = ProductionTruth(self, candidate, files, "minimum_usability_gate", unlock, out)
        try:
            result, count = self.cl149.run_gate(scorer, assembled, truth)
        finally:
            truth.close()
        native = json.loads(json.dumps(self.cl149.jsonable(result), default=self.cl149._json_default))
        return dict(native, truth_windows_read=count, identities_sha256=assembled["identities_sha256"],
                    native_run_gate_sha256=self.loaded["cl149"]["sha256"], A1_sha256=digest(out / "A1.json"))


def registered(site, op, control, reference, candidate, inputs, purpose):
    check(reference["sha256"] == candidate["authorizations"][purpose], "purpose not bound in candidate")
    record = json_pin(reference, under=control, readonly=True)
    check(record["schema"] == "cl417-real-purpose-registration-v1" and record["status"] == "approved_for_real_read"
          and record["purpose"] == purpose and record["experiment_id"] == site["experiment_id"]
          and record["fixed_registry"] == site["fixed_registry"] and record["output_root"] == site["output_root"]
          and record["inputs_sha256"] == inputs and record["candidate_identity"] == asdict(native_identity(candidate))
          and record["cut_sha256"] == candidate["cut_sha256"] and record["recipe_sha256"] == candidate["recipe_sha256"],
          "authority is simulated, wrong-purpose or wrong candidate")
    review = json_pin(op["purpose_signoff"], under=control, readonly=True)
    check(review == {"operation_id": op["operation_id"], "registration_sha256": reference["sha256"],
                     "phase": op["phase"], "status": "approved"}, "real one-purpose signoff missing")
    if purpose == "minimum_usability_gate":
        check(record["A1_scope"] == "matched_joint_same_operation_future_pickle_disclosed"
              and sha(record["expected_A1_identities_sha256"]), "joint A1/A2 not signed")
    else:
        check("A1_scope" not in record, "scoring cannot authorize a scene open")
    return record


def observed_b3(ref, control):
    path = pinned(ref, under=control, readonly=True)
    obj = load(path)
    systems = (20261006, 20261007, 20261008)
    check(obj["schema"] == "cl417-production-b3-proof-v1" and obj["status"] == "pass"
          and obj["origin"] == "separately_authorized_original_comparison"
          and tuple(row["system"] for row in obj["systems"]) == systems, "B3 source/disposition differs")
    for row in obj["systems"]:
        check(sha(row["original_audit_receipt_sha256"]) and row["result"]["status"] == "pass"
              and row["result"]["windows"] > 0 and row["source_pins"]
              and all(sha(value) for value in row["source_pins"].values()), "B3 is not bound to original outputs")
    return coordinator.HistoricalAudit(path, ref["sha256"], systems)


def producer_pins(root, pair):
    output = {arm: {} for arm in evidence.ARMS}
    for arm in output:
        for parent in (root / pair, root / pair / arm):
            if parent.exists() or parent.is_symlink():
                real(parent, directory=True)
        for stage in evidence.STAGES:
            folder = root / pair / arm / stage
            if folder.exists() or folder.is_symlink():
                real(folder, directory=True)
                output[arm][stage] = pin(root, folder / "receipt.json")
    return output


def phase_config(site, op, control, root, implementation, target):
    exp = json_pin(site["experiment"], under=control, readonly=True)
    plan_ref = exp["pair_plan"]
    plan = json_pin(plan_ref, under=control, readonly=True)
    first = {arm: exp["first"][arm]["candidate"] for arm in evidence.ARMS}
    second_pair.validate_plan(first, plan["second"], candidate_plan_sha256=plan_ref["sha256"])
    check(first == plan["first"] and exp["experiment_id"] == site["experiment_id"]
          and exp["implementation_sha256"] == implementation, "frozen experiment differs")
    pre = json_pin(exp["preaccess"], under=control, readonly=True)
    # Keep the stable experiment digest independent of per-purpose registration
    # documents and not-yet-created second-pair checkpoint bytes.
    inputs = object_digest({"experiment_id": exp["experiment_id"], "data": exp["data"], "b3": exp["b3"],
                            "label_free_first": {arm: exp["first"][arm]["label_free_index"] for arm in evidence.ARMS}})
    check(sha(inputs) and pre["schema"] == "cl417-preaccess-v1" and pre["plan_sha256"] == plan_ref["sha256"]
          and exp["inputs_sha256"] == inputs and pre["inputs_sha256"] == inputs
          and pre["first_candidates_sha256"] == object_digest(first)
          and pre["implementation_sha256"] == implementation and pre["data_sha256"] == object_digest(exp["data"]),
          "preaccess commitment differs")
    pre_path = root / "preaccess.json"
    if not pre_path.exists():
        src = pinned(exp["preaccess"], under=control, readonly=True)
        with pre_path.open("xb") as handle:
            handle.write(src.read_bytes())
            handle.flush()
            os.fsync(handle.fileno())
    check(digest(real(pre_path)) == exp["preaccess"]["sha256"], "staged preaccess differs")
    pref = pin(root, pre_path)
    if target == "second":
        next_ref = op["second_binding"]
        next_scope = json_pin(next_ref, under=control, readonly=True)
        check(next_scope["status"] == "approved_actual_second_candidates" and
              next_scope["plan_sha256"] == plan_ref["sha256"], "second candidate scope differs")
        exp["second"] = next_scope["arms"]
        candidates = {arm: exp["second"][arm]["candidate"] for arm in evidence.ARMS}
        dec, seal = (pin(root, root / "trigger_control" / name) for name in ("decision.json", "seal.json"))
        act = second_pair.SecondPairActivation(root, dec, seal, load(root / dec["path"])["binding_sha256"],
                                              Path(plan_ref["path"]), plan_ref["sha256"], pref)
        for arm in evidence.ARMS:
            second_pair.verify_activation(act, candidates[arm])
        path = root / "second_binding.json"
        if not path.exists():
            write_once(path, next_ref)
        check(load(path) == next_ref, "bound second pair metadata changed")
    else:
        candidates, act = first, None
    return exp, candidates, pref, inputs, act


def run_arm(site, op, control, root, registry, implementation, operation_dir, exp, candidates, pref, inputs, activation):
    pair, arm, phase = op["pair"], op["arm"], op["phase"]
    check(arm in evidence.ARMS and pair in {"first", "second"}, "unknown arm/pair")
    candidate, spec = candidates[arm], exp[pair][arm]
    ident = native_identity(candidate)
    check(candidate["access_registry"] == str(registry) and op["native_run_id"] == ident.native_run_id,
          "operation names a different run")
    attach = spec["label_free_index"]
    history_root = real(spec["label_free_root"], directory=True, readonly=True)
    check(str(history_root) in site["input_roots"], "unadmitted historical projection")
    view = HistoricalFiles(history_root, json_pin(attach, under=control, readonly=True))
    p = Producer(root, pair, candidates, implementation, inputs, pref,
                 {"path": "formal_phases.py", "sha256": digest(ROOT / "formal_phases.py")})
    p.pins = producer_pins(root, pair)
    if phase == "identity":
        prior = json_pin(op["accepted_smoke"], under=control, readonly=True)
        check(prior["status"] == "accepted" and prior["candidate"] == candidate and
              prior["source_lock_sha256"] == site["source_lock_sha256"] and sha(prior["raw_receipt_sha256"]),
              "real model smoke evidence not accepted")
        make_runtime()
        claim_resources(site, op, control, operation_dir)

        def identity(out):
            label_free(spec, site, control, view, out)
            names = ("identity.json", "native_ledger_header.json", "CL135.json", "CL131_invariants.json",
                     "CL143_A.json", "CL143_B.json", "CL143_A.raw.txt", "CL143_B.raw.txt", "ledger/HEADER.json", "ledger/LEDGER.jsonl")
            artifacts = {("identity_acceptance" if name == "identity.json" else name): out / name for name in names}
            return artifacts, {"epoch": 100, "label_free_checks": "pass"}

        p.stage(arm, "identity", identity)
        return publication.status("pass")

    if phase == "offline_reconcile":
        source = op["persisted"]
        score = root / pair / arm / "score/native"
        bound = {name: pinned(ref, under=score) for name, ref in source.items()}
        check(bound == {name: score / path for name, path in {
            "actions": "score/actions.csv", "windows": "score/windows.csv", "store": "store.npz",
            "score_receipt": "score.persisted.json", "store_receipt": "store.persisted.json"}.items()},
            "offline input pin differs")
        raw = load(bound["store_receipt"])
        claim = registry / object_digest(AccessLedger.native_key(ident, "scoring"))
        check(raw["identity"] == asdict(ident) and load(claim / "execution_started.json")["state"] == "spent"
              and load(claim / "score_store_completed.json") == raw and raw["store_sha256"] == source["store"]["sha256"]
              and raw["score_sha256"]["actions.csv"] == source["actions"]["sha256"]
              and raw["score_sha256"]["windows.csv"] == source["windows"]["sha256"], "score/store is not safely persisted")
        runtime, _ = make_runtime()
        feature_dir = view.directory("features")
        for name in ("MANIFEST.json", *runtime.converter_common.BINDING_FILES):
            view.file("features/" + name)
        view.verify_cache()
        convert_and_reconcile(runtime, ident, score, view.directory("cache"), feature_dir,
                              load(view.file("metadata.json")), operation_dir / "offline_slice")
        return publication.status("pass")

    purpose = "minimum_usability_gate" if phase == "f3" else "scoring"
    read_registry = AccessLedger(registry)
    audit = observed_b3(exp["b3"], control)
    receipt = op["registration"]
    registration = registered(site, op, control, receipt, candidate, inputs, purpose)
    truth_root = Path(site["truth_root"])
    check(str(truth_root) in site["input_roots"], "truth root is not admitted")
    attest_truth(registration, truth_root)
    provider = ProductionProvider(root, implementation, registry, truth_root, registration, receipt)
    view.verify_cache()
    ledger_root = root / pair / arm / "identity/ledger"
    initial = coordinator.approve_identity(root, p.pins[arm]["identity"], candidate, implementation, inputs)
    proof = evidence.verify_artifacts(root, initial["artifacts"])
    check(proof["ledger/HEADER.json"] == ledger_root / "HEADER.json" and proof["ledger/LEDGER.jsonl"] == ledger_root / "LEDGER.jsonl",
          "ledger provenance differs from identity stage")
    bind_identity(ident, load(ledger_root / "HEADER.json"))
    for row in load(proof["identity_acceptance"])["checks"].values():
        check(row == "pass", "identity prerequisites failed")
    cache = view.directory("cache")
    ledger_rows = provider.ledger._ledger_rows(str(ledger_root))
    check(len(ledger_rows) == candidate["expected_windows"], "ledger coverage differs")
    # Check all ledger paths and bytes before either purpose spends.
    for row in ledger_rows.values():
        pinned({"path": str(ledger_root / row["file"]), "sha256": row["sha256"]}, under=ledger_root)
    files = {"cache": cache, "ledger": ledger_root, "minimum_usability_gate": Path(receipt["path"])}
    if phase == "f3":
        for other in evidence.ARMS:
            coordinator.approve_identity(root, p.pins[other]["identity"], candidates[other], implementation, inputs)
        pre = json_pin(op["pre_spend_review"], under=control, readonly=True)
        check(pre["status"] == "accepted" and pre["inputs_sha256"] == inputs and pre["pair"] == pair
              and sha(pre["target_label_free_rehearsal_receipt_sha256"]), "first-spend walk evidence missing")
        binding = registration["A1"]
        scene_root = real(binding["scene_root"], directory=True, readonly=True)
        check(str(scene_root) in site["input_roots"], "A1 scene root not admitted")
        for role in ("metadata", "window_list", "matched", "scene_manifest"):
            ref = binding[role]
            ref_path = Path(ref["path"])
            check(ref_path.is_relative_to(history_root) and
                  view.members.get(ref_path.relative_to(history_root).as_posix()) == ref["sha256"], "A1 metadata pin differs")
            files[role] = view.file(ref_path.relative_to(history_root).as_posix())
        files["scene_root"] = scene_root
        refs = [binding[role] for role in ("metadata", "window_list", "matched", "scene_manifest")] + [receipt]
        provider.inventory = A1Files(scene_root, binding["scene_members"], refs)
        check(len(provider.cl149.read_matched(str(files["matched"]))) == 40, "registered matched recording count differs")

        def gate(out):
            coordinator.run_f3_after_audit(ident, read_registry, receipt["sha256"], audit, candidate,
                lambda prep: provider.real_gate(candidate, files, out, prep), out / "f3.json", activation=activation,
                evidence_root=root, identity_pin=p.pins[arm]["identity"], implementation_sha256=implementation,
                inputs_sha256=inputs, prepare_gate=lambda: provider.a1(candidate, files, out))
            return {"f3_result": out / "f3.json", "A1": out / "A1.json", "H5": out / "truth_opened.json"}, {"support": "development_matched"}

        return publication.status(p.stage(arm, "f3", gate)["status"])

    for other in evidence.ARMS:
        coordinator.approve_f3(root, p.pins[other], candidates[other], implementation, inputs)
    f3 = coordinator.approve_f3(root, p.pins[arm], candidate, implementation, inputs)
    native = root / pair / arm / "score/native"
    metadata = load(view.file("metadata.json"))
    feature_dir = view.directory("features")
    for name in ("MANIFEST.json", *provider.runtime.converter_common.BINDING_FILES):
        view.file("features/" + name)
    from amendment01.same_arm import checked_features
    checked_features(provider.runtime, feature_dir)
    check(set(metadata) == set(ledger_rows), "scoring metadata coverage differs")

    def score(out):
        provider.with_score_output(out)
        unlock = provider.authorize(candidate, purpose, files)
        coordinator.score_after_audit(provider.runtime, ident, read_registry, receipt["sha256"], audit, f3, ledger_root,
              cache, provider.scorer_dir, lambda: ProductionTruth(provider, candidate, files, purpose, unlock, out),
              native, activation=activation)
        check(provider.score_loads == 2, "native scoring and store did not witness both scorer loads")
        return {"score_summary": native / "score/SUMMARY.json", "score_actions": native / "score/actions.csv",
                "score_windows": native / "score/windows.csv", "store_persisted": native / "store.persisted.json",
                "truth_closed": out / "truth_closed.json"}, {}

    def t6(out):
        import csv
        windows = native / "score/windows.csv"
        actions = native / "score/actions.csv"
        values = provider.runtime.metrics.same_arm_extract(windows, actions, metadata)
        with windows.open(encoding="utf-8", newline="") as handle:
            data = list(csv.DictReader(handle))
        error = max(abs(float(row["T6_max_abs_mm"])) for row in data if row["scorable"] == "True")
        write_once(out / "t6.json", {"pass": error <= provider.runtime.metrics.T6_TOL,
                   "checked_windows": len(values), "max_residual_mm": error, "actions_sha256": digest(actions),
                   "windows_sha256": digest(windows)})
        return {"t6_result": out / "t6.json"}, {}

    def reconcile(out):
        convert_and_reconcile(provider.runtime, ident, native, cache, feature_dir, metadata, out / "slice")
        return {"reconciliation": out / "slice/reconciliation.json", "per_window": out / "slice/window_metrics.json"}, {}

    def seal(out):
        references = {key: row["sha256"] for key, row in p.pins[arm].items()}
        d = write_once(out / "payload.json", dict(stages=references, candidate=candidate,
                       implementation_sha256=implementation, inputs_sha256=inputs, preaccess=pref))
        write_once(out / "seal.json", {"state": "sealed", "payload_sha256": d})
        return {"sealed_payload": out / "payload.json", "seal_record": out / "seal.json"}, {
            "sealed_payload_sha256": d, "gate_receipts": references}

    for stage, action in (("score", score), ("t6", t6), ("reconcile", reconcile), ("seal", seal)):
        p.stage(arm, stage, action)
    return publication.status("pass")


def complete_pair(site, op, control, root, implementation, exp, candidates, pref, inputs):
    d5, reports = baseline(str(ROOT / "upstream"))
    phase = op["phase"]
    raw_data = {name: json_pin(exp["data"][name], under=control, readonly=True)
                for name in ("authority", "roster", "identity_fields")}
    args = tuple(raw_data[name] for name in ("authority", "roster", "identity_fields"))
    first = producer_pins(root, "first")
    state, systems = verified_systems(root, candidates, first, implementation, inputs, 20261007)
    if state.state != "ready":
        return publication.status(state.state)
    if phase == "decision":
        index = root / "first_pair_index.json"
        write_once(index, first)
        statistics = support_statistics(systems, *args, d5)
        result = {name: statistics[name]["first_original"]["bands"]["e"] for name in ("J", "H", "Hdel")}
        write_once(root / "first_pair_statistics.json", statistics)
        write_once(root / "first_pair_intervals.json", result)
        return publication.evaluate(root, candidates, first, implementation, inputs,
               pin(root, root / "first_pair_intervals.json"), write_once, first_pair_index=pin(root, index),
               experiment_binding={"plan_sha256": exp["pair_plan"]["sha256"], "preaccess_sha256": pref["sha256"],
                                   "first_candidates_sha256": object_digest(candidates)})
    dec, seal = (pin(root, root / "trigger_control" / name) for name in ("decision.json", "seal.json"))
    trigger = load(root / dec["path"])
    bit = publication.publish(root, dec, seal, trigger["binding_sha256"])
    mode, reason = "unused", None
    if bit["append"]:
        state2, rows = None, []
        if (root / "second").exists() or op.get("second_binding"):
            _, next_c, _, _, _ = phase_config(site, op, control, root, implementation, "second")
            second = producer_pins(root, "second")
            state2, rows = verified_systems(root, next_c, second, implementation, inputs, 20261008)
            check(state2.state != "integrity_stop", "second pair integrity incident")
        if state2 is not None and state2.state == "ready":
            systems += rows
            mode = "available"
        elif state2 is not None and state2.f3_failures:
            mode = "unavailable"
            reason = "；".join(arm + " " + "、".join(name + " " + why["reason"] for name, why in row["comparisons"].items())
                              for arm, row in state2.f3_failures.items())
        else:
            observed = json_pin(op["second_state"], under=control, readonly=True)
            check(observed["pair_plan_sha256"] == exp["pair_plan"]["sha256"]
                  and observed["trigger_binding"] == trigger["binding_sha256"]
                  and observed["state"] in {"waiting_start", "training", "acceptance", "unavailable"},
                  "no verified second pair disposition")
            if observed["state"] == "unavailable":
                check(observed["reason"] and sha(observed["owner_disposition_sha256"]),
                      "unavailability is not finally established")
            mode, reason = observed["state"], observed.get("reason")
    extras = {name: json_pin(exp["data"][name], under=control, readonly=True)
              for name in ("known_city_days", "exclusion_hits", "official_systems")}
    result = reporting.report(systems, *args, d5, reports, known_city_days=set(extras["known_city_days"]),
             exclusion_hits=extras["exclusion_hits"], official_systems=extras["official_systems"], appended=bit["append"],
             second_state=mode, unavailable_reason=reason)
    if mode in {"waiting_start", "training", "acceptance"}:
        write_once(root / "operations" / op["operation_id"] / "provisional.json", dict(result, trigger=dec, second_state=mode))
        return publication.status("pending")
    write_once(root / "terminal_report.json", dict(result, trigger=dec, second_state=mode))
    return publication.status("pass")


def process(site, op, control, output, registry, implementation, out):
    phase = op["phase"]
    if phase == "model_smoke":
        spec = json_pin(op["model_spec"], under=control, readonly=True)
        check(spec["candidate"]["native_run_id"] == op["native_run_id"], "smoke vs approval identity differs")
        claim_resources(site, op, control, out)
        make_runtime()
        write_once(out / "smoke.json", smoke(spec, site, control))
        return publication.status("pass")
    if phase == "p6_final":
        return publication.status("pass")
    pair = op.get("pair", "first")
    check(pair in {"first", "second"} and (phase not in {"decision", "terminal"} or pair == "first"), "unknown pair binding")
    exp, candidates, pref, inputs, activation = phase_config(site, op, control, output, implementation, pair)
    if phase in {"identity", "f3", "scoring", "offline_reconcile"}:
        return run_arm(site, op, control, output, registry, implementation, out, exp, candidates, pref, inputs, activation)
    return complete_pair(site, op, control, output, implementation, exp, candidates, pref, inputs)
