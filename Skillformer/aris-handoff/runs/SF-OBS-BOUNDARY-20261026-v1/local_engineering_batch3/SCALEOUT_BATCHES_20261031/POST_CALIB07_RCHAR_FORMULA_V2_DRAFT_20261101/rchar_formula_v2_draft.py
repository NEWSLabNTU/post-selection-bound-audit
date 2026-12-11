"""Inactive, standard-library-only arithmetic model for rchar formula v2.

This module is a review artifact.  It is deliberately not imported by the
production driver/worker and refuses to calculate a candidate limit while the
record coefficient is unset.
"""

MIB = 1 << 20
GIB = 1 << 30

FORMULA_VERSION = "rchar_limit_v2_draft_20261101"
FORMULA_ACTIVATED = False
COEFFICIENT_STATUS = "UNSET_PENDING_FIRST_A"
CALIB04_STATUS = "LOCKED_PENDING_REVIEWED_FORMULA"

CURRENT_RCHAR_MULTIPLIER = 4
CURRENT_RCHAR_FIXED_BYTES = 512 * MIB
PHYSICAL_READ_FIXED_BYTES = 2 * GIB

IO_GATES = {
    "start_io_some_avg60_max": 2.0,
    "start_io_full_avg60_max": 1.0,
    "consecutive_start_samples": 2,
    "hard_io_some_avg60_max": 10.0,
    "hard_io_full_avg60_max": 5.0,
}


class DraftInactiveError(ValueError):
    """Raised when an unset draft coefficient is used as an executable limit."""


def _positive_int(name, value):
    if type(value) is not int or value <= 0:
        raise ValueError("%s must be a positive non-boolean integer" % name)
    return value


def current_rchar_base_bytes(shard_bytes, map_bytes):
    """Return the unchanged production-v11 rchar formula."""
    shard = _positive_int("shard_bytes", shard_bytes)
    map_size = _positive_int("map_bytes", map_bytes)
    return CURRENT_RCHAR_MULTIPLIER * (shard + map_size) + CURRENT_RCHAR_FIXED_BYTES


def physical_read_limit_bytes(shard_bytes, map_bytes):
    """Return the unchanged production-v11 physical-read formula."""
    shard = _positive_int("shard_bytes", shard_bytes)
    map_size = _positive_int("map_bytes", map_bytes)
    return shard + map_size + PHYSICAL_READ_FIXED_BYTES


def candidate_rchar_limit_bytes(
        shard_bytes, map_bytes, record_budget, record_term_bytes_per_record=None):
    """Calculate the draft formula only with an explicitly supplied coefficient.

    ``record_budget`` is the pre-run pinned ``max_records`` value, never the
    post-run observed record count.  The default intentionally fails closed.
    """
    records = _positive_int("record_budget", record_budget)
    if record_term_bytes_per_record is None:
        raise DraftInactiveError(COEFFICIENT_STATUS)
    coefficient = _positive_int(
        "record_term_bytes_per_record", record_term_bytes_per_record)
    return current_rchar_base_bytes(shard_bytes, map_bytes) + coefficient * records


def descriptor():
    """Return a JSON-serializable, non-executable description of the draft."""
    return {
        "schema": "skillformer_rchar_formula_v2_draft_v1",
        "formula_version": FORMULA_VERSION,
        "formula_activated": FORMULA_ACTIVATED,
        "coefficient_status": COEFFICIENT_STATUS,
        "record_budget_binding": "pre_run_pinned_max_records",
        "record_term_bytes_per_record": None,
        "current_base": {
            "shard_map_multiplier": CURRENT_RCHAR_MULTIPLIER,
            "fixed_bytes": CURRENT_RCHAR_FIXED_BYTES,
        },
        "physical_read": {
            "formula": "shard_bytes + map_bytes + fixed_bytes",
            "fixed_bytes": PHYSICAL_READ_FIXED_BYTES,
            "unchanged": True,
        },
        "io_gates": dict(IO_GATES),
        "calib04_status": CALIB04_STATUS,
    }
