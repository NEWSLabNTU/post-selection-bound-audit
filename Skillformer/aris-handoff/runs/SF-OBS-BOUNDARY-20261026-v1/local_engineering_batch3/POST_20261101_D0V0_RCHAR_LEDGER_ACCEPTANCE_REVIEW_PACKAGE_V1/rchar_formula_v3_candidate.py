"""Inactive seven-point candidate for the next rchar hard-limit formula.

This review artifact is deliberately not imported by the production driver,
worker, supervisor, or policy.  The coefficient is an auditable empirical
ceiling from seven accepted D0/V0 parents, not a statistical guarantee.
"""
from __future__ import annotations


MIB = 1 << 20
GIB = 1 << 30

FORMULA_VERSION = "rchar_limit_v3_seven_point_candidate_20261101"
FORMULA_ACTIVATED = False
ACTIVATION_STATUS = "REVIEW_CANDIDATE_NOT_ACTIVATED"
SOURCE_POINTS_SHA256 = "4f22333023ab74bfff3ad4905e427c59b162ed095cccccb0e964aa72ee659541"
SOURCE_POINT_COUNT = 7

CURRENT_RCHAR_MULTIPLIER = 4
CURRENT_RCHAR_FIXED_BYTES = 512 * MIB
PHYSICAL_READ_FIXED_BYTES = 2 * GIB
COEFFICIENT_ROUNDING_BYTES = MIB
RECORD_TERM_BYTES_PER_MAX_RECORD = 12 * MIB

IO_GATES = {
    "start_io_some_avg60_max": 2.0,
    "start_io_full_avg60_max": 1.0,
    "consecutive_start_samples": 2,
    "hard_io_some_avg60_max": 10.0,
    "hard_io_full_avg60_max": 5.0,
}


def _positive_int(name, value):
    if type(value) is not int or value <= 0:
        raise ValueError("%s must be a positive non-boolean integer" % name)
    return value


def ceil_div(numerator, denominator):
    numerator = _positive_int("numerator", numerator)
    denominator = _positive_int("denominator", denominator)
    return (numerator + denominator - 1) // denominator


def round_up(value, quantum):
    value = _positive_int("value", value)
    quantum = _positive_int("quantum", quantum)
    return ceil_div(value, quantum) * quantum


def derive_empirical_coefficient(points):
    """Derive the exact whole-MiB ceiling used by this candidate.

    Each point must contain positive integer ``records`` and ``rchar``.  This
    intentionally ceilings total observed rchar per accepted record, even
    though that ratio includes fixed per-parent costs.  The unchanged base is
    then added again, making the candidate coarse and conservative on the seven
    observations.  That double coverage is disclosed rather than optimized.
    """
    if not isinstance(points, list) or len(points) != SOURCE_POINT_COUNT:
        raise ValueError("exactly seven points are required")
    per_record_ceilings = []
    for index, point in enumerate(points):
        if not isinstance(point, dict):
            raise ValueError("point %d must be an object" % index)
        records = _positive_int("records", point.get("records"))
        rchar = _positive_int("rchar", point.get("rchar"))
        per_record_ceilings.append(ceil_div(rchar, records))
    return round_up(max(per_record_ceilings), COEFFICIENT_ROUNDING_BYTES)


def current_rchar_base_bytes(shard_bytes, map_bytes):
    shard = _positive_int("shard_bytes", shard_bytes)
    map_size = _positive_int("map_bytes", map_bytes)
    return CURRENT_RCHAR_MULTIPLIER * (shard + map_size) + CURRENT_RCHAR_FIXED_BYTES


def candidate_rchar_limit_bytes(shard_bytes, map_bytes, max_records):
    records = _positive_int("max_records", max_records)
    return (current_rchar_base_bytes(shard_bytes, map_bytes)
            + RECORD_TERM_BYTES_PER_MAX_RECORD * records)


def physical_read_limit_bytes(shard_bytes, map_bytes):
    shard = _positive_int("shard_bytes", shard_bytes)
    map_size = _positive_int("map_bytes", map_bytes)
    return shard + map_size + PHYSICAL_READ_FIXED_BYTES


def descriptor():
    return {
        "schema": "skillformer_rchar_formula_v3_candidate_v1",
        "formula_version": FORMULA_VERSION,
        "formula_activated": FORMULA_ACTIVATED,
        "activation_status": ACTIVATION_STATUS,
        "source_points_sha256": SOURCE_POINTS_SHA256,
        "source_point_count": SOURCE_POINT_COUNT,
        "coefficient_selection": (
            "ceil_to_whole_MiB(max_over_seven(actual_rchar/accepted_records))"),
        "record_budget_binding": "pre_run_pinned_max_records",
        "record_term_bytes_per_max_record": RECORD_TERM_BYTES_PER_MAX_RECORD,
        "current_base": {
            "shard_map_multiplier": CURRENT_RCHAR_MULTIPLIER,
            "fixed_bytes": CURRENT_RCHAR_FIXED_BYTES,
        },
        "physical_read": {
            "formula": "shard_bytes + map_bytes + 2_GiB",
            "fixed_bytes": PHYSICAL_READ_FIXED_BYTES,
            "unchanged": True,
        },
        "io_gates": dict(IO_GATES),
        "a_conservativeness": "HYPOTHESIS_TO_CHECK_AFTER_FIRST_A_NOT_PROVEN",
        "calib04_status": "LOCKED_PENDING_REVIEW_AND_EXPLICIT_USER_DECISION",
        "production_wiring": False,
    }
