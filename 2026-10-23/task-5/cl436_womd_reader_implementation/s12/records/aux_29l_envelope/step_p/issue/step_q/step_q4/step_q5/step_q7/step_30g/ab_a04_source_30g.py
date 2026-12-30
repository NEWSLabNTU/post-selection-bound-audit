"""Project already admitted AutoBot WOMD history in the original holder."""

from dataclasses import dataclass
from itertools import zip_longest
from math import isfinite

import numpy as np

from adapt_h import AB, Batch, adapt
from cl131.cache_build import ego_features
from cl131.common import A, A_REP, PAST
from cl131.semantics import enumerate_actions
from history_d1 import Contract, Window, from_cl162
from route_h import absent, require, validate


HISTORY_FIELDS = ("s0_obj_trajs", "s0_obj_trajs_mask",
                  "cand_obj_trajs", "cand_obj_trajs_mask")
ENTRY_GAPS = frozenset(("ordered", "main_view", "all_windows", "full_pool", "history_only"))


@dataclass(frozen=True)
class AdmittedRow:
    """Already authenticated projections, with ledger INDEX controls where admitted."""

    cache_index: dict
    metadata: dict
    history: dict
    object_aliases: dict
    ledger_index_rows: tuple = ()


def _tracks(grid, mask, used, width):
    require(isinstance(grid, np.ndarray) and grid.shape == (width, PAST, 39)
            and grid.dtype.kind == "f", "cache-history-shape")
    require(isinstance(mask, np.ndarray) and mask.shape == (width, PAST)
            and mask.dtype.kind in "biu" and np.all((mask == 0) | (mask == 1)),
            "cache-mask-shape")
    valid = mask.astype(bool, copy=False)
    require(np.all(valid[:used].any(axis=1)) and not valid[used:].any(), "cache-mask-roster")
    return valid


def _points(track, mask, *, ego=False):
    points = []
    for t, valid in enumerate(mask):
        if not valid:
            points.append(None)
            continue
        x, y = map(float, track[t, :2])
        require(isfinite(x) and isfinite(y), "cache-history-position")
        if ego:
            points.append(from_cl162(x, y, float(track[t, 33]), float(track[t, 34])))
        else:
            points.append((x, y))
    return tuple(points)


def _project(ref, axis_row, row, proof, seconds):
    scenario, index, raw_window, window = axis_row
    cache, meta, arrays = row.cache_index, row.metadata, row.history
    require(type(index) is int and index >= 0 and type(scenario) is str and scenario
            and scenario == raw_window and window == ref.key,
            "independent-cache-order")
    for source in (cache, meta):
        require((source["scenario_id"], source["superset_index"], source["window_id"])
                == (scenario, index, raw_window) and type(source["superset_index"]) is int
                and source["status"] == "cached", "cache-row-identity")
    checks = meta["t1"]
    require(meta["future_zero"] is True and type(checks) is dict and checks
            and all(check is True for check in checks.values()), "cache-history-evidence")
    slots, outside = tuple(meta["slot_ids"]), tuple(meta["cand_ids"])
    require(len(slots) == A and type(slots[0]) is str and slots[0], "cache-ego-slot")
    actions = enumerate_actions(slots, outside)
    selected = tuple(value for value in slots[1:] if value is not None)
    raw_roster = (slots[0], *selected, *outside)
    aliases = row.object_aliases
    require(all(type(value) is str and value for value in raw_roster)
            and len(set(raw_roster)) == len(raw_roster) and set(aliases) == set(raw_roster),
            "cache-physical-aliases")
    selected_ids = tuple(aliases[k] for k in selected)
    outside_ids = tuple(aliases[k] for k in outside)
    roster = selected_ids + outside_ids
    require(len(set(roster)) == len(roster) == len(ref.roster)
            and set(roster) == set(ref.roster) and aliases[slots[0]] == ref.ego
            and ref.ego not in roster, "cache-full-pool")
    pairs = tuple((aliases[slots[slot]], outside_ids[candidate])
                  for kind, slot, candidate in actions if kind == A_REP)
    require((meta["n_occ"], meta["N_w"], meta["L_w"]) ==
            (len(selected), len(roster), len(outside)), "cache-pool-count")
    require((cache["native"], cache["deletion"], cache["replacement"], cache["order"])
            == (1, len(selected), len(pairs), len(selected)), "cache-action-count")
    require(type(row.ledger_index_rows) is tuple, "ledger-index-controls")
    for ledger in row.ledger_index_rows:
        require((ledger["scenario_id"], ledger["superset_index"]) == (scenario, index)
                and ledger["actions"] == len(actions) + cache["order"], "ledger-menu-binding")
    legal = pairs if proof.legal_basis and row.ledger_index_rows else None
    menu = AB(window, window, selected_ids, outside_ids, len(outside), legal,
              None if legal is None else bool(legal), legal is not None)

    require(set(arrays) == set(HISTORY_FIELDS), "isolated-cache-projection")
    s0, s0_mask, cand, cand_mask = (arrays[key] for key in HISTORY_FIELDS)
    valid = _tracks(s0, s0_mask, len(selected) + 1, A)
    cand_valid = _tracks(cand, cand_mask, len(outside), len(outside))
    poses = _points(s0[0], valid[0], ego=True)
    speed = None
    if proof.anchor_source:
        native_speed = ego_features({"obj_trajs": s0, "obj_trajs_mask": valid})["ego_speed_t0_mps"]
        speed = native_speed if isfinite(native_speed) else None
    history = {k: _points(s0[j], valid[j]) for j, k in enumerate(selected_ids, 1)}
    history.update((k, _points(cand[j], cand_valid[j])) for j, k in enumerate(outside_ids))
    window_value = Window(window, ref.ego, seconds, poses, speed,
                          tuple((k, history[k]) for k in ref.roster))
    return window_value, menu


def to_intake(target, proof, source_contract, axis, rows):
    """Return the existing Intake from the original ordered source projections.

    The holder authenticates all inputs and the independently issued mapping.
    The aggregation receiver separately supplies its original Contract.
    """
    validate(target)
    require((target.domain, target.model, target.view) == ("WOMD", "AutoBot", "F0"),
            "autobot-a04-scope")
    if ENTRY_GAPS.intersection(absent(proof)):
        return adapt(target, proof, None)
    require(type(source_contract) is Contract and source_contract.history_only is True
            and (source_contract.domain, source_contract.model) == (target.domain, target.model)
            and (source_contract.history_n, source_contract.tick_s) == (PAST, 0.1),
            "original-history-clock")
    seconds = tuple((t + 1 - PAST) * source_contract.tick_s for t in range(PAST))
    sentinel = object()
    history, menus, mapping = [], [], []
    seen = set()
    for ref, entry, row in zip_longest(source_contract.ordered, axis, rows, fillvalue=sentinel):
        require(ref is not sentinel and entry is not sentinel and type(row) is AdmittedRow
                and type(entry) is tuple and len(entry) == 4, "all-original-windows")
        require(entry[1] not in seen, "duplicate-original-index")
        seen.add(entry[1])
        w, menu = _project(ref, entry, row, proof, seconds)
        history.append(w)
        menus.append(menu)
        mapping.append((entry[3], entry[3]))
    return adapt(target, proof, Batch(target, source_contract, tuple(history),
                                      tuple(menus), tuple(mapping)))
