"""Fixed second-pair candidate binding, activation, scheduling and recovery states."""

from dataclasses import dataclass
from pathlib import Path

from .common import digest, load, object_digest, require, valid_sha
from .evidence import ARMS, check_candidate, check_time


def validate_plan(first, second, *, candidate_plan_sha256):
    require(valid_sha(candidate_plan_sha256), "second-pair plan was not prebound")
    require(tuple(first) == tuple(second) == ARMS, "one fixed candidate per arm required")
    for arm in ARMS:
        one, two = check_candidate(first[arm]), second[arm]
        require(two.get("arm") == arm and two.get("epoch") == 100
                and isinstance(two.get("native_run_id"), str) and two["native_run_id"], "second selection is not bound")
        require(two.get("checkpoint_sha256") is None or valid_sha(two["checkpoint_sha256"]),
                "invalid prebound checkpoint digest")
        require(one["seed"] == 20261007 and two["seed"] == 20261008, "fixed pair seeds differ")
        require(one["cut_sha256"] == two["cut_sha256"] and one["recipe_sha256"] == two["recipe_sha256"],
                "second pair changed deletion or recipe")
        require(one["native_run_id"] != two["native_run_id"] and two["epoch"] == 100, "new run or last epoch not bound")
    require(second["M_X"]["native_run_id"] != second["M_Y"]["native_run_id"], "two arms share run identity")
    return {"state": "bound", "plan_sha256": candidate_plan_sha256}


def selection_matches(selection, candidate):
    check_candidate(candidate)
    for key, value in selection.items():
        if key == "checkpoint_sha256" and value is None:
            continue
        require(candidate.get(key) == value, "actual second candidate differs from the prebound selection: " + key)
    require(candidate["epoch"] == 100, "second candidate is not the fixed last epoch")


def verify_preaccess(root, plan_pin, preaccess_pin, first_candidates, implementation_sha256, data_sha256):
    """The plan digest is in the commitment consumed by the original first accesses."""
    from .release import pinned_file

    plan = load(pinned_file(root, plan_pin))
    commitment = load(pinned_file(root, preaccess_pin))
    validate_plan(plan["first"], plan["second"], candidate_plan_sha256=plan_pin["sha256"])
    require(plan["first"] == first_candidates and commitment.get("schema") == "cl417-preaccess-v1"
            and commitment.get("first_candidates_sha256") == object_digest(first_candidates)
            and commitment.get("plan_sha256") == plan_pin["sha256"]
            and commitment.get("implementation_sha256") == implementation_sha256
            and commitment.get("data_sha256") == data_sha256, "first access and candidate plan are different experiments")
    check_time(commitment["created_at"])
    return plan, commitment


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
    preaccess_pin: dict = None


def verify_activation(activation, candidate=None):
    from .publication import publish
    from .release import pinned_file
    from .evidence import PURPOSES

    require(isinstance(activation, SecondPairActivation), "second evaluation lacks a verified activation")
    require(digest(activation.plan_path) == activation.plan_sha256, "second-pair binding changed")
    plan = load(activation.plan_path)
    validate_plan(plan["first"], plan["second"], candidate_plan_sha256=activation.plan_sha256)
    decision = publish(activation.root, activation.decision_pin, activation.seal_pin, activation.trigger_binding)
    require(decision == {"append": True}, "second evaluation was not triggered")
    trigger = load(pinned_file(activation.root, activation.decision_pin))
    index = load(pinned_file(activation.root, trigger["first_pair_index"]))
    from .evidence import pair_receipt_identity, verify_pair
    from .trigger import decide
    first_state = verify_pair(activation.root, plan["first"], index, trigger["implementation_sha256"], trigger["inputs_sha256"])
    require(first_state.state == "ready", "original first-pair trigger evidence no longer valid")
    intervals = load(pinned_file(activation.root, trigger["intervals_pin"]))
    computed = decide(intervals, first_state.state)
    require(all(trigger.get(key) == value for key, value in computed.items()), "trigger result differs from its bound intervals")
    actual_binding = object_digest(dict(gates=pair_receipt_identity(first_state),
        implementation_sha256=trigger["implementation_sha256"], inputs_sha256=trigger["inputs_sha256"],
        intervals_sha256=trigger["intervals_pin"]["sha256"], experiment_binding=trigger.get("experiment_binding"),
        first_pair_index=trigger["first_pair_index"]))
    require(actual_binding == activation.trigger_binding, "trigger binding no longer matches its original first pair")
    experiment = trigger.get("experiment_binding", {})
    require(experiment.get("plan_sha256") == activation.plan_sha256
            and activation.preaccess_pin is not None
            and experiment.get("preaccess_sha256") == activation.preaccess_pin["sha256"],
            "trigger did not consume this preaccess candidate plan")
    commitment = load(pinned_file(activation.root, activation.preaccess_pin))
    require(commitment.get("plan_sha256") == activation.plan_sha256
            and commitment.get("first_candidates_sha256") == object_digest(plan["first"]),
            "preaccess commitment differs from this plan")
    committed_at = check_time(commitment["created_at"])
    for arm in ARMS:
        first = plan["first"][arm]
        require(first["seed"] == 20261007, "trigger source is not the registered first pair")
        for stage in ("identity", "f3", "score"):
            ref = trigger["gate_receipts"][arm][stage]
            # Gate receipt digests are resolved through the original first-pair index.
            pin = index[arm][stage]
            require(pin["sha256"] == ref, "trigger references a different first-pair receipt")
            receipt = load(pinned_file(activation.root, pin))
            require(receipt["candidate"] == first and receipt["purpose"] == PURPOSES[stage],
                    "trigger originated from another first-pair candidate")
            process = load(pinned_file(activation.root, receipt["artifacts"]["raw_process"]))
            require(check_time(process["started_at"]) >= committed_at, "plan selected after first access started")
        identity = load(pinned_file(activation.root, index[arm]["identity"]))
        require(identity["artifacts"].get("preaccess") == activation.preaccess_pin,
                "first identity did not consume this preaccess commitment")
    if candidate is not None:
        selection_matches(plan["second"][candidate["arm"]], candidate)
    return plan["second"]
