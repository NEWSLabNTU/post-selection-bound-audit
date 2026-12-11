"""Compatibility entrypoint required by the S1 experiment plan.

The implementation lives in the isolated ``s1_interface_protocol`` package so
it can be unit-tested without importing the historical analysis scripts.
"""

from s1_interface_protocol import (  # noqa: F401
    ProtocolError,
    build_public_record,
    make_log_splits,
    parent_from_db_path,
    validate_schema_contract,
)
# S5 lives in its own package; the plan names this module as its entrypoint.
from s5_cell_scoring import ScoringError, evaluate_cell_arms  # noqa: F401

__all__ = [
    "ProtocolError",
    "ScoringError",
    "build_public_record",
    "evaluate_cell_arms",
    "make_log_splits",
    "parent_from_db_path",
    "validate_schema_contract",
]
