"""Exact historical native plan; only the preregistration pin moves to the stabilization amendment (v6)."""
from __future__ import annotations

from a4_action_wire_v3 import canonical, digest, require
from formal_a4_calibration_plan_gate_v4 import check_request, validate_plan as previous

OLD_PREREG_SHA = "d9d617a75a55c6161451d46f799bd632b14bcb7080d90b3b821051d6fff99809"
PREREG_SHA = "0fa062897fdfd933505f752da2fa477f4b3a55de3ed55aba5c1ad6bb6ae71524"
OLD_PHASE_SHA = "0e60cccb7aa2b5016f0f8bd1585e8235c3023951c05bb359f6a26f55e358292d"


def validate_raw_phase(plan):
    require(plan.get("phase") == "native" and plan.get("preregistration_sha256") == PREREG_SHA,
            "A4 rerun must pin the stabilization preregistration")
    historical = dict(plan, preregistration_sha256=OLD_PREREG_SHA)
    require(digest(canonical(historical)) == OLD_PHASE_SHA,
            "raw phase plan differs outside the preregistration pin")
    return historical


def validate_plan(plan, evidence):
    # Only the historical comparison sees the old pin. The raw request, actual
    # controls and projected authorization always use the amended preregistration.
    return previous(validate_raw_phase(plan), evidence)
