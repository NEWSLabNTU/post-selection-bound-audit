#!/usr/bin/env python3
"""Serial local synthetic tests. No endpoint, production ledger or approval file."""
from __future__ import annotations

import argparse
import copy
import hashlib
import json
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "code"))
from thin_batch_control import (  # noqa: E402
    BINDING_CONTRACT_VERSION, GATE_VERSION, PREPROCESS_CONTRACT_VERSION,
    BatchRegistry, BatchStateRejected, BatchHashConflict, GateRejected,
    StalePassRejected, canonical, digest,
)
from reservation_semantics_v1 import reservation_for_logical_limit  # noqa: E402


def hashed(text):
    return hashlib.sha256(text.encode()).hexdigest()


def binding(root, ordinal=1):
    result = {
        "binding_contract_version": BINDING_CONTRACT_VERSION,
        "batch_id": f"synthetic-{ordinal}", "ordinal": ordinal, "stage": "scenes",
        "output_root": str(root / f"synthetic-{ordinal}"), "requested_workers": 1,
    }
    for key in ("plan", "list", "conversion_config", "read_config", "code_version",
                "sample_plan", "estimate_config", "target_checker"):
        result[key + "_sha256"] = hashed(key + (str(ordinal) if key == "sample_plan" else ""))
    return result


def evidence(registry, bound, targets=13, anchors=3, ego=0):
    row = registry.row(bound["batch_id"])
    return {
        "batch_id": bound["batch_id"], "gate_version": GATE_VERSION,
        **{key: row[key] for key in (
            "artifact_manifest_sha256", "commit_record_version", "commit_record_sha256",
            "remaining_list_sha256", "estimate_config_sha256",
        )},
        "committed_bytes": json.loads(row["committed_bytes_json"]), "in_flight_bytes": 0,
        "cheap_identity_check": {
            "status": "PASS", "expected_count": 17, "published_count": 17,
            "missing_count": 0, "extra_count": 0, "duplicate_expected_count": 0,
            "duplicate_published_count": 0, "outputs_committed": True,
        },
        "preprocess_target_check": {
            "schema": PREPROCESS_CONTRACT_VERSION, "status": "PASS", "timed_out": False,
            "exit_code": 0, "mismatch_count": 0, "missing_count": 0,
            "unexpected_count": 0, "duplicate_identity_count": 0, "unmapped_count": 0,
            "checker_sha256": bound["target_checker_sha256"],
            "sample_manifest_sha256": bound["sample_plan_sha256"],
            "expected_target_ids_sha256": hashed(f"identities-{targets}-{anchors}-{ego}"),
            "observed_target_ids_sha256": hashed(f"identities-{targets}-{anchors}-{ego}"),
            "expected_target_count": targets, "actual_target_count": targets,
            "sample_anchor_count": anchors, "expected_ego_training_targets": ego,
            "actual_ego_training_targets_present": ego,
            "scene_sdc_check": {"status": "PASS", "expected_count": anchors, "passed_count": anchors},
        },
        "decision": "PASS",
    }


def live():
    sizing = reservation_for_logical_limit(logical_limit_bytes=4097)
    return {
        "evidence_version": "task-c-live-space-evidence-v1", "observed_unix_seconds": 1000,
        "df_free_bytes": 5_000_000_000_000, "ledger_committed_bytes": 4096,
        "ledger_in_flight_bytes": 0, "ledger_summary_sha256": hashed("ledger"),
        "reserve_free_bytes": 4_000_000_000_000,
        "next_logical_limit_bytes": sizing.logical_limit_bytes,
        "next_reservation_bytes": sizing.reservation_bytes,
        "reservation_sizing_version": sizing.version,
        "allocation_quantum_bytes": sizing.allocation_quantum_bytes,
        "artifact_margin_bytes": sizing.artifact_margin_bytes,
    }


