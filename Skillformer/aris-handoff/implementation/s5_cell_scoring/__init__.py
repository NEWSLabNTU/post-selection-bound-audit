"""S5 frozen cell-action scoring (engineering; formal B locked)."""

from .cell_scoring import (
    ARMS,
    CONTRASTS,
    RECOVERY_CONTRAST,
    SIGN_CONVENTION,
    STRATIFIED_CONTRASTS,
    ScoringError,
    assemble_cell_actions,
    evaluate_cell_arms,
    pooled_g_difference,
    projection_arm_status,
    to_jsonable_scoring,
    trajectory_errors,
)

__all__ = [
    "ARMS", "CONTRASTS", "RECOVERY_CONTRAST", "SIGN_CONVENTION", "STRATIFIED_CONTRASTS", "ScoringError",
    "assemble_cell_actions", "evaluate_cell_arms", "pooled_g_difference",
    "projection_arm_status", "to_jsonable_scoring", "trajectory_errors",
]
