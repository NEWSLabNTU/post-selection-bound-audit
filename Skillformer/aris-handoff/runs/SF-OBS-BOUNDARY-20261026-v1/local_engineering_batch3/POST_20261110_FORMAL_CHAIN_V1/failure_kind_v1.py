# -*- coding: utf-8 -*-
"""Failure classes and kinds for the step-2 chain: one shared source of truth (package 1 round 2; Codex P1 round 1
finding 7, with the evidence key sets of findings 5 and 6; 2026-11-13).

General rule (finding 7). A failure kind that any consumer acts on (the registered infrastructure retry, the
recorder's lost-row allowance, the pause class) is a pure function of evidence recorded in the same record: the
exception's qualified type chain, its recorded message (str(exc)[:2000], the same string written to `error`) and the
check-origin flag. Producers (trainer v8, run v17) compute it with `classify_exception`; every validator and decision
point (stage v19, artifacts v8, eng_gates v2) recomputes it with `verify_kind`; a record whose kind differs from the
recomputation is refused. A NUMERIC exception is never labelled OTHER.

Precedence for OTHER (trainer v7's order; only the two memory predicates are narrowed):
  1. raised by the caller's own budget check, or a BoundaryError whose message is a budget message
     -> time_or_authorization_limit
  2. KeyboardInterrupt / SystemExit -> interrupted
  3. torch.OutOfMemoryError whose message starts with "CUDA out of memory" -> gpu_out_of_memory
  4. MemoryError -> host_out_of_memory (a real torch CPU-allocator capture on 241 may extend this later; until then
     only MemoryError chains are host OOM evidence)
  5. OSError -> io_error
  6. InvalidNorm -> invalid_total_norm
  7. BoundaryError -> configuration_or_contract
  8. anything else -> other_exception
Trainer v8's NUMERIC-FIRST latch (finding 6) precedes all of these and lives in the trainer.

Memory-like failures outside rules 3-4 (for example RuntimeError "CUDA error: out of memory", cuBLAS/cuDNN
allocation failures) keep their kind (usually other_exception: stop and report). `memory_like` only labels them for
the report, so that a user ruling, if the user adopts one, can be based on pre-listed evidence; it changes no kind.

Evidence key sets (merge of findings 5, 6 and 7, conflict C6):
- OTHER: exactly {update, phase, check, tensors, exception_types, raised_by_check}, optionally v0_scan.
- OTHER fallback (classify itself failed and no numeric latch was set): exactly {update, phase, check, tensors,
  classification_error}, optionally v0_scan; check == "classification_failed"; kind other_exception.
- NUMERIC: {update, phase, check, tensors, ended_by} + the kind's own keys, optionally classification_error.
Detailed numeric content checks (tensor rows, V0 scan arithmetic, placement) stay in artifacts v8.
Pure standard library plus formal_data_boundary_v3 (no torch), so the scheduler side can import it.
"""
from __future__ import annotations

from formal_data_boundary_v3 import BoundaryError

SCHEMA = "skillformer_failure_kind_v1"
MESSAGE_LIMIT = 2000
CLASSIFICATION_ERROR_LIMIT = 200
NUMERIC_KINDS = ("nonfinite_loss", "nonfinite_gradient_element", "nonfinite_total_norm_fp64",
                 "nonfinite_parameter_or_optimizer_state", "nonfinite_v0_prediction")
OTHER_KINDS = ("time_or_authorization_limit", "interrupted", "gpu_out_of_memory", "host_out_of_memory", "io_error",
               "invalid_total_norm", "configuration_or_contract", "other_exception")
OOM_KINDS = ("gpu_out_of_memory", "host_out_of_memory")
BUDGET_MESSAGES = ("training time budget exceeded", "training authorization expired")
EVIDENCE_CHECKS = {"nonfinite_loss": "loss_finite", "nonfinite_gradient_element": "gradient_elements_finite",
                   "nonfinite_total_norm_fp64": "total_norm_fp64_finite",
                   "nonfinite_parameter_or_optimizer_state": "parameters_and_adamw_state_finite",
                   "nonfinite_v0_prediction": "v0_prediction_and_ade_finite"}
NUMERIC_BASE_KEYS = frozenset({"update", "phase", "check", "tensors", "ended_by"})
NUMERIC_KIND_KEYS = {"nonfinite_loss": frozenset({"loss"}),
                     "nonfinite_gradient_element": frozenset(),
                     "nonfinite_total_norm_fp64": frozenset({"total_norm_fp64"}),
                     "nonfinite_parameter_or_optimizer_state": frozenset(),
                     "nonfinite_v0_prediction": frozenset({"records", "records_examined", "nonfinite_records",
                                                           "ade_finite", "failing_batch_start"})}
