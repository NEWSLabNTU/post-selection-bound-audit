"""R03 v5 control boundary: the v3 rules unchanged, for the per-parent store.

Differences from v3 (scale-up design 2026-10-29): the reviewed-code set names
the v5 store/extract/load files plus every v3 module they import, and a request
declares the per-parent .npy store and a per-parent time limit next to the
whole-role record and time limits. Roles, frozen controls, shard completeness,
DB identity and nearest_grid_v3 checks are the v3 checks, reused by calling the
v3 validate_scope with the v5 tool gate swapped in for the duration of the call.
That swap assumes the single-threaded entry processes used here; it is refused
off the main thread and always restored.
"""
from __future__ import annotations

import math
import threading
from pathlib import Path

from formal_data_boundary_v3 import (CONTRACT, PARENT, SHA, BoundaryError, Scope, add_control_arguments,
                                     argument_entries, canonical, digest, load_controls, read_verified, require,
                                     validate_frozen_roles)
import formal_data_boundary_v3 as v3
from formal_data_store_v5 import STORE

CODE_FILES = ("formal_data_boundary_v5.py", "formal_data_store_v5.py", "formal_data_extract_v5.py",
              "formal_data_load_v5.py", "formal_data_boundary_v3.py", "formal_data_extract_v3.py",
              "formal_data_load_v3.py", "formal_nuplan_source_v3.py", "formal_nuplan_sql_v3.py",
              "formal_nuplan_processor_v3.py", "formal_data_supervisor_v3.py", "formal_time_grid_v3.py")

__all__ = ["CONTRACT", "PARENT", "SHA", "BoundaryError", "Scope", "add_control_arguments", "argument_entries",
           "canonical", "digest", "load_controls", "read_verified", "require", "validate_frozen_roles",
           "CODE_FILES", "STORE", "validate_tools", "validate_scope", "load_scope"]


def validate_tools(request, auth):
    """Same gate as v3 with the v5 code set; shared unchanged with every v5 file loader."""
    code_hashes = request.get("code_sha256", {})
    require(set(code_hashes) == set(CODE_FILES) and auth.get("tool_sha256") == code_hashes,
            "exact reviewed execution-code hashes are required")
    for name, expected in code_hashes.items():
        read_verified(Path(__file__).resolve().parent / name, expected)


def validate_scope(data, hashes):
    """v3 validate_scope with the v5 tool gate, then the v5 store and limit fields."""
    require(threading.current_thread() is threading.main_thread(), "scope validation must run on the main thread")
    original = v3.validate_tools
    v3.validate_tools = validate_tools
    try:
        scope = v3.validate_scope(data, hashes)
    finally:
        v3.validate_tools = original
    request = scope.request
    require(request.get("store") == STORE, "request must declare the per-parent v5 store")
    for key in ("max_seconds", "per_parent_max_seconds"):
        value = request.get(key)
        require(type(value) in (int, float) and math.isfinite(value) and value > 0,
                "explicit finite positive time limit required: " + key)
    require(request["per_parent_max_seconds"] <= request["max_seconds"], "per-parent limit exceeds the role limit")
    require(type(request.get("max_records")) is int and request["max_records"] > 0,
            "explicit positive role record budget required")
    return scope


def load_scope(entries):
    data, hashes = load_controls(entries)
    return validate_scope(data, hashes)
