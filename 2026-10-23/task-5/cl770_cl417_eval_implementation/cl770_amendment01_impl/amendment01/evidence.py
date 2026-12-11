"""Validate independently pinned arm receipts and their saved artifacts."""

from dataclasses import dataclass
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


def verify_stage(stage, receipt, files, expected_windows):
    process = load(files["raw_process"])
    require(process.get("rc") == 0 and process.get("candidate") == receipt["candidate"]
            and process.get("implementation_sha256") == receipt["implementation_sha256"]
            and process.get("inputs_sha256") == receipt["inputs_sha256"]
            and process.get("purpose") == receipt["purpose"], "stage producer provenance differs")
    require(check_time(process["started_at"]) <= check_time(process["ended_at"]) <= check_time(receipt["created_at"]),
            "stage producer timestamp order differs")
    passed = receipt.get("status") == "pass"
    require(passed, "stage has no passed disposition")
    if stage == "identity":
        require(receipt.get("epoch") == 100 and receipt.get("label_free_checks") == "pass", "identity acceptance incomplete")
        proof = load(files["identity_acceptance"])
        require(proof.get("candidate") == receipt["candidate"] and proof.get("epoch") == 100
                and proof.get("checks") == {key: "pass" for key in ("T1", "T2", "T3", "T4", "T5", "permutation", "batch_flip")},
                "label-free identity evidence missing")
    elif stage == "f3":
        result = load(files["f3_result"])
        gate = result["minimum_usability_gate"]
        if gate.get("passed") is False:
            raise PendingEvidence("same-arm F3 did not pass")
        require(gate.get("passed") is True and set(gate["comparisons"]) == {"top1_vs_cv", "minade6_vs_k6"},
                "F3 comparisons incomplete")
        for comparison in gate["comparisons"].values():
            require(comparison.get("computable") is True and finite(comparison.get("mean_mm"))
                    and finite(comparison.get("upper_mm")) and comparison["mean_mm"] < 0 and comparison["upper_mm"] < 0,
                    "F3 did not pass both original comparisons")
        require(receipt.get("support") == "development_matched", "F3 support differs")
    elif stage == "score":
        result = load(files["score_summary"])
        require(result.get("windows") == expected_windows and 0 < result.get("scorable", 0) <= expected_windows,
                "score window coverage missing")
        require({"score_actions", "score_windows"} <= set(files), "score raw files missing")
    elif stage == "t6":
        result = load(files["t6_result"])
        require(result.get("pass") is True and result.get("checked_windows") == expected_windows,
                "T6 receipt lacks window coverage")
        require(finite(result.get("max_residual_mm")) and 0 <= result["max_residual_mm"] <= 1e-6, "T6 residual invalid")
    elif stage == "reconcile":
        result = load(files["reconciliation"])
        require(result.get("status") == "pass" and result.get("windows") == expected_windows,
                "same-arm reconciliation missing")
        for metric in ("J", "H", "Hdel"):
            row = result["comparison"][metric]
            require(row.get("equal_count") == expected_windows and finite(row.get("max_abs_diff_mm")) and
                    0 <= row["max_abs_diff_mm"] <= 1e-9, "same-arm reference mismatch")
        require(result.get("structural_zeros_checked") is True and result.get("keys_and_order_checked") is True,
                "reference coverage or structural zero evidence missing")
    elif stage == "seal":
        record = load(files["seal_record"])
        require(record.get("state") == "sealed" and record.get("payload_sha256") == receipt.get("sealed_payload_sha256")
                and valid_sha(record.get("payload_sha256")), "seal completion not verified")
        require(digest(files["sealed_payload"]) == record["payload_sha256"], "sealed payload bytes differ")


def verify_pair(root, expected_candidates, pins, implementation_sha256, inputs_sha256):
    """Missing items yield pending. Changed, failed or cross-arm evidence is an integrity stop."""
    root = Path(root).resolve(strict=True)
    actual_refs = {}
    try:
        require(valid_sha(implementation_sha256) and valid_sha(inputs_sha256), "implementation or input digest missing")
        require(tuple(expected_candidates) == ARMS, "exactly two ordered arms required")
        for arm, candidate in expected_candidates.items():
            check_candidate(candidate)
            require(candidate["arm"] == arm, "candidate identity swapped")
            if arm not in pins:
                raise PendingEvidence("missing arm receipts")
            previous = None
            prior_time = None
            refs = {}
            for stage in STAGES:
                if stage not in pins[arm]:
                    raise PendingEvidence("missing required stage")
                reference = pins[arm][stage]
                require(valid_sha(reference.get("sha256")), "receipt pin missing")
                path = root / reference["path"]
                require(path.is_file() and not path.is_symlink() and path.resolve().is_relative_to(root), "receipt path invalid")
                actual = digest(path)
                require(actual == reference["sha256"], "receipt SHA differs")
                record = load(path)
                require(record.get("schema") == "cl417-arm-receipt-v1" and record.get("stage") == stage
                        and record.get("purpose") == PURPOSES[stage] and record.get("candidate") == candidate,
                        "receipt purpose or candidate differs")
                require(record.get("implementation_sha256") == implementation_sha256
                        and record.get("inputs_sha256") == inputs_sha256, "receipt input or implementation differs")
                require(record.get("numpy") == np.__version__ and record.get("arithmetic") == ARITHMETIC,
                        "receipt numerical environment differs")
                require(record.get("previous_sha256") == previous, "receipt chain changed")
                stamp = check_time(record.get("created_at"))
                require(prior_time is None or stamp >= prior_time, "stage time order differs")
                artifacts = verify_artifacts(root, record.get("artifacts"))
                verify_stage(stage, record, artifacts, candidate["expected_windows"])
                refs[stage] = actual
                previous, prior_time = actual, stamp
            sealed = load(root / pins[arm]["seal"]["path"])
            require(sealed.get("gate_receipts") == {s: refs[s] for s in STAGES[:-1]}, "seal does not bind the full arm chain")
            actual_refs[arm] = refs
        require(expected_candidates["M_X"]["seed"] == expected_candidates["M_Y"]["seed"], "pair seeds differ")
        return VerifiedPair("ready", actual_refs, inputs_sha256, "verified")
    except PendingEvidence as exc:
        return VerifiedPair("pending", {}, inputs_sha256, str(exc))
    except (IntegrityError, KeyError, TypeError, ValueError, OSError) as exc:
        return VerifiedPair("integrity_stop", {}, inputs_sha256, type(exc).__name__)


def pair_receipt_identity(verified):
    require(verified.state == "ready" and set(verified.references) == set(ARMS), "pair lacks two validated arms")
    return object_digest({"inputs_sha256": verified.inputs_sha256, "gates": verified.references})
