"""Build only deterministic numeric inputs and scoped controls for the CL770 CPU fixture."""
import argparse
import importlib.util
import os
from pathlib import Path
import shutil
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from target_recovery_cases import (ROOT, SOURCE_SHA, arm_out, bound, changed, check, load, package,
                                  ref, run_root, sha)

ARMS = ("M_X", "M_Y")
STEP_ROLES = {
    "f3_x": ("f3", "M_X"), "f3_y": ("f3", "M_Y"),
    "score_y": ("scoring", "M_Y"), "healthy_score": ("scoring", "M_X"),
    "seed_failure": ("scoring", "M_X"), "recover": ("offline_reconcile", "M_X"),
    "healthy_decision": ("decision", None), "healthy_terminal": ("terminal", None),
    "decision_after_recovery": ("decision", None), "terminal_after_recovery": ("terminal", None),
}
HEALTHY = ("f3_x", "f3_y", "score_y", "healthy_score", "healthy_decision", "healthy_terminal")
FAULT = ("f3_x", "f3_y", "score_y", "seed_failure", "recover", "bad_identity", "bad_persisted",
         "bad_consumption", "bad_failed_process", "decision_after_recovery", "terminal_after_recovery")


def rows40(bundle):
    rows = []
    for row in bundle.layout():
        clone = dict(row, recording_id="othercopy_" + row["recording_id"])
        clone["window_id"] = f'{clone["recording_id"]}|{clone["anchor_us"]}|ego'
        # Each recording has one window, but original block/day and tensor recipe are preserved.
        for item in (row, clone):
            item = dict(item, recording_id=item["recording_id"] + "_" + str(item["anchor_us"]))
            item["window_id"] = f'{item["recording_id"]}|{item["anchor_us"]}|ego'
            rows.append(item)
    assert len(rows) == len({r["recording_id"] for r in rows}) == 40
    return sorted(rows, key=lambda r: r["window_id"].encode("utf-8"))


class FixtureInventory:
    def __init__(self, root):
        self.root = root

    def path_pin(self, path):
        check(path.resolve(strict=True) == path and path.is_relative_to(self.root), "generated path escaped")
        return sha(path)

    def nested(self, directory, name):
        path = directory / name
        self.path_pin(path)
        return path

    def check_tree(self, root):
        for path in root.iterdir():
            self.path_pin(path)


def pin_json(path, value):
    from amendment01.common import write_once
    write_once(path, value)
    return ref(path)


def env_binding(path):
    from importlib.metadata import version
    python = Path(sys.executable).resolve(strict=True)
    packages = {}
    for name in ("numpy", "h5py", "torch", "omegaconf"):
        origin = Path(importlib.util.find_spec(name).origin).resolve(strict=True)
        packages[name] = {"source": ref(origin), "version": version(name)}
    return pin_json(path, {"interpreter": ref(python), "packages": packages})


