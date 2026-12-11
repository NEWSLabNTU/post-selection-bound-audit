"""Validate independently pinned arm receipts and their saved artifacts."""

from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path

import numpy as np

from .common import IntegrityError, PendingEvidence, digest, finite, load, object_digest, require, valid_sha


ARMS = ("M_X", "M_Y")
STAGES = ("identity", "f3", "score", "t6", "reconcile", "seal")
PURPOSES = {"identity": "label_free_acceptance", "f3": "minimum_usability_gate",
            "score": "scoring", "t6": "scoring", "reconcile": "scoring", "seal": "restricted_evaluation"}
ARITHMETIC = {
    "dtype": "numpy.float64",
    "rng": "numpy.random.Generator(numpy.random.PCG64(20261120))",
    "draws": 9999,
    "block_order": ["X", "Y", "other"],
    "day_order": "UTF-8 byte ascending",
    "variance": "numpy.var(x, axis=-1, dtype=numpy.float64, ddof=1)",
    "zero_se": "exact",
    "quantile": "linear",
}


@dataclass(frozen=True)
class VerifiedPair:
    state: str
    references: dict
    inputs_sha256: str
    detail: str
    f3_failures: dict = field(default_factory=dict)


def check_time(value):
    require(isinstance(value, str), "receipt time missing")
    try:
        stamp = datetime.fromisoformat(value)
    except ValueError as exc:
        raise IntegrityError("invalid receipt time") from exc
    require(stamp.tzinfo is not None, "receipt timestamp lacks offset")
    return stamp


def check_candidate(candidate):
    require(isinstance(candidate, dict) and candidate.get("arm") in ARMS, "candidate arm missing")
    require(candidate.get("seed") in (20261007, 20261008) and candidate.get("epoch") == 100, "candidate seed or epoch differs")
    require(isinstance(candidate.get("native_run_id"), str) and bool(candidate["native_run_id"]), "run identity missing")
    for key in ("checkpoint_sha256", "cut_sha256", "recipe_sha256"):
        require(valid_sha(candidate.get(key)), f"candidate {key} missing")
    require(type(candidate.get("expected_windows")) is int and candidate["expected_windows"] > 0,
            "candidate window population missing")
    return candidate


def verify_artifacts(root, references):
    require(isinstance(references, dict) and bool(references), "receipt artifact set empty")
    output = {}
    for role, record in references.items():
        require(isinstance(record, dict) and valid_sha(record.get("sha256")), "artifact digest missing")
        relative = Path(record.get("path", ""))
        require(not relative.is_absolute() and relative.parts and ".." not in relative.parts, "unsafe artifact path")
        path = root / relative
        require(path.is_file() and not path.is_symlink() and path.resolve().is_relative_to(root), "artifact outside evidence root")
        require(digest(path) == record["sha256"], "artifact bytes differ")
        output[role] = path
    return output


