"""E/M/N K selection on authenticated D0/A inputs only; contract section 6.
v3 (scale-up 2026-10-29): features streamed per parent; selection, order and rules unchanged.

Reuses verified S2 feature and normalization functions, without its engineering
fit gate or its sublevel seed offsets. No target loading function is imported.
"""
import numpy as np

from formal_data_boundary_v3 import digest, read_verified, require
from formal_k_math_v2 import select_level

S2_SHA256 = "e4ce627ce7e2708ef7e045f7aee7c4bc8508bb14d252dab209d1ea3e6d9489c5"
CANDIDATES = {"E": [4, 6, 8, 12, 16], "M": [2, 3, 4], "N": [2, 3]}


def feature_functions(entry, blob=None):
    require(entry["sha256"] == S2_SHA256, "S2 feature definition differs from reviewed source")
    blob = read_verified(entry["path"], entry["sha256"]) if blob is None else blob
    require(digest(blob) == S2_SHA256, "S2 verified bytes changed")
    namespace = {"__name__": "verified_S2_features"}
    exec(compile(blob, entry["path"], "exec"), namespace)
    return namespace


def features(parents, functions, check):
    """Stream (parent, validated rows) chunks; keep only features and IDs, in canonical ID order."""
    values = {level: [] for level in CANDIDATES}
    ids = []
    for _, rows in parents:
        for row in rows:
            check()
            view = functions["erase_channels"](row["agents"], row["matrix"], q="full",
                      agent_valid_mask=row["agent_valid_mask"], map_valid_mask=row["map_valid_mask"])
            summaries = functions["observation_features"](view)
            for level in values:
                values[level].append(summaries[level])
            ids.append(row["record_id"])
    require(ids, "K input role is empty")
    require(len(set(ids)) == len(ids), "duplicate input record ID")
    order = sorted(range(len(ids)), key=ids.__getitem__)
    return {level: np.stack(items)[order] for level, items in values.items()}, [ids[i] for i in order]


def select_k(d0_parents, a_parents, source, check, functions=None):
    functions = feature_functions(source) if functions is None else functions
    (d0_raw, d0_ids), (a_raw, a_ids) = features(d0_parents, functions, check), features(a_parents, functions, check)
    d0, a, normalizers = {}, {}, {}
    for level in CANDIDATES:
        mean, scale = functions["_fit_normalizer"](d0_raw[level])
        d0[level], a[level] = (d0_raw[level] - mean) / scale, (a_raw[level] - mean) / scale
        normalizers[level] = {"mean": mean.tolist(), "scale": scale.tolist()}
    d0_parent = np.array(["root"] * len(d0_ids), dtype=object)
    a_parent = np.array(["root"] * len(a_ids), dtype=object)
    parents, levels, hierarchy, values = ["root"], {}, {}, {"n_min": 30}
    assignments = {"D0": {}, "A": {}}
    for level, candidates in CANDIDATES.items():
        report, (centers, d_labels, a_labels) = select_level(
            d0[level], a[level], d0_parent, a_parent, parents, candidates, check)
        levels[level] = report
        if not report["valid"]:
            return {"status": "BLOCKED_MINIMUM_CANDIDATE_INVALID", "blocked_level": level,
                    "levels": levels, "normalizers": normalizers, "hierarchy": hierarchy,
                    "partial_values": values, "assignments": assignments}
        values["K_" + level] = report["chosen_K"]
        hierarchy[level] = {parent: array.tolist() for parent, array in centers.items()}
        for prior, labels in ((d0_parent, d_labels), (a_parent, a_labels)):
            for parent, (indices, local) in labels.items():
                prior[indices] = [parent + "/" + str(int(label)) for label in local]
        parents = [parent + "/" + str(i) for parent in parents for i in range(report["chosen_K"])]
        for role, ids, labels in (("D0", d0_ids, d0_parent), ("A", a_ids, a_parent)):
            assignments[role][level] = dict(zip(ids, labels.tolist()))
    return {"status": "SELECTED_PENDING_USER_FREEZE", "values": values, "levels": levels,
            "normalizers": normalizers, "hierarchy": hierarchy, "assignments": assignments,
            "all_parents_stable_claimed": False, "representative_seed": 0, "actual_K_frozen": False}