def assets(root):
    from amendment01 import coordinator
    from amendment01.native_provider import make_runtime, NativeProvider
    from fixtures import bundle
    from fixtures.model_forward import ForwardFixture

    rows = rows40(bundle)
    numeric, stage = root / "inputs", root / "staging"
    audits = stage / "audits"
    numeric.mkdir()
    (numeric / "truth").mkdir()
    audits.mkdir(parents=True)
    runtime, _ = make_runtime()
    entries, official = bundle.historical_inputs(runtime, root, rows)
    audit_path = audits / "generated_b3_raw.json"
    audit = coordinator.audit_historical(runtime, entries, audit_path)
    pin_json(audits / "generated_b3_inputs.json", entries)
    provider = NativeProvider(root, FixtureInventory(root), None, ForwardFixture)
    arm_inputs = {}
    for arm in ARMS:
        candidate, paths, _, _, _, targets = bundle.make_arm(runtime, root, numeric / arm, arm, 20261007, rows)
        paths["truth"].rename(numeric / "truth" / (arm + ".h5"))
        paths["truth"] = numeric / "truth" / (arm + ".h5")
        paths["scene_root"].rename(numeric / (arm + "-scenes"))
        paths["scene_root"] = numeric / (arm + "-scenes")
        identity = provider.label_free(candidate, paths)
        windows = provider.cl149.read_window_list(str(paths["window_list"]), sha(paths["window_list"]))
        matched = provider.cl149.read_matched(str(paths["matched"]), sha(paths["matched"]))
        manifest = provider.cb.read_manifest(str(paths["scene_manifest"]))
        assembly = provider.cl149.assemble(windows, matched, manifest, str(paths["scene_root"]),
                                          str(paths["cache"]), str(paths["ledger"]))
        check(len(matched) == 40, "generated registered matched population differs")
        scorer, _ = provider.cl149.load_ego_scorer(provider.scorer_dir, provider.eligibility)
        result, count = provider.cl149.run_gate(scorer, assembly, runtime.scoring.DictTruth("synthetic", targets))
        check(bool(result["minimum_usability_gate"]["passed"]) and count == 40, "generated CL149 fixture fails F3")
        arm_inputs[arm] = {"candidate": candidate, "paths": {key: str(v) for key, v in paths.items()},
                           "a1": assembly["identities_sha256"],
                           "label_free": pin_json(audits / (arm + "_label_free.json"), identity),
                           "generated_f3_numeric": {"method": "original_CL149_run_gate_with_generated_DictTruth",
                                                     "passed": True, "windows": count}}
    datum = {
        "authority": {r["window_id"]: {"recording": r["recording_id"], "vehicle_day": r["vehicle_day"],
                                       "block": r["block"]} for r in rows},
        "roster": {r["vehicle_day"]: r["block"] for r in rows},
        "identity_fields": {r["vehicle_day"]: {"date": r["date"], "vehicle": r["vehicle"]} for r in rows},
        "official_systems": official,
        "known_city_days": sorted({r["vehicle_day"] for r in rows}),
        "exclusion_hits": {"tight": [rows[0]["window_id"]], "wide": [r["window_id"] for r in rows[:2]]},
    }
    raw = {"schema": "cl770-generated-assets-v2", "windows": 40, "matched_recordings": 40, "rows": rows,
           "source_lock_sha256": SOURCE_SHA, "generated_only": True,
           "generators": [ref(ROOT / name) for name in ("generate_recovery_fixture.py", "fixtures/bundle.py",
                                                        "fixtures/model_forward.py")],
           "b3": ref(audit.path), "arms": arm_inputs, "data": datum,
           "files": [ref(p) for p in sorted(numeric.rglob("*")) if p.is_file()]}
    raw["paired_recipe"] = pin_json(stage / "comparison_recipe.json", {
        "rows": rows, "data": datum, "a1_identities": {arm: value["a1"] for arm, value in arm_inputs.items()},
        "source_lock_sha256": SOURCE_SHA, "generator_shas": [p["sha256"] for p in raw["generators"]],
        "binding_bytes": {p.relative_to(numeric).as_posix(): sha(p)
                          for arm in ARMS for parent in (numeric / arm / "cache", numeric / arm / "features",
                                                        numeric / (arm + "-scenes"))
                          for p in sorted(parent.rglob("*")) if p.is_file()}})
    return pin_json(stage / "GENERATION.json", raw)


