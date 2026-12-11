"""Bounded K sensitivity diagnostic; the registered proxy rule stays primary.

The registered K result is computed from the stored-lidar future-complete A
proxy.  A second, diagnostic population contains every authenticated A
input-only row.  Both populations are assigned to the *same* D0-derived
candidate centers at each evaluated level.  The diagnostic stops at the first
level where the selected K differs; it never changes or freezes registered K.
"""
from __future__ import annotations

import copy

import numpy as np

from formal_data_boundary_v3 import require
from formal_k_math_v2 import nearest, parent_candidate
from formal_k_select_v3 import CANDIDATES, features

N_MIN = 30
NEAR_OFFSETS = tuple(range(-3, 4))


def _classified_features(parents, functions, check):
    """Stream A once and return complete and registered-proxy feature arrays."""
    complete = {level: [] for level in CANDIDATES}
    proxy = {level: [] for level in CANDIDATES}
    complete_ids, proxy_ids = [], []
    for _, classified_rows in parents:
        for row, eligible in classified_rows:
            check()
            require(type(eligible) is bool, "A proxy membership is not boolean")
            view = functions["erase_channels"](
                row["agents"], row["matrix"], q="full",
                agent_valid_mask=row["agent_valid_mask"],
                map_valid_mask=row["map_valid_mask"],
            )
            summaries = functions["observation_features"](view)
            for level in complete:
                complete[level].append(summaries[level])
                if eligible:
                    proxy[level].append(summaries[level])
            complete_ids.append(row["record_id"])
            if eligible:
                proxy_ids.append(row["record_id"])
    require(complete_ids and proxy_ids, "A complete/proxy population is empty")
    require(len(set(complete_ids)) == len(complete_ids), "duplicate complete A record ID")
    require(len(set(proxy_ids)) == len(proxy_ids), "duplicate proxy A record ID")
    require(set(proxy_ids) <= set(complete_ids), "proxy A is not a subset of complete A")

    def ordered(values, ids):
        order = sorted(range(len(ids)), key=ids.__getitem__)
        return ({level: np.stack(items)[order] for level, items in values.items()},
                [ids[index] for index in order])

    return ordered(complete, complete_ids), ordered(proxy, proxy_ids)


def _normalise(d0_raw, a_raw, functions):
    d0, a, normalizers = {}, {}, {}
    for level in CANDIDATES:
        mean, scale = functions["_fit_normalizer"](d0_raw[level])
        d0[level] = (d0_raw[level] - mean) / scale
        a[level] = (a_raw[level] - mean) / scale
        normalizers[level] = {"mean": mean.tolist(), "scale": scale.tolist()}
    return d0, a, normalizers


def _occupancy_audit(occupancy, planned_cells, *, valid):
    if not valid:
        return {
            "available": False,
            "reason": "D0_CANDIDATE_INVALID",
            "planned_cells": planned_cells,
            "computed_cells": len(occupancy),
            "cells_ge_30": None,
            "cells_lt_30": None,
            "cells_within_3_of_30": None,
            "cells_by_offset_from_30": None,
            "minimum": None,
            "maximum": None,
            "counts": None,
        }
    counts = list(occupancy.values())
    require(len(counts) == planned_cells, "occupancy cell count differs")
    by_offset = {
        str(offset): sum(count == N_MIN + offset for count in counts)
        for offset in NEAR_OFFSETS
    }
    return {
        "available": True,
        "reason": None,
        "planned_cells": planned_cells,
        "computed_cells": len(counts),
        "cells_ge_30": sum(count >= N_MIN for count in counts),
        "cells_lt_30": sum(count < N_MIN for count in counts),
        "cells_within_3_of_30": sum(abs(count - N_MIN) <= 3 for count in counts),
        "cells_by_offset_from_30": by_offset,
        "minimum": min(counts) if counts else None,
        "maximum": max(counts) if counts else None,
        "counts": dict(sorted(occupancy.items())),
    }


def _audit_for_population(k, parents, parent_audit, occupancy):
    valid = all(row["valid"] for row in parent_audit.values())
    mean = (float(np.mean([row["mean_ARI"] for row in parent_audit.values()]))
            if valid else None)
    planned = len(parents) * k
    good = sum(count >= N_MIN for count in occupancy.values())
    fraction = good / planned if valid else None
    passed = valid and mean >= 0.8 and 10 * good >= 9 * planned
    return {
        "K": k,
        "valid": valid,
        "parents": copy.deepcopy(parent_audit),
        "parent_equal_mean_ARI": mean,
        "seed0_A_occupancy": dict(occupancy),
        "planned_cells": planned,
        "cells_ge_30": good,
        "occupancy_fraction": fraction,
        "passes_stability_and_occupancy": passed,
    }


