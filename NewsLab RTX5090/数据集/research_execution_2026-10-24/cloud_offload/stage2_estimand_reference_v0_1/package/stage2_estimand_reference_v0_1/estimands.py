"""Exact-arithmetic, synthetic-only stage-2 estimand reference (Python stdlib).

This is not a policy optimizer, production evaluator, or statistical registration.
All legal sets, historical selections, gates, units and weights are caller inputs.
"""

from collections import Counter
from copy import deepcopy
from fractions import Fraction
import math
from numbers import Integral


class InputError(ValueError):
    """Input violates the explicit reference contract."""


class UndefinedConditionalError(InputError):
    """The active selected outgoing has zero joint-probability marginal."""


COMPONENTS = (
    "utility", "deletion", "fill", "matched_random", "excess",
    "deletion_selection", "outgoing_fill_selection", "fill_excess",
)
ORACLES = ("swap", "row_fill", "fixed_gate_deletion")
ZERO = Fraction(0)


def rational(value, name="number"):
    """Read exact rational/decimal input; float means its decimal repr, not binary bits."""
    if isinstance(value, bool) or not isinstance(value, (str, int, float, Fraction)):
        raise InputError(f"{name}: expected int, finite float, decimal or fraction string")
    if isinstance(value, float) and not math.isfinite(value):
        raise InputError(f"{name}: must be finite")
    try:
        result = Fraction(str(value)) if isinstance(value, float) else Fraction(value)
    except (ValueError, ZeroDivisionError, OverflowError) as exc:
        raise InputError(f"{name}: invalid finite rational") from exc
    return result


def _identifier(value, name):
    if not isinstance(value, str) or not value.strip():
        raise InputError(f"{name}: expected a nonempty string")
    return value


def _keys(record, allowed, required, name):
    if not isinstance(record, dict):
        raise InputError(f"{name}: expected object")
    if set(record) - set(allowed) or set(required) - set(record):
        raise InputError(f"{name}: missing or unknown fields")


def _pair(record, name):
    return (_identifier(record.get("outgoing"), f"{name}.outgoing"),
            _identifier(record.get("incoming"), f"{name}.incoming"))


def _validate(raw):
    _keys(raw, {"id", "unit", "gate", "deletions", "swaps", "selected", "joint_probabilities"},
          {"id", "unit", "gate", "deletions", "swaps", "selected"}, "window")
    window_id = _identifier(raw["id"], "id")
    unit = raw["unit"]
    if unit not in ("m", "abstract_utility"):
        raise InputError("unit must be 'm' or 'abstract_utility'; no implicit conversion")
    gate = raw["gate"]
    if isinstance(gate, bool) or not isinstance(gate, Integral) or gate not in (0, 1):
        raise InputError("gate must be integer 0 or 1")
    if not isinstance(raw["deletions"], list) or not isinstance(raw["swaps"], list):
        raise InputError("deletions and swaps must be lists")
    deletion = {}
    for row in raw["deletions"]:
        _keys(row, {"outgoing", "gain"}, {"outgoing", "gain"}, "deletion")
        o = _identifier(row["outgoing"], "deletion.outgoing")
        if o in deletion:
            raise InputError("duplicate deletion outgoing")
        deletion[o] = rational(row["gain"], "deletion.gain")
    swaps = {}
    for row in raw["swaps"]:
        _keys(row, {"outgoing", "incoming", "gain"}, {"outgoing", "incoming", "gain"}, "swap")
        pair = _pair(row, "swap")
        if pair in swaps:
            raise InputError("duplicate legal swap")
        if pair[0] not in deletion:
            raise InputError("every legal swap outgoing needs a deletion gain")
        swaps[pair] = rational(row["gain"], "swap.gain")
    selected = raw["selected"]
    if selected is not None:
        _keys(selected, {"outgoing", "incoming"}, {"outgoing", "incoming"}, "selected")
        selected = _pair(selected, "selected")
        if selected not in swaps:
            raise InputError("selected pair must be legal, even when gate=0")
    effective_gate = gate if swaps else 0
    if effective_gate and selected is None:
        raise InputError("active gate requires a supplied legal selected pair")
    if "joint_probabilities" in raw:
        entries = raw["joint_probabilities"]
        if not isinstance(entries, list):
            raise InputError("joint_probabilities must be a list")
        probabilities = {}
        for row in entries:
            _keys(row, {"outgoing", "incoming", "probability"},
                  {"outgoing", "incoming", "probability"}, "probability")
            pair = _pair(row, "probability")
            if pair in probabilities:
                raise InputError("duplicate joint-probability pair")
            p = rational(row["probability"], "probability")
            if p < 0:
                raise InputError("probabilities must be nonnegative")
            probabilities[pair] = p
        if set(probabilities) != set(swaps):
            raise InputError("joint-probability keys must exactly match the legal swap set")
        if swaps and sum(probabilities.values(), ZERO) != 1:
            raise InputError("joint probabilities must sum exactly to 1; not silently normalized")
        # The empty legal set has no probability distribution: [] is the empty sentinel.
        mechanism = "explicit_joint"
    else:
        probabilities = {pair: Fraction(1, len(swaps)) for pair in swaps}
        mechanism = "uniform_legal_pairs"
    return window_id, unit, gate, effective_gate, deletion, swaps, selected, probabilities, mechanism