def initialize(root, auth_ref, sources):
    from amendment01.common import object_digest
    from amendment01.native_provider import native_identity
    from amendment01.release import verify_implementation
    from amendment01.workflow import Producer, now, pin
    from dataclasses import asdict
    from formal_contract import FIELDS, stat_token

    stage, work, control = root / "staging", root / "work", root / "control"
    auth = load(bound(auth_ref, stage))
    steps = FAULT if root.name.endswith("-fault") else HEALTHY
    check(auth["schema"] == "cl770-generated-campaign-v2" and auth["generated_only"] is True
          and auth["fixture_root"] == str(root) and auth["steps"] == list(steps)
          and auth["source_lock_sha256"] == SOURCE_SHA and auth["generator_sha256"] == sha(__file__)
          and auth["driver_sha256"] == sha(ROOT / "target_recovery_cases.py")
          and auth["generation_sha256"] == sha(stage / "GENERATION.json"),
          "separate generated-only campaign authorization does not bind these exact bytes")
    source_hashes = {Path(k).name: v["sha256"] for k, v in sources.items() if k.startswith("amendment01/")}
    impl = verify_implementation(source_hashes)
    generated = load(stage / "GENERATION.json")
    check(generated["generated_only"] and generated["windows"] == 40, "fixture identity differs")
    bound(generated["paired_recipe"], stage)
    for p in generated["files"]:
        bound(p, root / "inputs")
    environment = load(bound(auth["environment"], stage))
    check(Path(sys.executable).resolve() == Path(environment["interpreter"]["path"]), "generated interpreter differs")
    for name, row in environment["packages"].items():
        check(Path(importlib.util.find_spec(name).origin).resolve() == Path(row["source"]["path"])
              and sha(row["source"]["path"]) == row["source"]["sha256"], "package binding drift")
    raw_b3 = load(bound(generated["b3"], stage))
    check(raw_b3["status"] == "pass" and [x["system"] for x in raw_b3["systems"]] == [20261006, 20261007, 20261008],
          "generated B3 was not certified by the original comparator")
    for directory in (work, control, root / "registry", root / "observations"):
        directory.mkdir(mode=0o700)

    data = {name: pin_json(control / (name + ".json"), value) for name, value in generated["data"].items()}
    b3 = pin_json(control / "b3.json", {
        "schema": "cl417-production-b3-proof-v1", "status": "pass",
        "origin": "separately_authorized_original_comparison", "generated_fixture": True,
        "systems": [{"system": row["system"], "result": row["result"], "source_pins": row["expected_sources"],
                     "original_audit_receipt_sha256": generated["b3"]["sha256"]} for row in raw_b3["systems"]]})
    spec, attachments, candidates, regs = {}, {}, {}, {}
    for arm in ARMS:
        details = generated["arms"][arm]
        base = root / "inputs" / arm
        members = {p.relative_to(base).as_posix(): sha(p) for p in sorted(base.rglob("*")) if p.is_file()
                   and p.relative_to(base).parts[0] not in {"scenes", "ledger"}}
        attachments[arm] = pin_json(control / (arm + "_input_index.json"), members)
        candidates[arm] = details["candidate"]
        check(candidates[arm]["access_registry"] == str(root / "registry"), "fixture registry identity differs")
    exp_id = "CL770-generated-" + root.name
    inputs = object_digest({"experiment_id": exp_id, "data": data, "b3": b3, "label_free_first": attachments})
    for arm in ARMS:
        details, candidate = generated["arms"][arm], candidates[arm]
        p = {name: Path(path) for name, path in details["paths"].items()}
        regs[arm] = {}
        for purpose in ("minimum_usability_gate", "scoring"):
            reg = {"schema": "cl417-real-purpose-registration-v1", "status": "approved_for_real_read",
                   "generated_only": True, "generated_campaign_sha256": auth_ref["sha256"],
                   "purpose": purpose, "experiment_id": exp_id, "fixed_registry": str(root / "registry"),
                   "output_root": str(work), "inputs_sha256": inputs,
                   "candidate_identity": asdict(native_identity(candidate)), "cut_sha256": candidate["cut_sha256"],
                   "recipe_sha256": candidate["recipe_sha256"],
                   "truth": {"path": str(p["truth"]), "split": "dev", "fields": FIELDS,
                             "authority_container_sha256": sha(p["truth"]), "stat": stat_token(p["truth"].stat())}}
            if purpose == "minimum_usability_gate":
                reg.update(A1_scope="matched_joint_same_operation_future_pickle_disclosed",
                           expected_A1_identities_sha256=details["a1"],
                           A1={**{key: ref(p[key]) for key in ("metadata", "window_list", "matched", "scene_manifest")},
                               "scene_root": str(p["scene_root"]),
                               "scene_members": {s.name: sha(s) for s in sorted(p["scene_root"].iterdir())}})
            regs[arm][purpose] = pin_json(control / f"{arm}_{purpose}_registration.json", reg)
        candidate["authorizations"] = {name: pin["sha256"] for name, pin in regs[arm].items()}
        spec[arm] = {"candidate": candidate, "label_free_index": attachments[arm],
                     "label_free_root": str(root / "inputs" / arm)}
    second = {arm: dict(candidates[arm], seed=20261008, native_run_id="unused-" + arm,
                       checkpoint_sha256=None) for arm in ARMS}
    plan = pin_json(control / "candidate_plan.json", {"first": candidates, "second": second})
    pre = {"schema": "cl417-preaccess-v1", "plan_sha256": plan["sha256"], "inputs_sha256": inputs,
           "first_candidates_sha256": object_digest(candidates), "implementation_sha256": impl,
           "data_sha256": object_digest(data), "created_at": now(), "generated_only": True}
    preaccess = pin_json(control / "preaccess.json", pre)
    pin_json(work / "preaccess.json", pre)
    experiment = pin_json(control / "experiment.json", {"pair_plan": plan, "first": spec,
                          "experiment_id": exp_id, "implementation_sha256": impl, "preaccess": preaccess,
                          "data": data, "b3": b3, "inputs_sha256": inputs})

    locations = ("pc", "243", "private_repository")
    meta = {loc: pin_json(control / ("p6_fixture_" + loc + ".json"), {"generated_only": True, "role": loc})
            for loc in locations}
    p6_entries = [{"location": loc, "path": meta[loc]["path"], "sha256": meta[loc]["sha256"],
                   "size": Path(meta[loc]["path"]).stat().st_size, "protection": "synthetic_read_only_projection"}
                  for loc in locations]
    p6_manifest = pin_json(control / "p6_manifest.json", {"schema": "cl417-p6-three-location-list-v1",
                                                          "entries": p6_entries, "generated_only": True})
    p6_local = pin_json(control / "p6_site_metadata.json", {"schema": "cl417-p6-local-projections-v1",
                        "entries": [{"role": "protection_metadata", "pin": pin} for pin in meta.values()]})
    p6_before = pin_json(control / "p6_before.json", {"schema": "cl417-p6-comparison-v1", "phase": "before",
                         "baseline_sha256": p6_manifest["sha256"], "status": "pass",
                         "locations": {entry["location"]: {"entries": [entry],
                                       "original_receipt_sha256": entry["sha256"]} for entry in p6_entries}})
    approval = pin_json(control / "generated_campaign.json", auth)
    site = pin_json(control / "site.json", {
        "schema": "cl417-production-site-v1", "status": "approved_for_bound_operations",
        "uid": os.getuid(), "generated_campaign": approval, "experiment_id": exp_id,
        "source_lock_sha256": SOURCE_SHA, "control_root": str(control), "output_root": str(work),
        "fixed_registry": str(root / "registry"), "experiment": experiment, "environment": environment,
        "input_roots": [str(root / "inputs" / name)
                        for name in ("M_X", "M_Y", "M_X-scenes", "M_Y-scenes", "truth")],
        "truth_root": str(root / "inputs/truth"),
        "P6": {"manifest": p6_manifest, "site_metadata": p6_local}})
    producer = Producer(work, "first", candidates, impl, inputs, pin(work, work / "preaccess.json"),
                        {"path": "generate_recovery_fixture.py", "sha256": sha(__file__)})
    for arm in ARMS:
        details, candidate = generated["arms"][arm], candidates[arm]
        raw_identity = load(bound(details["label_free"], stage))
        check(raw_identity["forward_adapter"] == "generated_forward_only_no_AutoBot_weights", "fixture prefix escaped")
        check(raw_identity["candidate"] == dict(candidate, authorizations={}), "checks describe another fixture candidate")
        raw_identity["candidate"] = candidate
        position = Path(details["paths"]["ledger"])

        def identity(out):
            proof = out / "identity.json"
            shutil.copytree(position, out / "ledger")
            pin_json(proof, raw_identity)
            return {"identity_acceptance": proof, "ledger/HEADER.json": out / "ledger/HEADER.json",
                    "ledger/LEDGER.jsonl": out / "ledger/LEDGER.jsonl"}, {"epoch": 100, "label_free_checks": "pass"}

        producer.stage(arm, "identity", identity)
    pin_json(stage / "controls.json", {"site": site, "regs": regs, "p6_before": p6_before, "inputs": inputs,
                                      "generation": ref(stage / "GENERATION.json")})
    return site


