"""Independent truth-table reference for the confirmed six-step M3 rule."""

from math import isfinite


THRESHOLD = 3.1852250056378315


def expected(intervals, *, damaged=False, complete=True):
    if damaged:
        return "integrity_stop", None
    if not complete:
        return "pending", None
    j = intervals["J"]
    if not j["usable"]:
        return "decided", False
    lower, upper = j["lower"], j["upper"]
    if not all(isfinite(value) for value in (lower, upper)) or lower > upper:
        return "integrity_stop", None
    if upper - lower > 2 * THRESHOLD:
        return "decided", True
    for which in ("J", "H", "Hdel"):
        value = intervals[which]
        if value["usable"] and (0 < value["lower"] or value["upper"] < 0):
            return "decided", True
    return "decided", False
