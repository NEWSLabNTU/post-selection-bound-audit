"""Fixed batch 0006/index-only external authority wiring, no execution authority creation.

Uses the byte-identical E shared validator. It checks declarations/file bindings;
the original C source, quiescence, budget, and index gates remain responsible for
their existing facts. This module never writes a plan, approval, or ledger.
"""
from pathlib import Path
import external_approval_contract as shared
import frozen_sample_expectations as shared_hash
from index_payloads import IndexRejected
from production_entry import sha256_file

SHARED_SHA = "e225a9439b8160b5212aa09df56e068a6d575158cc182a85b1cb909b640be304"
HASH_DEPENDENCY_SHA = "1181c0ed416a12be5e8247a323c5a5b2120e5f341fa69e30371b2bba32741aa7"


def select_fixed_branch(spec, plan):
    """No marker -> unchanged legacy behavior; incomplete markers never fall back."""
    tagged = any(k in d for d in (spec, plan) for k in ("continuation_mode", "recovery_contract"))
    tagged = tagged or "external_approval" in spec
    if not tagged:
        return False
    if (spec.get("mode") != "PRODUCTION" or spec.get("continuation_mode") != shared.RECOVERY_TAG
        or plan.get("continuation_mode") != shared.RECOVERY_TAG):
        raise IndexRejected("fixed recovery requires explicit matching PRODUCTION/batch6_recovery tags")
    return True


def authorize_fixed_index(spec, plan):
    for module, expected in ((shared, SHARED_SHA), (shared_hash, HASH_DEPENDENCY_SHA)):
        if sha256_file(Path(module.__file__)) != expected:
            raise IndexRejected("fixed recovery shared validator source changed")
    if not select_fixed_branch(spec, plan):
        raise IndexRejected("fixed recovery branch was not explicitly selected")
    if (plan.get("schema") != "task-d-executable-continuation-v1" or plan.get("mode") != "PRODUCTION"
        or spec.get("batch_id") != shared.BATCH_IDS[5] or spec.get("operation", "index_only") != "index_only"):
        raise IndexRejected("fixed external authority is only batch 0006/index_only")
    auth = plan.get("authorization")
    if not isinstance(auth, dict) or not auth or any(v is not False for v in auth.values()):
        raise IndexRejected("final D plan must keep every authorization value false")
    # Re-read the same final plan and external file, not a private projected plan.
    if shared.load_bound(spec["plan"]) != plan:
        raise IndexRejected("final plan bytes/object binding differs")
    approval = spec.get("external_approval")
    if not isinstance(approval, dict) or set(approval) != {"path", "sha256"}:
        raise IndexRejected("external_approval must be the same path/full-SHA binding")
    doc = shared.authorize(plan, spec["plan"]["sha256"], approval["path"], approval["sha256"])
    rec = plan["recovery_contract"]
    registry = rec["batch6_source_registry"]
    if (spec["source"].get("revalidation_registry") != registry
        or plan.get("historical_revalidation_registry") != registry):
        raise IndexRejected("actual C source registry must equal externally approved registry")
    if spec.get("held_exception", {}).get("binding") != rec["old_held_exact_exception"]["binding"]:
        raise IndexRejected("actual C old HELD binding differs from fixed read-only exception")
    if spec.get("ledger_config") != plan["scheduler_config"] or spec.get("endpoint") != plan["endpoint"]:
        raise IndexRejected("actual C ledger config/endpoint differs from external approval")
    expected_root = shared.realpath(plan["output_namespace"]) / shared.BATCH_IDS[5] / "scenes" / "index"
    if shared.realpath(spec["output_root"]) != expected_root:
        raise IndexRejected("fixed index output must match D/E approved batch scenes/index path")
    if spec.get("admission", {}).get("continuation_mode") != shared.RECOVERY_TAG:
        raise IndexRejected("fixed recovery admission tag missing/mismatched")
    # No changes to admission facts: original entry still checks state/batch/plan.
    shared.read_bound(spec["plan"])
    shared.read_bound(approval)
    return {"scope": "DECLARATIONS_AND_BOUND_FILES_ONLY", "continuation_mode": shared.RECOVERY_TAG,
        "batch_id": shared.BATCH_IDS[5], "operation": "index_only", "mode": doc["mode"],
        "plan": dict(spec["plan"]), "plan_sha256": spec["plan"]["sha256"],
        "external_approval": dict(approval), "shared_validator_sha256": SHARED_SHA,
        "plan_authorization_rewritten": False}