def operation(root, step):
    from amendment01.native_provider import native_identity
    from amendment01.same_arm import AccessLedger
    from amendment01.common import object_digest
    from amendment01.workflow import pin
    from formal_recovery import PERSISTED_FILES, PREFIX
    from target_recovery_cases import NEGATIVES

    controls = load(root / "staging/controls.json")
    stage, work, control = root / "staging", root / "work", root / "control"
    if step in NEGATIVES and NEGATIVES[step][0]:
        baseline = load(control / "recover.json")
        draft = changed(baseline, NEGATIVES[step][0])
        draft["operation_id"] = step
        return pin_json(control / (step + ".json"), draft)
    phase, arm = STEP_ROLES[step]
    op = {"schema": "cl417-production-operation-v1", "status": "approved_for_one_operation",
          "site_sha256": controls["site"]["sha256"], "operation_id": step, "phase": phase,
          "pair": "first", "p6_before": controls["p6_before"], "timeout_seconds": 180}
    if arm:
        arm_root = arm_out(root, arm)
        candidate = load(arm_root / "identity/receipt.json")["candidate"]
        op.update(arm=arm, native_run_id=candidate["native_run_id"])
    if phase in {"f3", "scoring"}:
        purpose = "minimum_usability_gate" if phase == "f3" else "scoring"
        registration = controls["regs"][arm][purpose]
        op.update(purpose=purpose, registration=registration,
                  purpose_signoff=pin_json(control / (step + "_signoff.json"),
                                          {"operation_id": step, "registration_sha256": registration["sha256"],
                                           "phase": phase, "status": "approved"}))
        if phase == "f3":
            op["pre_spend_review"] = pin_json(control / (step + "_pref3.json"), {
                "status": "accepted", "pair": "first", "inputs_sha256": controls["inputs"],
                "target_label_free_rehearsal_receipt_sha256": load(arm_root / "identity/receipt.json")
                ["artifacts"]["identity_acceptance"]["sha256"]})
    if phase == "offline_reconcile":
        failed, logs, native = arm_root / "reconcile", work / "operations/seed_failure", arm_root / "score/native"
        claim = root / "registry" / object_digest(AccessLedger.native_key(native_identity(candidate), "scoring"))
        op["persisted"] = {key: ref(native / name) for key, name in PERSISTED_FILES.items()}
        op["recovery_evidence"] = {
            "prefix_receipts": {name: pin(work, arm_root / name / "receipt.json") for name in PREFIX},
            "failed_operation_id": "seed_failure",
            "failure_files": {key: ref(path) for key, path in {
                "process": failed / "process.json", "stdout": failed / "process_streams/stdout.txt",
                "stderr": failed / "process_streams/stderr.txt", "closed": logs / "closed.json",
                "operation_stdout": logs / "stdout.txt", "operation_stderr": logs / "stderr.txt"}.items()},
            "registry_files": {key: ref(claim / name) for key, name in {
                "claim": "claim.json", "started": "execution_started.json", "completed": "score_store_completed.json"}.items()}}
    if step == "healthy_terminal":
        decision = load(work / "trigger_control/decision.json")
        experiment = load(control / "experiment.json")
        # The CPU fixture has no second run. A positive trigger exercises the authorized provisional path.
        op["second_state"] = pin_json(control / "synthetic_second_state.json", {
            "pair_plan_sha256": experiment["pair_plan"]["sha256"], "trigger_binding": decision["binding_sha256"],
            "state": "waiting_start"})
    return pin_json(control / (step + ".json"), op)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, required=True)
    parser.add_argument("--mode", choices=("generate", "initialize", "operation"), required=True)
    parser.add_argument("--approval-sha")
    parser.add_argument("--step")
    args = parser.parse_args()
    os.umask(0o077)
    root = args.root
    run_root(root)
    sources = package()
    if args.mode == "generate":
        result = assets(root)
        env_binding(root / "staging/ENVIRONMENT.json")
    elif args.mode == "initialize":
        result = initialize(root, {"path": str(root / "staging/APPROVED_GENERATED_CAMPAIGN.json"),
                                   "sha256": args.approval_sha}, sources)
    else:
        steps = FAULT if root.name.endswith("-fault") else HEALTHY
        check(args.step in steps, "operation not authorized in this branch")
        check(all((root / "observations" / (name + ".json")).is_file() for name in steps[:steps.index(args.step)]),
              "previous operation did not establish its expected raw result")
        result = operation(root, args.step)
    print(result["sha256"], result["path"])


if __name__ == "__main__":
    main()
