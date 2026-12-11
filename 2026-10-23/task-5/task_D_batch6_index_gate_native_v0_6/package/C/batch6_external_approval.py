"""Fixed 0006 index-only / 0007--0020 conversion, ONE external authority.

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


def _authorize_fixed(spec, plan, operation):
    for module, expected in ((shared, SHARED_SHA), (shared_hash, HASH_DEPENDENCY_SHA)):
        if sha256_file(Path(module.__file__)) != expected:
            raise IndexRejected("fixed recovery shared validator source changed")
    if not select_fixed_branch(spec, plan):
        raise IndexRejected("fixed recovery branch was not explicitly selected")
    allowed = [shared.BATCH_IDS[5]] if operation == "index_only" else shared.BATCH_IDS[6:]
    if (operation not in ("index_only", "original_conversion")
        or plan.get("schema") != "task-d-executable-continuation-v1" or plan.get("mode") != "PRODUCTION"
        or spec.get("batch_id") not in allowed or spec.get("operation", operation) != operation):
        raise IndexRejected("fixed authority only permits batch6/index_only or batch7--20/original_conversion")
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
    native = plan["native_C"]
    if (spec["code_sha256"] != native["code_sha256"]
        or shared.realpath(native["code_root"]) != Path(__file__).parent.resolve()):
        raise IndexRejected("actual C package differs from final D native_C binding")
    # Both entries use identities projected inside the SAME final D plan.
    formal = shared.load_bound(plan["formal_plan"])
    if [b["batch_id"] for b in formal["batches"]] != shared.BATCH_IDS:
        raise IndexRejected("formal plan must preserve the registered twenty-batch order")
    projected = [b for b in plan["batches"] if b["batch_id"] == spec["batch_id"]]
    frozen = formal["batches"][shared.BATCH_IDS.index(spec["batch_id"])]
    if len(projected) != 1 or projected[0]["identities"]["sha256"] != frozen["identities"]["sha256"]:
        raise IndexRejected("C batches identity projection differs from frozen formal batch")
    shared.read_bound(frozen["identities"], plan.get("relocations", {}))
    shared.read_bound(projected[0]["identities"])
    if spec["index"]["maximum_reservation_bytes"] != plan["batch_limits"][spec["batch_id"]]["index_maximum_reservation_bytes"]:
        raise IndexRejected("index maximum differs from approved plan")
    rec = plan["recovery_contract"]
    registry = rec["batch6_source_registry"]
    if (plan.get("historical_revalidation_registry") != registry
        or (operation == "index_only" and spec["source"].get("revalidation_registry") != registry)):
        raise IndexRejected("actual C source registry must equal externally approved registry")
    if spec.get("held_exception", {}).get("binding") != rec["old_held_exact_exception"]["binding"]:
        raise IndexRejected("actual C old HELD binding differs from fixed read-only exception")
    if spec.get("ledger_config") != plan["scheduler_config"] or spec.get("endpoint") != plan["endpoint"]:
        raise IndexRejected("actual C ledger config/endpoint differs from external approval")
    expected_root = shared.realpath(plan["output_namespace"]) / spec["batch_id"] / "scenes"
    if operation == "index_only":
        expected_root = expected_root / "index"
    if shared.realpath(spec["output_root"]) != expected_root:
        raise IndexRejected("fixed output must match D/E approved batch scenes[/index] path")
    if spec.get("admission", {}).get("continuation_mode") != shared.RECOVERY_TAG:
        raise IndexRejected("fixed recovery admission tag missing/mismatched")
    # No changes to admission facts: original entry still checks state/batch/plan.
    shared.read_bound(spec["plan"])
    shared.read_bound(approval)
    return {"scope": "DECLARATIONS_AND_BOUND_FILES_ONLY", "continuation_mode": shared.RECOVERY_TAG,
        "batch_id": spec["batch_id"], "operation": operation, "mode": doc["mode"],
        "plan": dict(spec["plan"]), "plan_sha256": spec["plan"]["sha256"],
        "external_approval": dict(approval), "shared_validator_sha256": SHARED_SHA,
        "plan_authorization_rewritten": False}


def authorize_fixed_index(spec, plan):
    # v0.1 signature retained; no regular conversion can enter this branch.
    return _authorize_fixed(spec, plan, "index_only")


def authorize_fixed_conversion(spec, plan):
    proof = _authorize_fixed(spec, plan, "original_conversion")
    bid = spec["batch_id"]
    native = plan["native_C"]
    for key in ("dbroot", "map_root"):
        if shared.realpath(spec[key]) != shared.realpath(native[key]):
            raise IndexRejected("actual C source root differs from final D native_C: " + key)
    for key in ("readonly_maps", "sync_font_discovery"):
        if spec.get(key) != plan.get(key):
            raise IndexRejected("C import/config binding differs from final D plan: " + key)
        shared.read_bound(plan[key])
    from anchor_81_adapter import load_anchor_rows
    bound_rows = plan["runtime_cbound"][bid]
    expected = load_anchor_rows(shared.read_bound(bound_rows), bound_rows["sha256"])
    actual = load_anchor_rows(shared.read_bound(spec["batch_list"]), spec["batch_list"]["sha256"])
    if actual != expected:
        raise IndexRejected("runtime rows/A fields differ from final D frozen runtime_cbound")
    limits = plan["batch_limits"][bid]
    order = list(dict.fromkeys(str(r["recording_id"]) for r in expected))
    if limits["recording_order"] != order or [r["recording_id"] for r in spec["recordings"]] != order:
        raise IndexRejected("recording order differs from approved limits/frozen rows")
    if set(limits["recording_limits"]) != set(order):
        raise IndexRejected("approved recording limit membership differs")
    for item in spec["recordings"]:
        limit = limits["recording_limits"][item["recording_id"]]
        for k in ("initial_logical_bytes", "maximum_logical_bytes"):
            if item[k] != limit["logical_limit_bytes"] or item["runtime"][k] != limit["runtime"]["logical_limit_bytes"]:
                raise IndexRejected("recording/runtime capacity differs from approved plan")
    return proof