def _dual_level(d0, proxy, complete, d0_parent, proxy_parent,
                complete_parent, parent_ids, candidates, check):
    """Evaluate both A populations using one shared D0 fit per candidate."""
    results = []
    for k in candidates:
        parent_audit, centers, d0_labels = {}, {}, {}
        proxy_labels, complete_labels = {}, {}
        proxy_occupancy, complete_occupancy = {}, {}
        for parent in parent_ids:
            check()
            d_indices = np.flatnonzero(d0_parent == parent)
            proxy_indices = np.flatnonzero(proxy_parent == parent)
            complete_indices = np.flatnonzero(complete_parent == parent)
            fit = parent_candidate(d0[d_indices], k, check)
            parent_audit[parent] = {
                key: value for key, value in fit.items() if key != "seed0"
            }
            if not fit["valid"]:
                continue
            centers[parent] = fit["seed0"]["centers"]
            d0_labels[parent] = (d_indices, fit["seed0"]["labels"])
            for values, indices, labels, occupancy in (
                (proxy, proxy_indices, proxy_labels, proxy_occupancy),
                (complete, complete_indices, complete_labels, complete_occupancy),
            ):
                assigned = (nearest(values[indices], centers[parent])
                            if len(indices) else np.empty(0, dtype=int))
                labels[parent] = (indices, assigned)
                occupancy.update({
                    parent + "/" + str(cluster):
                    int(np.count_nonzero(assigned == cluster))
                    for cluster in range(k)
                })
        proxy_audit = _audit_for_population(k, parent_ids, parent_audit,
                                            proxy_occupancy)
        complete_audit = _audit_for_population(k, parent_ids, parent_audit,
                                               complete_occupancy)
        results.append({
            "K": k,
            "registered_proxy": proxy_audit,
            "complete_input_only": complete_audit,
            "shared_D0_fit": True,
            "near_threshold": {
                "registered_proxy": _occupancy_audit(
                    proxy_occupancy, len(parent_ids) * k,
                    valid=proxy_audit["valid"]),
                "complete_input_only": _occupancy_audit(
                    complete_occupancy, len(parent_ids) * k,
                    valid=complete_audit["valid"]),
            },
            "centers": centers,
            "D0_labels": d0_labels,
            "proxy_labels": proxy_labels,
            "complete_labels": complete_labels,
        })
    return results


def _choose(results, population):
    audits = [row[population] for row in results]
    passing = [audit for audit in audits
               if audit["passes_stability_and_occupancy"]]
    chosen = passing[-1] if passing else audits[0]
    reason = ("LARGEST_PASSING" if passing
              else "NO_PASSING_CANDIDATE_MINIMUM_FALLBACK")
    if not chosen["valid"]:
        reason = "MINIMUM_CANDIDATE_INVALID_STOP"
    return {
        "candidates": audits,
        "chosen_K": chosen["K"],
        "fallback": not bool(passing),
        "valid": chosen["valid"],
        "reason": reason,
    }


def _advance(prior, labels, chosen_k):
    for parent, (indices, local) in labels.items():
        prior[indices] = [parent + "/" + str(int(label)) for label in local]
    return prior


def _selection_from_precomputed(d0_raw, d0_ids, a_raw, a_ids,
                                functions, check):
    """Exact v3 selection logic over already-streamed features."""
    from formal_k_math_v2 import select_level

    d0, a, normalizers = _normalise(d0_raw, a_raw, functions)
    d0_parent = np.array(["root"] * len(d0_ids), dtype=object)
    a_parent = np.array(["root"] * len(a_ids), dtype=object)
    parents, levels, hierarchy = ["root"], {}, {}
    values, assignments = {"n_min": N_MIN}, {"D0": {}, "A": {}}
    for level, candidates in CANDIDATES.items():
        report, (centers, d_labels, a_labels) = select_level(
            d0[level], a[level], d0_parent, a_parent, parents, candidates, check)
        levels[level] = report
        if not report["valid"]:
            return {
                "status": "BLOCKED_MINIMUM_CANDIDATE_INVALID",
                "blocked_level": level,
                "levels": levels,
                "normalizers": normalizers,
                "hierarchy": hierarchy,
                "partial_values": values,
                "assignments": assignments,
                "all_parents_stable_claimed": False,
                "representative_seed": 0,
                "actual_K_frozen": False,
            }
        values["K_" + level] = report["chosen_K"]
        hierarchy[level] = {
            parent: array.tolist() for parent, array in centers.items()
        }
        _advance(d0_parent, d_labels, report["chosen_K"])
        _advance(a_parent, a_labels, report["chosen_K"])
        parents = [parent + "/" + str(index)
                   for parent in parents
                   for index in range(report["chosen_K"])]
        assignments["D0"][level] = dict(zip(d0_ids, d0_parent.tolist()))
        assignments["A"][level] = dict(zip(a_ids, a_parent.tolist()))
    return {
        "status": "SELECTED_PENDING_USER_FREEZE",
        "values": values,
        "levels": levels,
        "normalizers": normalizers,
        "hierarchy": hierarchy,
        "assignments": assignments,
        "all_parents_stable_claimed": False,
        "representative_seed": 0,
        "actual_K_frozen": False,
    }