class Fixture:
    def __init__(self, root):
        self.root = root
        self.registry = BatchRegistry(root / "synthetic.sqlite3", root,
                                      now=lambda: 1000, disk_free=lambda _: 5_000_000_000_000)
        self.bound = binding(root)
        self.registry.register(binding=self.bound)
        # Fixture-only setup: exercise real commit/gate/admit without creating
        # any approval or simulating conversion. This is not an integrated run.
        self.registry.db.execute("UPDATE batches SET state='RUNNING' WHERE batch_id=?",
                                 (self.bound["batch_id"],))
        self.registry.commit(
            batch_id=self.bound["batch_id"], artifact_manifest_sha256=hashed("manifest"),
            committed_bytes={"scenes": 4096, "autobot_h5": 0, "wayformer_h5": 0},
            in_flight_bytes=0, remaining_list_sha256=hashed("remaining"),
            estimate_config_sha256=self.bound["estimate_config_sha256"],
        )
        self.registry.register(binding=binding(root, 2))

    def gate(self, data):
        return self.registry.evaluate_gate(batch_id=self.bound["batch_id"], evidence=data)

    def admit(self, receipt):
        return self.registry.admit_next(previous_batch_id=self.bound["batch_id"],
                                        next_batch_id="synthetic-2", pass_receipt_sha256=receipt,
                                        live_space_evidence=live())

    def unchanged_charge(self):
        r = self.registry
        assert r.db.execute("SELECT COUNT(*) FROM charges").fetchone()[0] == 1
        assert r.db.execute("SELECT COUNT(*) FROM approvals").fetchone()[0] == 0
        assert json.loads(r.row(self.bound["batch_id"])["committed_bytes_json"])["scenes"] == 4096


