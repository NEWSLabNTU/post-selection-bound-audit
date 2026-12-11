"""Confirmed M3, including S3, on validated first-pair intervals."""

import numpy as np

from .common import IntegrityError, finite, require


DELTA_MM = 3.1852250056378315
NO_BAND_REASONS = {"empty_support", "insufficient_days", "observed_se_zero", "degenerate_redraws"}
METRICS = ("J", "H", "Hdel")


def validate_interval(row):
    require(isinstance(row, dict) and type(row.get("usable")) is bool, "missing interval usability")
    require(row.get("point") is None or finite(row["point"]), "nonfinite point")
    if row["usable"]:
        require(all(finite(row.get(key)) for key in ("point", "lower", "upper")), "incomplete usable interval")
        require(row["lower"] <= row["upper"] and row.get("reason") is None, "invalid usable interval")
    else:
        require(row.get("reason") in NO_BAND_REASONS and row.get("lower") is None and row.get("upper") is None,
                "unknown scientific no-band disposition")
    return row


def strict_direction(interval):
    validate_interval(interval)
    if not interval["usable"]:
        return None
    if interval["lower"] > 0:
        return "positive"
    if interval["upper"] < 0:
        return "negative"
    return None


def decide(intervals, gate_state):
    """M3 arithmetic. Formal callers obtain gate_state from evidence.verify_pair."""
    base = dict(state="integrity_stop", append=None, reason="integrity", half_width=None,
                comparison=None, auxiliary_availability=None)
    if gate_state == "integrity_stop":
        return base
    if gate_state == "pending":
        return dict(base, state="pending", reason="gates_incomplete")
    require(gate_state == "ready", "unrecognised gate state")
    try:
        require(set(intervals) == set(METRICS), "three metrics required by confirmed S3")
        for row in intervals.values():
            validate_interval(row)
        aux = {name: dict(usable=intervals[name]["usable"], reason=intervals[name].get("reason"))
               for name in ("H", "Hdel")}
        if not intervals["J"]["usable"]:
            return dict(base, state="decided", append=False, reason="j_no_band", auxiliary_availability=aux)
        j = intervals["J"]
        width = float((np.float64(j["upper"]) - np.float64(j["lower"])) / np.float64(2))
        require(finite(width) and width >= 0, "invalid half width")
        relation = ">" if width > DELTA_MM else "=" if width == DELTA_MM else "<"
        if width > DELTA_MM:
            return dict(base, state="decided", append=True, reason="j_wide", half_width=width,
                        comparison=relation, auxiliary_availability=aux)
        excludes = [name for name in METRICS if strict_direction(intervals[name]) is not None]
        return dict(base, state="decided", append=bool(excludes),
                    reason="available_band_excludes_zero" if excludes else "available_bands_do_not_exclude_zero",
                    half_width=width, comparison=relation, auxiliary_availability=aux)
    except IntegrityError:
        return base
