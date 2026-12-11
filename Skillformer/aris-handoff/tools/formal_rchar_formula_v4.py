"""Adopted production rchar formula for the next reviewed scale-out tool set.

This module is local code until the complete package passes cross-model review
and a separately approved upload.  It does not authorize execution by itself.
Physical-read and I/O gates are intentionally outside this change.
"""
from __future__ import annotations


MIB = 1 << 20
GIB = 1 << 30
FORMULA_VERSION = "old_baseline_plus_12_MiB_times_pre_run_fixed_max_records_v1"
RECORD_TERM_BYTES_PER_MAX_RECORD = 12 * MIB
BASE_MULTIPLIER = 4
BASE_FIXED_BYTES = 512 * MIB
PHYSICAL_READ_FIXED_BYTES = 2 * GIB


def _positive(name, value):
    if type(value) is not int or value <= 0:
        raise ValueError(name + " must be a positive non-boolean integer")
    return value


def old_baseline_bytes(shard_bytes, map_bytes):
    shard = _positive("shard_bytes", shard_bytes)
    map_size = _positive("map_bytes", map_bytes)
    return BASE_MULTIPLIER * (shard + map_size) + BASE_FIXED_BYTES


def rchar_limit_bytes(shard_bytes, map_bytes, max_records):
    records = _positive("max_records", max_records)
    return old_baseline_bytes(shard_bytes, map_bytes) + RECORD_TERM_BYTES_PER_MAX_RECORD * records


def physical_read_limit_bytes(shard_bytes, map_bytes):
    return (_positive("shard_bytes", shard_bytes)
            + _positive("map_bytes", map_bytes)
            + PHYSICAL_READ_FIXED_BYTES)


def descriptor():
    return {
        "schema": "skillformer_rchar_formula_v4_v1",
        "formula_version": FORMULA_VERSION,
        "record_budget_binding": "pre_run_fixed_max_records",
        "record_term_bytes_per_max_record": RECORD_TERM_BYTES_PER_MAX_RECORD,
        "old_baseline": {
            "shard_map_multiplier": BASE_MULTIPLIER,
            "fixed_bytes": BASE_FIXED_BYTES,
        },
        "physical_read_formula_unchanged": True,
        "io_gates_unchanged": True,
        "production_status": "PENDING_CROSS_MODEL_REVIEW_AND_SEPARATE_UPLOAD",
    }
