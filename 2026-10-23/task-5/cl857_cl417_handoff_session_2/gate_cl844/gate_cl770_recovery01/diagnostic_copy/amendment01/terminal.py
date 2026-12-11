"""M1/M3 ordered, per-Q final descriptions for the confirmed amendment."""

import math


DELTA_MM = 3.1852250056378315
WAITING = frozenset(("waiting_start", "training", "acceptance"))
METRICS = frozenset(("J", "H", "Hdel"))


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def check_interval(interval):
    require(isinstance(interval, dict) and type(interval.get("usable")) is bool, "invalid interval usability")
    if not interval["usable"]:
        require(isinstance(interval.get("reason"), str) and bool(interval["reason"]), "missing scientific no-band reason")
        point = interval.get("point")
        if point is not None:
            require(math.isfinite(float(point)), "nonfinite interval point")
        return None
    lower, upper = float(interval["lower"]), float(interval["upper"])
    require(math.isfinite(lower) and math.isfinite(upper) and lower <= upper, "invalid interval endpoints")
    if interval.get("point") is not None:
        require(math.isfinite(float(interval["point"])), "nonfinite interval point")
    width = (upper - lower) / 2
    require(math.isfinite(width), "nonfinite interval half-width")
    return width


def output(branch, sentence, *, final=True, direction=None, reason=None):
    return dict(branch=branch, main_sentence=sentence, final=final, direction=direction,
                direction_qualified=direction is not None, reason=reason)


def terminal_statement(first_j_interval, appended, second_state, metric_interval=None, first_common_point=None,
                       second_common_point=None, *, integrity_ok=True, gates_ready=True, metric="J",
                       unavailable_reason=None):
    """Use the first applicable confirmed terminal row for one main-domain Q."""
    require(type(integrity_ok) is bool and type(gates_ready) is bool, "invalid integrity or gate state")
    if not integrity_ok:
        return output("integrity_stop", None, final=False, reason="preserve_and_report")
    if not gates_ready:
        return output("waiting_gates", None, final=False, reason="receipts_incomplete")
    require(metric in METRICS and type(appended) is bool, "invalid main metric or append decision")
    check_interval(first_j_interval)
    if not first_j_interval["usable"]:
        return output("precision_undetermined", "精度未定", reason=first_j_interval["reason"])
    if not appended:
        return output("single_pair", "方向未定（单对）", reason="single_pair")
    if second_state in WAITING:
        return output("provisional", None, final=False, reason=second_state)
    if second_state == "unavailable":
        require(isinstance(unavailable_reason, str) and bool(unavailable_reason.strip()),
                "missing established unavailability reason")
        return output("repeat_unavailable", "已触发，重复不可用，方向未定", reason=unavailable_reason)
    require(second_state == "available", "unknown second-pair availability state")
    width = check_interval(metric_interval)
    if not metric_interval["usable"] or width > DELTA_MM:
        reason = metric_interval["reason"] if not metric_interval["usable"] else "pooled_band_too_wide"
        return output("precision_not_met", "在登记的设计日、两对种子下未达精度目标", reason=reason)
    lower, upper = float(metric_interval["lower"]), float(metric_interval["upper"])
    sign = 1 if lower > 0 else (-1 if upper < 0 else 0)
    if not sign:
        return output("direction_undetermined", "方向未定", reason="pooled_band_touches_or_contains_zero")
    if first_common_point is None or second_common_point is None:
        return output("direction_undetermined", "方向未定", reason="missing_common_support_point")
    points = (float(first_common_point), float(second_common_point))
    require(all(math.isfinite(value) for value in points), "nonfinite common-support point")
    if any(sign * value <= 0 for value in points):
        return output("direction_undetermined", "方向未定", reason="common_support_points_not_strictly_aligned")
    return output("direction_qualified", "名义上更高" if sign > 0 else "名义上更低",
                  direction="higher" if sign > 0 else "lower", reason="repeated_narrow_main_contrast")
