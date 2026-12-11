"""CL417 D5 arithmetic. Callers must keep inputs and returned values sealed."""
from collections import defaultdict
import math

import numpy as np


REDRAWS = 9999
SEED = 20261120
DELTA_MM = 3.1852250056378315
CONTRASTS = {"e_X": (1.0, 0.0, 0.0), "e_Y": (0.0, 1.0, 0.0),
             "e": (0.5, 0.5, 0.0), "delta": (0.5, -0.5, 0.0),
             "c": (0.0, 0.0, 1.0), "c_minus_delta": (-0.5, 0.5, 1.0)}
BLOCKS = ("X", "Y", "other")


def band(tables, coefficients):
    """Tables are signed X, Y and other vehicle-day values."""
    if len(tables) != 3 or len(coefficients) != 3:
        raise ValueError("expected three support tables and three coefficients")
    arrays = [np.array([table[key] for key in sorted(table, key=lambda key: key.encode("utf-8"))],
                       dtype=np.float64) for table in tables]
    if not all(np.isfinite(values).all() for values in arrays) or not all(map(math.isfinite, coefficients)):
        raise ValueError("nonfinite input")
    used = [(array, coefficient) for array, coefficient in zip(arrays, coefficients) if coefficient]
    if not used:
        raise ValueError("zero contrast")
    result = dict(point=None, lower=None, upper=None, usable=False, reason=None, discarded=0)
    if any(not len(array) for array, _ in used):
        return dict(result, reason="empty_support")
    point = np.float64(0)
    for array, coefficient in used:
        point += coefficient * np.mean(array, dtype=np.float64)
    result["point"] = float(point)
    if any(len(array) < 5 for array, _ in used):
        return dict(result, reason="insufficient_days")
    variance = np.float64(0)
    for array, coefficient in used:
        variance += coefficient**2 * np.var(array, axis=-1, dtype=np.float64, ddof=1) / len(array)
    se = np.sqrt(variance)
    if not np.isfinite(point) or not np.isfinite(se):
        raise ValueError("nonfinite observed contrast")
    if se == 0:
        return dict(result, reason="observed_se_zero")
    rng = np.random.Generator(np.random.PCG64(SEED))
    points = np.zeros(REDRAWS, dtype=np.float64)
    variances = np.zeros(REDRAWS, dtype=np.float64)
    for array, coefficient in zip(arrays, coefficients):
        size = len(array)
        if not size:
            continue
        ids = rng.integers(0, size, size=(REDRAWS, size))
        if coefficient:
            resample = np.ascontiguousarray(array[ids], dtype=np.float64)
            points += coefficient * np.mean(resample, axis=-1, dtype=np.float64)
            variances += coefficient**2 * np.var(resample, axis=-1, dtype=np.float64, ddof=1) / size
    standard_errors = np.sqrt(variances)
    ok = np.isfinite(standard_errors) & (standard_errors != 0)
    discarded = REDRAWS - int(np.count_nonzero(ok))
    result["discarded"] = discarded
    if discarded * 100 > REDRAWS:
        return dict(result, reason="degenerate_redraws")
    t = (points[ok] - point) / standard_errors[ok]
    if not np.isfinite(t).all():
        raise ValueError("nonfinite retained studentized values")
    qlow, qhigh = np.quantile(t, (0.025, 0.975), method="linear")
    lower, upper = point - qhigh * se, point - qlow * se
    if not np.isfinite(lower) or not np.isfinite(upper) or lower > upper:
        raise ValueError("invalid studentized endpoints")
    return dict(result, lower=float(lower), upper=float(upper), usable=True)


def daily_tables(left, right, roster, metric):
    """Pair only the common valid windows, then weight recordings and days equally."""
    recordings = defaultdict(list)
    recording_days = {}
    for window in sorted(left.keys() & right.keys(), key=lambda key: key.encode("utf-8")):
        x, y = left[window], right[window]
        key = (x["recording"], x["vehicle_day"])
        if (y["recording"], y["vehicle_day"]) != key or key[1] not in roster:
            raise ValueError("paired window identity changed")
        if key[0] in recording_days and recording_days[key[0]] != key[1]:
            raise ValueError("recording mapped to multiple days")
        recording_days[key[0]] = key[1]
        if x[metric] is not None and y[metric] is not None:
            delta = np.float64(x[metric]) - np.float64(y[metric])
            if not np.isfinite(delta):
                raise ValueError("nonfinite paired difference")
            recordings[key].append(delta)
    days = defaultdict(list)
    for (_, day), values in sorted(recordings.items()):
        days[day].append(np.mean(values, dtype=np.float64))
    signed = {block: {} for block in BLOCKS}
    counts = {block: dict(windows=0, recordings=0, valid_days=0,
                          assigned_days=sum(source == block for source in roster.values())) for block in BLOCKS}
    for day, values in days.items():
        block = roster[day]
        mean = np.mean(values, dtype=np.float64)
        signed[block][day] = float(-mean if block == "Y" else mean)
        counts[block]["valid_days"] += 1
        counts[block]["recordings"] += len(values)
    for (_, day), values in recordings.items():
        counts[roster[day]]["windows"] += len(values)
    return tuple(signed[block] for block in BLOCKS), counts


def decide(f3_pass, scoring_ready, interval, *, integrity_ok=True, sealed=True):
    """Return the registered T3 branch for storage inside the sealed receipt."""
    base = dict(append=False, half_width=None, comparison=None)
    if not integrity_ok or not sealed:
        return dict(base, branch="integrity_stop")
    if not all(f3_pass):
        return dict(base, branch="f3_not_eligible")
    if not scoring_ready:
        return dict(base, branch="scoring_not_ready")
    if not interval["usable"]:
        return dict(base, branch="precision_undetermined")
    width = (interval["upper"] - interval["lower"]) / 2
    if not math.isfinite(width) or width < 0:
        raise ValueError("invalid half-width")
    comparison = ">" if width > DELTA_MM else ("=" if width == DELTA_MM else "<")
    return dict(base, branch="append" if width > DELTA_MM else "precision_met",
                append=width > DELTA_MM, half_width=width, comparison=comparison)
