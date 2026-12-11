"""CL770 window extraction and exact support checks. Operate inside the seal."""
import csv
import itertools
import math


K = 14
S0, DEL, REP = 0, 1, 2
TOL = 1e-9
T6_TOL = 1e-6


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def finite(raw):
    value = float(raw)
    require(math.isfinite(value), "nonfinite metric")
    return value


def equal(left, right):
    return abs(left - right) <= TOL


def t6_equal(left, right):
    return abs(left - right) <= T6_TOL


def extract_window(window, actions, meta):
    wid = window["window_id"]
    day, recording = meta["vehicle_day"], meta["recording_id"]
    require((window["vehicle_day"], window["recording_id"]) == (day, recording), "window identity differs")
    count = int(window["N_w"])
    require(count == int(meta["N_w"]) and count >= 0, "window N_w differs")
    values = {"vehicle_day": day, "recording": recording, "J": None, "H": None, "Hdel": None}
    require(window["scorable"] in {"True", "False"}, "invalid scorable flag")
    if window["scorable"] == "False":
        require(not actions, "actions present for unscorable window")
        return values
    require(actions and int(actions[0]["a_type"]) == S0, "first action is not S0")
    baseline = finite(window["J_S0_mm"])
    require(equal(baseline, finite(actions[0]["J_top1_mm"])) and equal(finite(actions[0]["D_mm"]), 0.0), "S0 differs")
    slots = meta["slot_ids"]
    candidates = list(map(str, meta["cand_ids"]))
    require(len(candidates) == int(window["L_w"]) == max(count - K, 0) and len(set(candidates)) == len(candidates),
            "candidate support differs")
    occupied = min(count, K)
    expected = [(DEL, slot, "") for slot in range(1, occupied + 1)]
    expected.extend((REP, slot, candidate) for slot in range(1, occupied + 1) for candidate in candidates)
    require(len(actions) == len(expected) + 1, "action count differs")
    removals = {}
    exchanges = []
    for action, key in zip(actions[1:], expected):
        kind, slot, candidate = key
        require((int(action["a_type"]), int(action["o_slot"]), action["i_id"]) == key and
                action["window_id"] == wid and action["o_id"] == str(slots[slot]), "action identity differs")
        observed = finite(action["D_mm"])
        require(t6_equal(observed, baseline - finite(action["J_top1_mm"])) and
                t6_equal(observed, finite(action["R_geom_mm"]) + finite(action["R_switch_mm"])), "T6 identity differs")
        if kind == DEL:
            require(equal(observed, finite(action["G_del_mm"])), "deletion identity differs")
            removals[slot] = observed
        else:
            require(equal(finite(action["G_del_mm"]), removals[slot]) and
                    t6_equal(observed, removals[slot] + finite(action["G_fill_mm"])) and
                    t6_equal(finite(action["T6_residual_mm"]), 0.0), "replacement T6 identity differs")
            exchanges.append(observed)
    h = max([0.0, *exchanges])
    hdel = max([0.0, *removals.values()]) if count > K else 0.0
    require(equal(h, finite(window["H_w_mm"])) and t6_equal(finite(window["T6_max_abs_mm"]), 0.0), "window summary differs")
    if count <= K:
        require(h == hdel == 0, "structural zero differs")
    return dict(values, J=baseline, H=h, Hdel=hdel)


def same_arm_extract(windows_path, actions_path, metadata):
    """Return only the sealed per-window quantities after validating window/action keys."""
    values = {}
    prior = None
    with windows_path.open(encoding="utf-8", newline="") as windows, actions_path.open(encoding="utf-8", newline="") as actions:
        groups = itertools.groupby(csv.DictReader(actions), key=lambda row: row["window_id"])
        action_wid, block = next(groups, (None, ()))
        for window in csv.DictReader(windows):
            wid = window["window_id"]
            require(prior is None or prior.encode("utf-8") < wid.encode("utf-8"), "window order or uniqueness differs")
            prior = wid
            selected = []
            if wid == action_wid:
                selected = list(block)
                action_wid, block = next(groups, (None, ()))
            values[wid] = extract_window(window, selected, metadata[wid])
        require(action_wid is None and set(values) == set(metadata), "unmatched window/action coverage")
    return values


def compare_reference(observed, reference, eligible):
    """Reference J/H/Hdel per window from the previously registered CL173 ordering."""
    require(observed.keys() == reference.keys(), "reference window coverage differs")
    report = {name: {"equal_count": 0, "max_abs_diff_mm": 0.0} for name in ("J", "H", "Hdel")}
    for wid, actual in observed.items():
        expected = reference[wid]
        if not eligible[wid]:
            require(actual["H"] == actual["Hdel"] == expected["H"] == expected["Hdel"] == 0.0,
                    "reference structural zero differs")
        for name, stat in report.items():
            delta = abs(finite(actual[name]) - finite(expected[name]))
            stat["equal_count"] += int(delta <= TOL)
            stat["max_abs_diff_mm"] = max(stat["max_abs_diff_mm"], delta)
    return report