def analyze_window(raw, policy="historical"):
    """Evaluate a fixed historical/forced policy or exact expected R_swap policy.

    forced opens the gate on the supplied selected pair, never chooses/ranks a pair.
    random is a conditional expectation, not a stochastic draw or selected-pair gain.
    """
    if policy not in ("historical", "forced", "random"):
        raise InputError("policy must be historical, forced or random")
    # Validate the historical record before a diagnostic policy changes its gate.
    _validate(raw)
    source = deepcopy(raw)
    if policy == "forced" and isinstance(source, dict) and source.get("swaps"):
        source["gate"] = 1
    wid, unit, requested_gate, gate, deletion, swaps, selected, prob, mechanism = _validate(source)
    historical_requested_gate = raw["gate"]
    if policy == "random":
        gate = int(bool(swaps))
    fill = {pair: value - deletion[pair[0]] for pair, value in swaps.items()}
    outgoing = sorted({pair[0] for pair in swaps})
    marginal = {o: sum((p for pair, p in prob.items() if pair[0] == o), ZERO) for o in outgoing}
    row_mean = {
        o: (sum((prob[pair] * fill[pair] for pair in swaps if pair[0] == o), ZERO) / marginal[o]
            if marginal[o] else None)
        for o in outgoing
    }
    random_reference = sum((prob[pair] * swaps[pair] for pair in swaps), ZERO)
    mean_deletion = sum((prob[pair] * deletion[pair[0]] for pair in swaps), ZERO)
    mean_fill = sum((prob[pair] * fill[pair] for pair in swaps), ZERO)
    components = dict.fromkeys(COMPONENTS, ZERO)
    swap_oracle = max([ZERO] + list(swaps.values()))
    row_oracle = ZERO
    deletion_oracle = max((deletion[o] for o in outgoing), default=ZERO) if gate else ZERO
    if gate and policy == "random":
        components.update(utility=random_reference, deletion=mean_deletion, fill=mean_fill,
                          matched_random=random_reference)
        row_oracle = sum((marginal[o] * max(fill[pair] for pair in swaps if pair[0] == o)
                          for o in outgoing), ZERO)
    elif gate:
        o = selected[0]
        if row_mean[o] is None:
            raise UndefinedConditionalError("active selected outgoing has zero probability: E[i|o] undefined")
        components.update(
            utility=swaps[selected], deletion=deletion[o], fill=fill[selected],
            matched_random=random_reference, excess=swaps[selected] - random_reference,
            deletion_selection=deletion[o] - mean_deletion,
            outgoing_fill_selection=row_mean[o] - mean_fill,
            fill_excess=fill[selected] - row_mean[o],
        )
        row_oracle = max(fill[pair] for pair in swaps if pair[0] == o)
    # No selected-pair arithmetic is used when gate=0. All contributions stay zero.
    return {
        "id": wid, "unit": unit, "policy": policy, "input_gate": historical_requested_gate,
        "effective_gate": gate, "forced_no_actions": not bool(swaps),
        "mechanism": mechanism, "legal_pair_count": len(swaps),
        "selected": selected, "joint_probabilities": prob, "outgoing_marginal": marginal,
        "row_mean_fill": row_mean, "random_reference": random_reference,
        "mean_random_deletion": mean_deletion, "mean_random_fill": mean_fill,
        "components": components,
        "oracles": {"swap": swap_oracle, "row_fill": row_oracle,
                    "fixed_gate_deletion": deletion_oracle},
    }


def normalized_weights(weights, n):
    if not isinstance(weights, (list, tuple)) or len(weights) != n:
        raise InputError("one explicit common weight per window is required")
    values = [rational(w, "weight") for w in weights]
    if any(w < 0 for w in values):
        raise InputError("weights must be nonnegative")
    total = sum(values, ZERO)
    if total <= 0:
        raise InputError("common weight sum must be positive")
    return [w / total for w in values]


def aggregate(windows, weights, policy="historical"):
    """Normalize ONE explicit weight vector, shared by every window metric."""
    if not isinstance(windows, (list, tuple)) or not windows:
        raise InputError("at least one window is required")
    common = normalized_weights(weights, len(windows))
    evaluated = [analyze_window(w, policy=policy) for w in windows]
    if len({w["unit"] for w in evaluated}) != 1:
        raise InputError("aggregate units must match; no implicit conversion")
    if len({w["id"] for w in evaluated}) != len(evaluated):
        raise InputError("window ids must be unique")
    action_rate = sum((a * w["effective_gate"] for a, w in zip(common, evaluated)), ZERO)
    values = {key: sum((a * w["components"][key] for a, w in zip(common, evaluated)), ZERO)
              for key in COMPONENTS}
    oracles = {key: sum((a * w["oracles"][key] for a, w in zip(common, evaluated)), ZERO)
               for key in ORACLES}
    return {
        "unit": evaluated[0]["unit"], "policy": policy, "window_count": len(windows),
        "normalized_weights": common, "action_rate": action_rate,
        "zero_extended": values,
        "action_conditional": {key: value / action_rate if action_rate else None
                               for key, value in values.items()},
        "oracles": oracles,
        "random_reference_mean": sum((a * w["random_reference"] for a, w in zip(common, evaluated)), ZERO),
    }


def day_equal_window_equal(day_labels):
    """TOY ONLY: equal calendar-day mass, then equal window mass within each day.

    Not a frozen production weighting hierarchy. Caller supplies actual day labels.
    Vehicle-day labels must not be presented as calendar-day labels.
    """
    if not isinstance(day_labels, (list, tuple)) or not day_labels:
        raise InputError("toy helper needs explicit nonempty day labels")
    for label in day_labels:
        _identifier(label, "day label")
    counts = Counter(day_labels)
    return [Fraction(1, len(counts) * counts[day]) for day in day_labels]


def jsonable(value):
    """Lossless JSON conversion: rational quantities become fraction strings."""
    if isinstance(value, Fraction):
        return str(value)
    if isinstance(value, dict):
        return {str(key): jsonable(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [jsonable(item) for item in value]
    return value
