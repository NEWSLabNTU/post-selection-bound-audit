"""Role-aware rchar formula: V0 gets the user-approved 1.1 multiplier.

D0 and A retain v4 byte-for-byte arithmetic.  V0 uses integer ceiling of
the complete v4 result times 11/10.  No physical-read, output, memory, or I/O
pressure limit is changed here.
"""
from __future__ import annotations

BASE_ENVIRONMENT_ALLOWANCE_BYTES = 512 << 20
RECORD_TERM_BYTES_PER_MAX_RECORD = 12 << 20
V0_MULTIPLIER_NUMERATOR = 11
V0_MULTIPLIER_DENOMINATOR = 10
FORMULA_VERSION = "v0_old_baseline_plus_12_MiB_times_max_records_times_1p1_v1"


def base_rchar_limit_bytes(shard_bytes, map_bytes, max_records):
    if any(type(value) is not int or value <= 0
           for value in (shard_bytes, map_bytes, max_records)):
        raise ValueError("positive integer shard/map/max-record inputs required")
    return (4 * (shard_bytes + map_bytes) + BASE_ENVIRONMENT_ALLOWANCE_BYTES
            + RECORD_TERM_BYTES_PER_MAX_RECORD * max_records)


def rchar_limit_bytes(role, shard_bytes, map_bytes, max_records):
    if role not in {"D0", "V0", "A"}:
        raise ValueError("role must be D0, V0, or A")
    base = base_rchar_limit_bytes(shard_bytes, map_bytes, max_records)
    if role != "V0":
        return base
    return ((base * V0_MULTIPLIER_NUMERATOR
             + V0_MULTIPLIER_DENOMINATOR - 1)
            // V0_MULTIPLIER_DENOMINATOR)


def derivation_text(role):
    base = ("4 * (shard_bytes + map_bytes) + fixed 512 MiB environment allowance "
            "+ 12 MiB * pre-run-fixed max_records")
    return ("ceil((%s) * 11 / 10)" % base) if role == "V0" else base