OTHER_KEYS = frozenset({"update", "phase", "check", "tensors", "exception_types", "raised_by_check"})
FALLBACK_KEYS = frozenset({"update", "phase", "check", "tensors", "classification_error"})
OPTIONAL_OTHER = frozenset({"v0_scan"})
OPTIONAL_NUMERIC = frozenset({"classification_error"})
FALLBACK_CHECK = "classification_failed"
GPU_OOM_TYPE = "torch.OutOfMemoryError"  # the trainer asserts this at import against the real torch class
GPU_OOM_PREFIX = "CUDA out of memory"
MEMORY_LIKE_PATTERNS = (  # (label, exact first type, needle, anchored): report labels only; none changes a kind
    ("torch_oom_unanchored_message", GPU_OOM_TYPE, "", False),
    ("cuda_error_out_of_memory", "builtins.RuntimeError", "CUDA error: out of memory", True),
    ("cublas_alloc_failed", "builtins.RuntimeError", "CUBLAS_STATUS_ALLOC_FAILED", False),
    ("cudnn_alloc_failed", "builtins.RuntimeError", "CUDNN_STATUS_ALLOC_FAILED", False),
    ("cudnn_not_enough_workspace", "builtins.RuntimeError", "CUDNN_STATUS_NOT_ENOUGH_WORKSPACE", False),
)
TYPE_CHAIN_MAX, TYPE_NAME_MAX = 32, 256


class KindInputError(ValueError):
    """Malformed input to the kind function."""


class KindEvidenceError(ValueError):
    """A recorded class, kind or evidence that the shared function does not reproduce."""


class NumericFailure(BoundaryError):
    """One of the five registered numerical fail-stops; `kind` and `evidence` go into the failure report.
    Constructor and validation verbatim from formal_s6_train_v7.py:84-91."""

    def __init__(self, message, kind, evidence):
        super().__init__(message)
        if kind not in NUMERIC_KINDS or not {"update", "phase", "check", "tensors"} <= set(evidence):
            raise BoundaryError("malformed numeric failure: " + str(kind))
        self.kind, self.evidence = kind, evidence


class InvalidNorm(BoundaryError):
    """A total norm that finite gradient elements cannot produce (FP32 NaN or -inf; FP64 not positive)."""


def qualified(cls):
    return cls.__module__ + "." + cls.__qualname__


BOUNDARY = qualified(BoundaryError)
NUMERIC = qualified(NumericFailure)
INVALID_NORM = qualified(InvalidNorm)


def exception_types(exc):
    """Qualified names over the exception's MRO, without object; the last entry is builtins.BaseException."""
    return [qualified(cls) for cls in type(exc).__mro__ if cls is not object]


def _types_ok(types):
    return (isinstance(types, list) and 1 <= len(types) <= TYPE_CHAIN_MAX
            and all(isinstance(name, str) and 1 <= len(name) <= TYPE_NAME_MAX for name in types)
            and types[-1] == "builtins.BaseException" and len(set(types)) == len(types))


def other_kind(types, message, raised_by_check):
    """The OTHER kind as a pure function of the recorded evidence (rules 1-8 of the module docstring)."""
    if not _types_ok(types):
        raise KindInputError("exception type chain is malformed")
    if not isinstance(message, str) or len(message) > MESSAGE_LIMIT:
        raise KindInputError("message is not a string of at most %d characters" % MESSAGE_LIMIT)
    if type(raised_by_check) is not bool:
        raise KindInputError("raised_by_check is not a bool")
    if NUMERIC in types:
        raise KindInputError("a numeric failure is never classified as OTHER")
    if raised_by_check or (types[0] == BOUNDARY and message in BUDGET_MESSAGES):
        return "time_or_authorization_limit"
    if "builtins.KeyboardInterrupt" in types or "builtins.SystemExit" in types:
        return "interrupted"
    if GPU_OOM_TYPE in types and message.startswith(GPU_OOM_PREFIX):
        return "gpu_out_of_memory"
    if "builtins.MemoryError" in types:
        return "host_out_of_memory"
    if "builtins.OSError" in types:
        return "io_error"
    if INVALID_NORM in types:
        return "invalid_total_norm"
    if BOUNDARY in types:
        return "configuration_or_contract"
    return "other_exception"


def memory_like(types, message):
    """Report label for a memory-like failure outside the registered OOM evidence, or None. Changes no kind."""
    if not _types_ok(types) or not isinstance(message, str):
        return None
    if GPU_OOM_TYPE in types and message.startswith(GPU_OOM_PREFIX):
        return None  # registered OOM evidence (rule 3), not merely memory-like
    for label, type_name, needle, anchored in MEMORY_LIKE_PATTERNS:
        if types[0] == type_name and (message.startswith(needle) if anchored else needle in message):
            return label
    return None