def _verify_stage(stage, receipt, files, expected_windows):
    """Return the disposition and any reasons derived from validated F3 comparisons."""
    require(stage in STAGES, "unknown evidence stage")
    process = load(files["raw_process"])
    require(isinstance(process, dict), "stage process must be an object")
    require(type(process.get("rc")) is int and process["rc"] == 0 and process.get("candidate") == receipt["candidate"]
            and process.get("implementation_sha256") == receipt["implementation_sha256"]
            and process.get("inputs_sha256") == receipt["inputs_sha256"]
            and process.get("purpose") == receipt["purpose"], "stage producer provenance differs")
    require(check_time(process["started_at"]) <= check_time(process["ended_at"]) <= check_time(receipt["created_at"]),
            "stage producer timestamp order differs")
    require(receipt.get("status") in ("pass", "fail"), "stage disposition missing")
    if stage != "f3":
        require(receipt["status"] == "pass", "non-F3 stage has no passed disposition")
    if stage == "identity":
        require(receipt.get("epoch") == 100 and receipt.get("label_free_checks") == "pass", "identity acceptance incomplete")
        proof = load(files["identity_acceptance"])
        require(isinstance(proof, dict), "identity proof must be an object")
        require(proof.get("candidate") == receipt["candidate"] and proof.get("epoch") == 100
                and proof.get("checks") == {key: "pass" for key in ("T1", "T2", "T3", "T4", "T5", "permutation", "batch_flip")},
                "label-free identity evidence missing")
    elif stage == "f3":
        result = load(files["f3_result"])
        require(isinstance(result, dict), "F3 result must be an object")
        gate = result["minimum_usability_gate"]
        require(isinstance(gate, dict), "F3 gate must be an object")
        require(type(gate.get("passed")) is bool and isinstance(gate.get("comparisons"), dict)
                and set(gate["comparisons"]) == {"top1_vs_cv", "minade6_vs_k6"},
                "F3 comparisons incomplete")
        failures = {}
        for name, comparison in gate["comparisons"].items():
            require(isinstance(comparison, dict) and type(comparison.get("computable")) is bool,
                    "F3 comparison computability missing")
            if comparison["computable"]:
                require(finite(comparison.get("mean_mm")) and finite(comparison.get("upper_mm")),
                        "F3 computable comparison is nonfinite")
                mean_ok = comparison["mean_mm"] < 0
                upper_ok = comparison["upper_mm"] < 0
                passed = mean_ok and upper_ok
                if not passed:
                    reason = "upper_not_below_zero" if mean_ok else "mean_not_below_zero" if upper_ok else "mean_and_upper_not_below_zero"
                    failures[name] = {"kind": "threshold_not_met", "reason": reason}
            else:
                require(comparison.get("mean_mm") is None and comparison.get("upper_mm") is None
                        and isinstance(comparison.get("reason"), str) and bool(comparison["reason"]),
                        "F3 unavailable comparison lacks its reason")
                passed = False
                failures[name] = {"kind": "not_computable", "reason": comparison["reason"]}
            if "passed" in comparison:
                require(type(comparison["passed"]) is bool and comparison["passed"] == passed,
                        "F3 comparison disposition contradicts its values")
        require(gate["passed"] == (not failures), "F3 overall disposition contradicts its comparisons")
        require(receipt["status"] == ("pass" if gate["passed"] else "fail"),
                "F3 receipt disposition contradicts its result")
        require(receipt.get("support") == "development_matched", "F3 support differs")
        return receipt["status"], failures
    elif stage == "score":
        result = load(files["score_summary"])
        require(isinstance(result, dict), "score summary must be an object")
        require(result.get("windows") == expected_windows and 0 < result.get("scorable", 0) <= expected_windows,
                "score window coverage missing")
        require({"score_actions", "score_windows"} <= set(files), "score raw files missing")
    elif stage == "t6":
        result = load(files["t6_result"])
        require(isinstance(result, dict), "T6 result must be an object")
        require(result.get("pass") is True and result.get("checked_windows") == expected_windows,
                "T6 receipt lacks window coverage")
        require(finite(result.get("max_residual_mm")) and 0 <= result["max_residual_mm"] <= 1e-6, "T6 residual invalid")
    elif stage == "reconcile":
        result = load(files["reconciliation"])
        require(isinstance(result, dict), "reconciliation must be an object")
        require(result.get("status") == "pass" and result.get("windows") == expected_windows,
                "same-arm reconciliation missing")
        for metric in ("J", "H", "Hdel"):
            row = result["comparison"][metric]
            require(isinstance(row, dict), "reference comparison must be an object")
            require(row.get("equal_count") == expected_windows and finite(row.get("max_abs_diff_mm")) and
                    0 <= row["max_abs_diff_mm"] <= 1e-9, "same-arm reference mismatch")
        require(result.get("structural_zeros_checked") is True and result.get("keys_and_order_checked") is True,
                "reference coverage or structural zero evidence missing")
    elif stage == "seal":
        record = load(files["seal_record"])
        require(isinstance(record, dict), "seal record must be an object")
        require(record.get("state") == "sealed" and record.get("payload_sha256") == receipt.get("sealed_payload_sha256")
                and valid_sha(record.get("payload_sha256")), "seal completion not verified")
        require(digest(files["sealed_payload"]) == record["payload_sha256"], "sealed payload bytes differ")
    return "pass", {}


def verify_stage(stage, receipt, files, expected_windows):
    """Return pass or a consistent scientific F3 fail after artifact validation."""
    disposition, _ = _verify_stage(stage, receipt, files, expected_windows)
    return disposition


def verify_process_order(previous_receipt, previous_files, current_receipt, current_files):
    """An actual stage must start after its prerequisite completed and was receipted."""
    previous = load(previous_files["raw_process"])
    current = load(current_files["raw_process"])
    started = check_time(current["started_at"])
    require(started >= check_time(previous["ended_at"]) and
            started >= check_time(previous_receipt["created_at"]), "actual stage began before prerequisite evidence")
    require(check_time(current_receipt["created_at"]) >= check_time(previous_receipt["created_at"]),
            "stage receipt time order differs")


def _receipt(root, reference):
    require(isinstance(reference, dict) and valid_sha(reference.get("sha256")), "receipt pin missing")
    relative = Path(reference.get("path", ""))
    require(not relative.is_absolute() and relative.parts and ".." not in relative.parts, "unsafe receipt path")
    path = root / relative
    if not path.exists():
        raise PendingEvidence("referenced receipt has not been issued")
    require(path.is_file() and not path.is_symlink() and path.resolve().is_relative_to(root), "receipt path invalid")
    actual = digest(path)
    require(actual == reference["sha256"], "receipt SHA differs")
    record = load(path)
    require(isinstance(record, dict), "receipt must be an object")
    return actual, record


