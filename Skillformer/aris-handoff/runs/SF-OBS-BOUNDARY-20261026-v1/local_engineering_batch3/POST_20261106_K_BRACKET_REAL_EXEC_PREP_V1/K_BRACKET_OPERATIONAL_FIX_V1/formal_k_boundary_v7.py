"""K boundary v7: adapt the authorized input-only K policy to the shared role gate.

The shared v3/v5 role validator authenticates the freeze, parents and contract,
but its policy-binding check predates the input-only K policy schema and expects
``role_freeze.sha256`` at the policy top level.  The K authorization instead
binds the same value at ``input_only_K.control_sha256.freeze``.  This adapter
projects only that already-authenticated binding into the legacy shape, runs the
unchanged shared validator, and then lets v6 enforce every K-specific field.
No role, K rule, data scope, threshold, or scientific decision is changed.
"""
from __future__ import annotations

import json
import threading

import formal_k_boundary_v6 as v6
from formal_data_boundary_v5 import canonical, digest, require
from formal_data_boundary_v5 import validate_frozen_roles as _shared_validate_frozen_roles


K_FILES = (
    "formal_k_boundary_v7.py",
    "formal_k_boundary_v6.py",
    "formal_k_filter_bridge_v4.py",
    "formal_k_run_v6.py",
)


def validate_k_frozen_roles(data, hashes):
    """Run the unchanged shared role checks using the authenticated K binding."""
    require(digest(data["policy"]) == hashes["policy"],
            "K policy bytes no longer match their authenticated hash")
    policy = json.loads(data["policy"])
    auth = policy.get("input_only_K", {})
    controls = auth.get("control_sha256", {})
    require(isinstance(controls, dict)
            and controls.get("freeze") == hashes["freeze"],
            "policy freeze binding differs")
    projected_data = dict(data)
    projected_hashes = dict(hashes)
    projected_data["policy"] = canonical({
        "role_freeze": {"sha256": controls["freeze"]},
    })
    projected_hashes["policy"] = digest(projected_data["policy"])
    return _shared_validate_frozen_roles(projected_data, projected_hashes)


def k_gate(data, hashes, output):
    """Use v6 unchanged except for the schema adapter and explicit v7 tool set."""
    require(threading.current_thread() is threading.main_thread(),
            "K scope validation must run on the main thread")
    original_validator = v6.validate_frozen_roles
    original_files = v6.K_FILES
    v6.validate_frozen_roles = validate_k_frozen_roles
    v6.K_FILES = K_FILES
    try:
        scope = v6.k_gate(data, hashes, output)
    finally:
        v6.validate_frozen_roles = original_validator
        v6.K_FILES = original_files
    scope["frozen_roles"] = validate_k_frozen_roles(data, hashes)
    return scope


read_k_controls = v6.read_k_controls
check_budget = v6.check_budget

