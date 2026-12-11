"""Exact historical native plan with the one approved preregistration amendment."""
from __future__ import annotations

from a4_action_wire_v3 import canonical, digest, require
from formal_a4_calibration_plan_gate_v4 import check_request, validate_plan as previous

OLD_PREREG_SHA = "d9d617a75a55c6161451d46f799bd632b14bcb7080d90b3b821051d6fff99809"
PREREG_SHA = "b321a1e4452d4c37160fe56ab17607cc62368e0ab1a423e277081961bf1171b6"
OLD_PHASE_SHA = "0e60cccb7aa2b5016f0f8bd1585e8235c3023951c05bb359f6a26f55e358292d"


def validate_raw_phase(plan):
    require(plan.get("phase") == "native" and plan.get("preregistration_sha256") == PREREG_SHA,
            "raw rerun must pin the amended preregistration")
    historical = dict(plan, preregistration_sha256=OLD_PREREG_SHA)
    require(digest(canonical(historical)) == OLD_PHASE_SHA,
            "raw phase plan differs outside the preregistration pin")
    return historical


def validate_plan(plan, evidence):
    # Only the historical comparison sees the old pin. The raw request, actual
    # controls and projected authorization always use the amended preregistration.
    return previous(validate_raw_phase(plan), evidence)