def _check_record(stage, record, candidate, implementation_sha256, inputs_sha256):
    require(record.get("schema") == "cl417-arm-receipt-v1" and record.get("stage") == stage
            and record.get("purpose") == PURPOSES[stage] and record.get("candidate") == candidate,
            "receipt purpose or candidate differs")
    require(record.get("implementation_sha256") == implementation_sha256
            and record.get("inputs_sha256") == inputs_sha256, "receipt input or implementation differs")
    require(record.get("numpy") == np.__version__ and record.get("arithmetic") == ARITHMETIC,
            "receipt numerical environment differs")
    check_time(record.get("created_at"))
    if stage == "identity":
        require(record.get("previous_sha256") is None, "first stage has a predecessor")
    else:
        require(valid_sha(record.get("previous_sha256")), "stage predecessor digest missing")


def verify_pair(root, expected_candidates, pins, implementation_sha256, inputs_sha256, *, expected_seed=20261007):
    """Scan every supplied item before aggregating integrity over pending evidence."""
    actual_refs, all_facts, f3_failures = {}, {}, {}
    damaged, pending = False, False
    try:
        root = Path(root).resolve(strict=True)
        require(valid_sha(implementation_sha256) and valid_sha(inputs_sha256), "implementation or input digest missing")
        require(isinstance(expected_candidates, dict) and tuple(expected_candidates) == ARMS,
                "exactly two ordered arms required")
        require(type(expected_seed) is int and expected_seed in (20261007, 20261008), "unregistered pair role")
        require(isinstance(pins, dict) and set(pins) <= set(ARMS), "receipt arms differ")
        for arm, candidate in expected_candidates.items():
            try:
                check_candidate(candidate)
                require(candidate["arm"] == arm and candidate["seed"] == expected_seed, "candidate pair role differs")
            except (IntegrityError, KeyError, TypeError, ValueError):
                damaged = True
            refs, facts = {}, {}
            f3_failure = None
            arm_pins = pins.get(arm, {})
            if not isinstance(arm_pins, dict):
                damaged = True
                arm_pins = {}
            if set(arm_pins) - set(STAGES):
                damaged = True
            for stage in STAGES:
                if stage not in arm_pins:
                    pending = True
                    continue
                try:
                    actual, record = _receipt(root, arm_pins[stage])
                    _check_record(stage, record, candidate, implementation_sha256, inputs_sha256)
                    artifacts = verify_artifacts(root, record.get("artifacts"))
                    disposition, comparisons = _verify_stage(stage, record, artifacts, candidate["expected_windows"])
                    refs[stage] = actual
                    facts[stage] = (record, artifacts, disposition)
                    if disposition == "fail":
                        pending = True
                        f3_failure = {"receipt": dict(arm_pins[stage]), "result": dict(record["artifacts"]["f3_result"]),
                                      "comparisons": comparisons}
                except PendingEvidence:
                    pending = True
                except (IntegrityError, KeyError, TypeError, ValueError, OSError):
                    damaged = True
            # Scan links only after each present stage has been independently checked.
            present = [stage for stage in STAGES if stage in facts]
            for before, after in zip(present, present[1:]):
                try:
                    verify_process_order(facts[before][0], facts[before][1], facts[after][0], facts[after][1])
                    require(facts[before][2] == "pass", "later evidence exists after a failed prerequisite")
                except (IntegrityError, KeyError, TypeError, ValueError, OSError):
                    damaged = True
            for before, after in zip(STAGES, STAGES[1:]):
                if before in facts and after in facts:
                    try:
                        require(facts[after][0]["previous_sha256"] == refs[before], "receipt chain changed")
                    except (IntegrityError, KeyError, TypeError, ValueError, OSError):
                        damaged = True
            if "seal" in facts:
                try:
                    sealed = facts["seal"][0]
                    claimed = sealed.get("gate_receipts")
                    require(isinstance(claimed, dict) and set(claimed) == set(STAGES[:-1])
                            and all(valid_sha(value) for value in claimed.values()), "seal receipt inventory differs")
                    require(all(claimed[stage] == sha for stage, sha in refs.items() if stage != "seal"),
                            "seal does not bind the current arm evidence")
                except (IntegrityError, KeyError, TypeError, ValueError, OSError):
                    damaged = True
            # An otherwise valid F3 result cannot establish failure without its identity premise.
            # Any contradictory link or damaged artifact still wins at the pair level below.
            if f3_failure is not None and "identity" in facts:
                f3_failures[arm] = f3_failure
            actual_refs[arm] = refs
            all_facts[arm] = facts
    except (IntegrityError, KeyError, TypeError, ValueError, OSError) as exc:
        return VerifiedPair("integrity_stop", {}, inputs_sha256, type(exc).__name__)
    if damaged:
        return VerifiedPair("integrity_stop", {}, inputs_sha256, "invalid_present_evidence")
    if pending or any(set(facts) != set(STAGES) for facts in all_facts.values()):
        return VerifiedPair("pending", {}, inputs_sha256, "required_evidence_or_scientific_gate_pending", f3_failures)
    return VerifiedPair("ready", actual_refs, inputs_sha256, "verified")


def pair_receipt_identity(verified):
    require(verified.state == "ready" and set(verified.references) == set(ARMS), "pair lacks two validated arms")
    return object_digest({"inputs_sha256": verified.inputs_sha256, "gates": verified.references})
