"""Fixed second-pair candidate binding, activation, scheduling and recovery states."""

from dataclasses import dataclass
from pathlib import Path

from .common import require, valid_sha
from .evidence import ARMS, check_candidate


def validate_plan(first, second, *, candidate_plan_sha256):
    require(valid_sha(candidate_plan_sha256), "second-pair plan was not prebound")
    require(tuple(first) == tuple(second) == ARMS, "one fixed candidate per arm required")
    for arm in ARMS:
        one, two = check_candidate(first[arm]), check_candidate(second[arm])
        require(one["seed"] == 20261007 and two["seed"] == 20261008, "fixed pair seeds differ")
        require(one["cut_sha256"] == two["cut_sha256"] and one["recipe_sha256"] == two["recipe_sha256"],
                "second pair changed deletion or recipe")
        require(one["native_run_id"] != two["native_run_id"] and two["epoch"] == 100, "new run or last epoch not bound")
    require(second["M_X"]["native_run_id"] != second["M_Y"]["native_run_id"], "two arms share run identity")
    return {"state": "bound", "plan_sha256": candidate_plan_sha256}


def scheduling_state(*, signed, walk_approved, idle_gpu, main_queue_empty, triggered):
    require(all(type(v) is bool for v in (signed, walk_approved, idle_gpu, main_queue_empty, triggered)),
            "scheduling facts need explicit evidence")
    if not signed or not walk_approved:
        return "awaiting_approval"
    if triggered:
        return "start_bound_pair_when_resources_ready" if not idle_gpu else "activate_bound_pair"
    return "early_training_permitted" if idle_gpu and main_queue_empty else "wait_for_valid_trigger"


def activate(public_decision, *, trigger_verified, plan_verified):
    require(trigger_verified is True and plan_verified is True and set(public_decision) == {"append"}
            and type(public_decision["append"]) is bool, "activation requires verified one-bit trigger")
    return "enable_bound_pair_dev_acceptance" if public_decision["append"] else "second_pair_unused"


def acceptance_next(completed):
    """One arm's registered order, using accepted evidence rather than existence flags."""
    stages = ("identity", "f3", "score", "t6", "reconcile", "seal")
    require(isinstance(completed, (list, tuple)) and tuple(completed) == stages[:len(completed)],
            "second-arm acceptance order changed")
    require(len(completed) <= len(stages), "third pair or repeated stage")
    return stages[len(completed)] if len(completed) < len(stages) else "complete"


def incident(*, identity_known, access_known, recovery_authorized, run_matches, checkpoint_matches):
    require(all(type(v) is bool for v in (identity_known, access_known, recovery_authorized, run_matches, checkpoint_matches)),
            "incident facts need explicit provenance")
    if not identity_known or not access_known:
        return {"state": "preserve_and_report", "new_candidate": False}
    if not recovery_authorized or not run_matches or not checkpoint_matches:
        return {"state": "established_unavailable", "new_candidate": False}
    return {"state": "resume_same_bound_run", "new_candidate": False}


@dataclass(frozen=True)
class SecondPairActivation:
    root: Path
    decision_pin: dict
    seal_pin: dict
    trigger_binding: str
    plan_path: Path
    plan_sha256: str


def verify_activation(activation, candidate=None):
    from .common import digest, load
    from .publication import publish

    require(isinstance(activation, SecondPairActivation), "second evaluation lacks a verified activation")
    require(digest(activation.plan_path) == activation.plan_sha256, "second-pair binding changed")
    plan = load(activation.plan_path)
    validate_plan(plan["first"], plan["second"], candidate_plan_sha256=activation.plan_sha256)
    decision = publish(activation.root, activation.decision_pin, activation.seal_pin, activation.trigger_binding)
    require(decision == {"append": True}, "second evaluation was not triggered")
    if candidate is not None:
        require(plan["second"][candidate["arm"]] == candidate, "second evaluation candidate differs")
    return plan["second"]