def classify_exception(exc, *, raised_by_check):
    """(failure_class, failure_kind, core_evidence, message) for the exception that ended a run. Producers write
    `message` to the record's `error` and add update/phase (and v0_scan where it applies) to the core evidence."""
    if type(raised_by_check) is not bool:
        raise KindInputError("raised_by_check is not a bool")
    message = str(exc)[:MESSAGE_LIMIT]
    if isinstance(exc, NumericFailure):
        return "NUMERIC", exc.kind, dict(exc.evidence), message
    types = exception_types(exc)
    kind = other_kind(types, message, raised_by_check)
    core = {"check": type(exc).__name__, "tensors": [], "exception_types": types, "raised_by_check": raised_by_check}
    return "OTHER", kind, core, message


def fallback_evidence(update, phase, classification_error, v0_scan=None):
    """The OTHER fallback form, used only when classification itself failed and no numeric latch is set."""
    evidence = {"update": update, "phase": phase, "check": FALLBACK_CHECK, "tensors": [],
                "classification_error": (str(classification_error)[:CLASSIFICATION_ERROR_LIMIT]
                                         or type(classification_error).__name__)}
    if v0_scan is not None:
        evidence["v0_scan"] = dict(v0_scan)
    return evidence


def _require(ok, message):
    if not ok:
        raise KindEvidenceError(message)


def verify_kind(failure_class, failure_kind, error, evidence):
    """Recompute and check the class and kind from the record's own evidence. Raises KindEvidenceError."""
    _require(isinstance(evidence, dict), "failure evidence is not an object")
    _require(isinstance(error, str) and len(error) <= MESSAGE_LIMIT, "error is not a string of the recorded length")
    keys = set(evidence)
    if failure_class == "NUMERIC":
        _require(failure_kind in NUMERIC_KINDS, "numeric kind not registered")
        required = NUMERIC_BASE_KEYS | NUMERIC_KIND_KEYS[failure_kind]
        _require(required <= keys and keys <= required | OPTIONAL_NUMERIC, "numeric evidence keys differ")
        _require(evidence["check"] == EVIDENCE_CHECKS[failure_kind], "numeric evidence check differs from its kind")
        _require(isinstance(evidence["ended_by"], str) and evidence["ended_by"], "numeric evidence names no ended_by")
        _require(isinstance(evidence["tensors"], list), "numeric evidence tensors is not a list")
        if "classification_error" in evidence:
            _require(isinstance(evidence["classification_error"], str) and evidence["classification_error"]
                     and len(evidence["classification_error"]) <= CLASSIFICATION_ERROR_LIMIT,
                     "classification_error differs")
        return "NUMERIC"
    _require(failure_class == "OTHER", "failure class is neither NUMERIC nor OTHER")
    _require(failure_kind in OTHER_KINDS, "other kind not registered")
    _require(evidence.get("tensors") == [], "OTHER evidence carries tensors")
    if evidence.get("check") == FALLBACK_CHECK and "classification_error" in evidence:
        _require(FALLBACK_KEYS <= keys and keys <= FALLBACK_KEYS | OPTIONAL_OTHER, "fallback evidence keys differ")
        _require(isinstance(evidence["classification_error"], str) and evidence["classification_error"]
                 and len(evidence["classification_error"]) <= CLASSIFICATION_ERROR_LIMIT,
                 "classification_error differs")
        _require(failure_kind == "other_exception", "fallback evidence must carry kind other_exception")
        return "OTHER"
    _require(OTHER_KEYS <= keys and keys <= OTHER_KEYS | OPTIONAL_OTHER, "OTHER evidence keys differ")
    types = evidence["exception_types"]
    _require(_types_ok(types), "exception type chain is malformed")
    _require(NUMERIC not in types, "a numeric failure is recorded as OTHER")
    _require(type(evidence["raised_by_check"]) is bool, "raised_by_check is not a bool")
    _require(evidence["check"] == types[0].rsplit(".", 1)[-1], "evidence check differs from the exception type")
    try:
        recomputed = other_kind(types, error, evidence["raised_by_check"])
    except KindInputError as exc:
        raise KindEvidenceError("kind not recomputable: " + str(exc)) from exc
    _require(recomputed == failure_kind, "recorded kind %s differs from the recomputed %s" % (failure_kind, recomputed))
    return "OTHER"


def retry_evidence(failure_class, failure_kind, error, evidence):
    """True only for a verified OTHER failure whose kind is registered OOM evidence (the retry is decided elsewhere,
    with the registered count)."""
    return verify_kind(failure_class, failure_kind, error, evidence) == "OTHER" and failure_kind in OOM_KINDS


class CheckGuard:
    """Wrap a budget check so the caller can tell whether the exception that ended a run came from it."""

    def __init__(self, check):
        self._check, self.raised = check, None

    def __call__(self):
        try:
            return self._check()
        except BaseException as exc:
            self.raised = exc
            raise


def guard_check(check):
    return CheckGuard(check)
