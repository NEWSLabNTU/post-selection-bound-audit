"""Independent scalar reference for the CL770 synthetic acceptance fixtures."""

import math

import numpy as np


N_DRAWS = 9999
SEED = 20261120
DELTA = 3.1852250056378315


def _ordered_values(table):
    keys = sorted(table, key=lambda day: day.encode("utf-8"))
    values = np.array([table[day] for day in keys], dtype=np.float64)
    if not np.isfinite(values).all():
        raise ValueError("non-finite day value")
    return values


def _estimate(weighted_blocks):
    """Use the registered mean and sample variance on one block row at a time."""
    point, variance = 0.0, 0.0
    for weight, block in weighted_blocks:
        point += weight * float(np.mean(block, dtype=np.float64))
        block_var = np.var(block, axis=-1, dtype=np.float64, ddof=1)
        variance += weight * weight * float(block_var) / len(block)
    return point, math.sqrt(variance)


def _type7(sorted_values, quantile):
    position = (len(sorted_values) - 1) * quantile
    left, right = math.floor(position), math.ceil(position)
    proportion = position - left
    return sorted_values[left] + proportion * (sorted_values[right] - sorted_values[left])


def _result(point, reason=None, discarded=0, lower=None, upper=None):
    return {"point": point, "lower": lower, "upper": upper, "usable": reason is None,
            "reason": reason, "discarded": discarded}


def band(tables, coefficients):
    """Reference band on signed X, Y, and other day tables, using synthetic input only."""
    if len(tables) != 3 or len(coefficients) != 3:
        raise ValueError("expected X, Y, and other")
    weights = tuple(map(float, coefficients))
    if not all(map(math.isfinite, weights)) or not any(weights):
        raise ValueError("invalid contrast weights")
    blocks = [_ordered_values(table) for table in tables]
    active = [i for i, weight in enumerate(weights) if weight != 0.0]
    if any(blocks[i].size == 0 for i in active):
        return _result(None, "empty_support")
    if any(blocks[i].size < 5 for i in active):
        point = sum(weights[i] * float(np.mean(blocks[i], dtype=np.float64)) for i in active)
        return _result(point, "insufficient_days")
    point, observed_se = _estimate((weights[i], blocks[i]) for i in active)
    if not math.isfinite(point) or not math.isfinite(observed_se):
        raise ValueError("non-finite observed estimate")
    if observed_se == 0.0:
        return _result(point, "observed_se_zero")
    # Generate the full Q7 tables in the fixed block order, including inactive nonempty blocks.
    prng = np.random.Generator(np.random.PCG64(SEED))
    samples = []
    for block in blocks:
        n = block.size
        samples.append(block[prng.integers(0, n, size=(N_DRAWS, n))] if n else None)
    ratios = []
    discarded = 0
    for draw in range(N_DRAWS):
        estimate, redraw_se = _estimate((weights[i], samples[i][draw]) for i in active)
        if not math.isfinite(redraw_se) or redraw_se == 0.0:
            discarded += 1
            continue
        ratio = (estimate - point) / redraw_se
        if not math.isfinite(ratio):
            raise ValueError("non-finite studentized redraw")
        ratios.append(ratio)
    if discarded * 100 > N_DRAWS:
        return _result(point, "degenerate_redraws", discarded)
    ordered = sorted(ratios)
    lower = point - _type7(ordered, 0.975) * observed_se
    upper = point - _type7(ordered, 0.025) * observed_se
    if not math.isfinite(lower) or not math.isfinite(upper):
        raise ValueError("non-finite band endpoint")
    return _result(point, discarded=discarded, lower=lower, upper=upper)


def decide(f3_pass, scoring_ready, interval, *, integrity_ok=True, sealed=True, pipeline_ready=True):
    """Synthetic reference of the first-pair T3 branch and precision comparison."""
    result = {"branch": "integrity_stop", "append": False, "half_width": None, "comparison": None}
    if not integrity_ok or not sealed:
        return result
    if not pipeline_ready:
        result["branch"] = "pipeline_not_ready"
    elif tuple(f3_pass) != (True, True):
        result["branch"] = "f3_not_eligible"
    elif not scoring_ready:
        result["branch"] = "scoring_not_ready"
    elif not interval["usable"]:
        result.update(branch="precision_undetermined", append=False)
    else:
        width = (interval["upper"] - interval["lower"]) / 2.0
        if not math.isfinite(width) or width < 0.0:
            return result
        relation = ">" if width > DELTA else "=" if width == DELTA else "<"
        result.update(branch="append" if width > DELTA else "precision_met",
                      append=width > DELTA, half_width=width, comparison=relation)
    return result