def _diagnostic(d0_raw, d0_ids, proxy_raw, proxy_ids,
                complete_raw, complete_ids, functions, check,
                missing_ego_pose_count, missing_report_sha256):
    d0, proxy, normalizers = _normalise(d0_raw, proxy_raw, functions)
    _, complete, complete_normalizers = _normalise(
        d0_raw, complete_raw, functions)
    require(normalizers == complete_normalizers,
            "diagnostic normalizers differ")
    d0_parent = np.array(["root"] * len(d0_ids), dtype=object)
    proxy_parent = np.array(["root"] * len(proxy_ids), dtype=object)
    complete_parent = np.array(["root"] * len(complete_ids), dtype=object)
    parents = ["root"]
    levels, selected = {}, {"registered_proxy": {}, "complete_input_only": {}}
    divergence = None
    shared_invalid_reasons = set()
    for level, candidates in CANDIDATES.items():
        fits = _dual_level(
            d0[level], proxy[level], complete[level], d0_parent,
            proxy_parent, complete_parent, parents, candidates, check)
        proxy_choice = _choose(fits, "registered_proxy")
        complete_choice = _choose(fits, "complete_input_only")
        selected["registered_proxy"][level] = proxy_choice["chosen_K"]
        selected["complete_input_only"][level] = complete_choice["chosen_K"]
        for row in fits:
            for population in ("registered_proxy", "complete_input_only"):
                for parent in row[population]["parents"].values():
                    for run in parent["runs"]:
                        if run["reason"] is not None:
                            shared_invalid_reasons.add(run["reason"])
        levels[level] = {
            "registered_proxy": proxy_choice,
            "complete_input_only": complete_choice,
            "shared_D0_fit_for_every_candidate": True,
            "candidate_near_threshold": [
                {"K": row["K"], "near_threshold": row["near_threshold"]}
                for row in fits
            ],
        }
        if (not proxy_choice["valid"] or not complete_choice["valid"] or
                proxy_choice["chosen_K"] != complete_choice["chosen_K"]):
            divergence = level
            break
        chosen = next(row for row in fits
                      if row["K"] == proxy_choice["chosen_K"])
        _advance(d0_parent, chosen["D0_labels"], chosen["K"])
        _advance(proxy_parent, chosen["proxy_labels"], chosen["K"])
        _advance(complete_parent, chosen["complete_labels"], chosen["K"])
        parents = [parent + "/" + str(index)
                   for parent in parents for index in range(chosen["K"])]

    all_levels_equal = divergence is None and set(levels) == set(CANDIDATES)
    # Candidate validity is D0-only and is evaluated once per candidate, then
    # shared by both A populations.  Therefore an A-population bracket cannot
    # introduce a new invalid-candidate reason; any reason below is shared D0
    # evidence and remains visible for audit.
    new_invalid_reasons = []
    no_new_invalid_reason = True
    missing_clear = missing_ego_pose_count == 0
    go = all_levels_equal and no_new_invalid_reason and missing_clear
    return {
        "schema": "skillformer_K_bounded_bracket_sensitivity_v1",
        "status": ("K_BRACKET_SENSITIVITY_GO_REQUIRES_USER"
                   if go else "K_BRACKET_SENSITIVITY_STOP_REQUIRES_USER"),
        "registered_K_rule_unchanged": True,
        "actual_K_frozen": False,
        "populations": {
            "registered_proxy_rows": len(proxy_ids),
            "complete_A_input_only_rows": len(complete_ids),
            "proxy_is_subset": set(proxy_ids) <= set(complete_ids),
        },
        "selected_K": selected,
        "levels": levels,
        "first_divergent_or_invalid_level": divergence,
        "all_E_M_N_selected_K_identical": all_levels_equal,
        "shared_D0_invalid_candidate_reasons": sorted(shared_invalid_reasons),
        "new_invalid_candidate_reasons": new_invalid_reasons,
        "no_new_invalid_candidate_reason": no_new_invalid_reason,
        "missing_ego_pose": {
            "count": missing_ego_pose_count,
            "report_sha256": missing_report_sha256,
            "clear": missing_clear,
        },
        "GO_requires_explicit_user_K_freeze": True,
        "STOP_forbids_executor_reselection": True,
        "normalizers": normalizers,
    }


def select_k_with_bounded_bracket(d0_parents, classified_a_parents, source,
                                  check, functions, *,
                                  missing_ego_pose_count,
                                  missing_report_sha256):
    """Return registered selection plus a non-authoritative bounded diagnostic."""
    d0_raw, d0_ids = features(d0_parents, functions, check)
    ((complete_raw, complete_ids),
     (proxy_raw, proxy_ids)) = _classified_features(
         classified_a_parents, functions, check)
    registered = _selection_from_precomputed(
        d0_raw, d0_ids, proxy_raw, proxy_ids, functions, check)
    diagnostic = _diagnostic(
        d0_raw, d0_ids, proxy_raw, proxy_ids, complete_raw, complete_ids,
        functions, check, missing_ego_pose_count, missing_report_sha256)
    registered["bounded_bracket_sensitivity"] = diagnostic
    return registered
