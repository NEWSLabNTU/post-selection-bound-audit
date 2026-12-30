"""Read the issued history and folds projections inside the admitted F0 holder."""

import json
from hashlib import sha256

from extensions import AXES, bands, physical
from route_h import absent, validate
from womdr.inputs import load_table_csv


CONFIG_SHA = "1eca6e2d8678da943eb76a801c85d4291fc2e419567f540f05cb1fb78b8bc8e1"
PURPOSE = "CL436-A04-AutoBot-F0-all"
HISTORY_LEAF = "FEATURES_WOMD_HISTORY.csv"
FOLDS_LEAF = "FOLDS_WOMD.csv"
REQUIRED_PROOF = frozenset(("ordered", "main_view", "all_windows", "full_pool",
                            "history_only", "anchor_source"))


class A04Hold(ValueError):
    """A bounded original-holder disposition, without row values."""


def require(condition, reason):
    if not condition:
        raise A04Hold(reason)


def specs(config_bytes):
    require(type(config_bytes) is bytes and sha256(config_bytes).hexdigest() == CONFIG_SHA,
            "issued-config")
    config = json.loads(config_bytes)
    history, folds = config["history"], config["folds"]
    require(history[0].rsplit("/", 1)[-1] == HISTORY_LEAF
            and folds[0].rsplit("/", 1)[-1] == FOLDS_LEAF, "issued-history-locators")
    return tuple(history), tuple(folds)


def run(config_bytes, target, proof, verified_axis, match_existing_admission):
    """Return only six all-window count vectors on the independently held F0 axis.

    The original holder supplies the authenticated batch proof, the complete
    ordered tuple of (scenario key, superset index, fold), and its real exact
    projection-admission callback. Admission is examined before either open.
    """
    validate(target)
    require((target.domain, target.model, target.view) == ("WOMD", "AutoBot", "F0"),
            "autobot-f0")
    require(not REQUIRED_PROOF.intersection(absent(proof)), "original-history-proof")
    require(type(verified_axis) is tuple and bool(verified_axis)
            and all(type(row) is tuple and len(row) == 3 and type(row[0]) is str and row[0]
                    and type(row[1]) is int and row[1] >= 0 and type(row[2]) is int
                    and 0 <= row[2] < 5 for row in verified_axis), "independent-full-axis")
    keys = {row[0] for row in verified_axis}
    require(len(keys) == len({row[1] for row in verified_axis}) == len(verified_axis),
            "independent-full-axis")
    history_spec, fold_spec = specs(config_bytes)
    require(callable(match_existing_admission), "original-history-admission")
    for role, (path, pin) in (("history", history_spec), ("folds", fold_spec)):
        reason = "original-" + role + "-admission"
        try:
            allowed = match_existing_admission(PURPOSE, target, role, path, pin)
        except Exception:
            raise A04Hold(reason) from None
        require(allowed is True, reason)
    try:
        history = load_table_csv(history_spec, "A04 isolated history")
        folds = load_table_csv(fold_spec, "A04 original folds")
        return reduce_counts(history, folds, verified_axis, keys)
    except A04Hold:
        raise
    except Exception:
        raise A04Hold("bound-history-or-fold-source") from None


def reduce_counts(history, folds, axis, keys):
    require(len(history) == len(folds), "history-fold-support")
    observed, seen_keys, seen_indices = [], set(), set()
    vectors = [[0] * 4 for _ in AXES]
    for row, fold in zip(history, folds):
        key = row["scenario_id"]
        index, original_fold = int(fold["superset_index"]), int(fold["fold"])
        require(key == fold["scenario_id"] and key not in seen_keys and index not in seen_indices,
                "history-fold-order")
        seen_keys.add(key)
        seen_indices.add(index)
        if key not in keys:
            continue
        observed.append((key, index, original_fold))
        count = int(row["N_w"])
        require(count >= 0, "original-precut-count")
        speed = row["v0"]
        band = physical(None if speed == "" else float(speed))
        for bucket in bands(count):
            vectors[bucket][band] += 1
    require(tuple(observed) == axis, "independent-full-axis")
    require(sum(sum(v) for v in vectors[:3]) == len(axis)
            and vectors[2] == [sum(v[i] for v in vectors[3:]) for i in range(4)],
            "whole-window-count-reconciliation")
    return {"count." + name + ".all": values for name, values in zip(AXES, vectors)}