def require_rejected(call, exception, fragment=None):
    try:
        call()
    except exception as exc:
        if fragment is not None:
            assert fragment in str(exc), str(exc)
        return str(exc)
    raise AssertionError("unexpected acceptance")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    output = args.output.resolve()
    if output.exists():
        raise RuntimeError("refuse existing test output")
    output.mkdir(parents=True)
    results = []

    def case(name, action):
        with tempfile.TemporaryDirectory(prefix="gate_contract_", dir=output) as tmp:
            f = Fixture(Path(tmp).resolve())
            try:
                detail = action(f)
                f.unchanged_charge()
                results.append({"name": name, "status": "PASS", "detail": detail})
            finally:
                f.registry.close()

    def positive(f, targets, anchors, ego):
        result = f.gate(evidence(f.registry, f.bound, targets, anchors, ego))
        replay = f.registry.register(binding=f.bound)
        assert replay["idempotent_replay"] and not replay["new_charge_applied"]
        admitted = f.admit(result["pass_receipt_sha256"])
        assert admitted["state"] == "ADMITTED"
        require_rejected(lambda: f.admit(result["pass_receipt_sha256"]), BatchStateRejected)
        return {"targets": targets, "anchors": anchors, "ego": ego, "admitted_once": True}

    for targets, anchors, ego in [(13, 3, 0), (41, 5, 2), (0, 2, 0)]:
        case(f"dynamic_{targets}_{anchors}_{ego}", lambda f,t=targets,a=anchors,e=ego: positive(f,t,a,e))

    def negative_gate(f, mutate, fragment=None):
        data = evidence(f.registry, f.bound)
        mutate(data)
        message = require_rejected(lambda: f.gate(data), GateRejected, fragment)
        assert f.registry.row(f.bound["batch_id"])["gate_state"] == "FAIL"
        assert f.registry.row(f.bound["batch_id"])["pass_receipt_sha256"] is None
        assert f.registry.db.execute("SELECT COUNT(*) FROM admissions").fetchone()[0] == 0
        return message

    mutations = {
        "checker_valid_but_wrong_hash": ("checker_sha256", hashed("wrong")),
        "sample_valid_but_wrong_hash": ("sample_manifest_sha256", hashed("wrong")),
        "target_hash_mismatch": ("observed_target_ids_sha256", hashed("wrong")),
        "target_count_mismatch": ("actual_target_count", 12),
        "ego_count_mismatch": ("actual_ego_training_targets_present", 1),
        "no_scene_anchors": ("sample_anchor_count", 0),
        "old_preprocess_version": ("schema", "task-c-e-preprocess-check-result-v1"),
        "timeout": ("timed_out", True), "script_error": ("exit_code", 1),
        "checker_fail": ("status", "FAIL"),
    }
    for field in ("mismatch_count", "missing_count", "unexpected_count", "duplicate_identity_count", "unmapped_count"):
        mutations[field + "_nonzero"] = (field, 1)
    for name, (key, value) in mutations.items():
        case(name, lambda f,k=key,v=value: negative_gate(f, lambda d: d["preprocess_target_check"].__setitem__(k,v)))
    # Every mandatory preprocess and SDC field is independently omitted.
    probe_keys = ["schema", "status", "timed_out", "exit_code", "mismatch_count", "missing_count",
                  "unexpected_count", "duplicate_identity_count", "unmapped_count", "checker_sha256",
                  "sample_manifest_sha256", "expected_target_ids_sha256", "observed_target_ids_sha256",
                  "expected_target_count", "actual_target_count", "sample_anchor_count",
                  "expected_ego_training_targets", "actual_ego_training_targets_present", "scene_sdc_check"]
    for key in probe_keys:
        case("missing_" + key, lambda f,k=key: negative_gate(f, lambda d: d["preprocess_target_check"].pop(k)))
    for key in ("status", "expected_count", "passed_count"):
        case("missing_scene_" + key, lambda f,k=key: negative_gate(f, lambda d: d["preprocess_target_check"]["scene_sdc_check"].pop(k)))
    for key, value in (("status", "FAIL"), ("expected_count", 2), ("passed_count", 2), ("passed_count", True)):
        case(f"scene_{key}_{value}", lambda f,k=key,v=value: negative_gate(f, lambda d: d["preprocess_target_check"]["scene_sdc_check"].__setitem__(k,v)))
    for value in (True, "13", 13.0, -1, None):
        case("bad_count_type_" + repr(value), lambda f,v=value: negative_gate(f, lambda d: d["preprocess_target_check"].__setitem__("expected_target_count",v)))
    for key in ("preprocess_target_check", "cheap_identity_check", "commit_record_sha256", "artifact_manifest_sha256", "gate_version"):
        case("missing_outer_" + key, lambda f,k=key: negative_gate(f, lambda d: d.pop(k)))
    for key, value in (("gate_version", "task-c-batch-gate-v1"), ("in_flight_bytes", 1),
                       ("decision", "FAIL"), ("commit_record_version", "old"),
                       ("commit_record_sha256", hashed("wrong")), ("artifact_manifest_sha256", hashed("wrong"))):
        case("outer_wrong_" + key, lambda f,k=key,v=value: negative_gate(f, lambda d:d.__setitem__(k,v)))

    for key in ("binding_contract_version", "target_checker_sha256", "sample_plan_sha256"):
        def missing_registration(f, key=key):
            data = binding(f.root, 3)
            data.pop(key)
            return require_rejected(lambda:f.registry.register(binding=data), BatchStateRejected, "binding missing")
        case("registration_missing_" + key, missing_registration)
    for key in ("target_checker_sha256", "sample_plan_sha256"):
        def hash_conflict(f, key=key):
            data = copy.deepcopy(f.bound)
            data[key] = hashed("different")
            return require_rejected(lambda:f.registry.register(binding=data), BatchHashConflict)
        case("registration_changed_" + key, hash_conflict)

    def old_pass(f, consumer):
        good = f.gate(evidence(f.registry, f.bound))
        # Deliberately install a legacy persisted gate with an otherwise matching
        # opaque receipt; every consuming path must reject the version itself.
        f.registry.db.execute("UPDATE gate_records SET gate_version='task-c-batch-gate-v1'")
        calls = {
            "admit": lambda:f.admit(good["pass_receipt_sha256"]),
            "replay": lambda:f.registry.register(binding=f.bound),
            "promotion": lambda:f.registry.confirm_promotion(boundary_batch_id=f.bound["batch_id"],
                          target_workers=2, approval_record_sha256=hashed("synthetic-never-written")),
        }
        message = require_rejected(calls[consumer], StalePassRejected, "current gate version")
        assert f.registry.db.execute("SELECT COUNT(*) FROM admissions").fetchone()[0] == 0
        return message
    for consumer in ("admit", "replay", "promotion"):
        case("old_persisted_pass_" + consumer, lambda f,c=consumer:old_pass(f,c))

    def tampered_receipt(f):
        good = f.gate(evidence(f.registry, f.bound))
        f.registry.db.execute("UPDATE gate_records SET evidence_sha256=?", (hashed("replaced evidence"),))
        return require_rejected(lambda:f.admit(good["pass_receipt_sha256"]), StalePassRejected, "current gate contract")
    case("pass_evidence_digest_changed", tampered_receipt)
    result = {
        "schema": "task-c-gate-v2-synthetic-tests-v1", "status": "PASS",
        "cases_passed": len(results), "cases": results,
        "scope": "local synthetic gate contract only; not D merged continuation acceptance",
        "production_authorized": False, "continuation_authorized": False,
        "server_connected": False, "production_ledger_touched": False,
        "h5_or_conversion_started": False, "production_approval_created": False,
        "sampling_rule_selected": False,
    }
    (output / "RESULT.json").write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({"status":"PASS", "cases_passed":len(results), "result":str(output / "RESULT.json")}))


if __name__ == "__main__":
    main()
