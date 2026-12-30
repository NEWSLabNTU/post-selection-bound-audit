"""29L DenseTNT B, in-memory projected fields only. All input identities are fictitious.

No loader or receipt issuer. The independent roster, scope, raw R witnesses and
the history-only projection must be supplied separately. Never pass a mixed row.
"""
import json
from dataclasses import replace
from typing import NamedTuple
import dense_port as port
import history_d1 as hist
import summary_d1 as summary
import counts_e as counts
import route_h as route

# Route symbols identify the one synthetic fixture domain, not production tickets.
SCOPE = route.Scope("WOMD", "DenseTNT", "@formalB", "F0-29", "@B4order", "@K31pre")
CORE = {"ordered", "main_view", "all_windows", "full_pool", "history_only"}
NEED = route.require
TIMES = tuple((i - 20) / 10 for i in range(21))


class Witness(NamedTuple):
    key: str
    batch: str
    pairs: tuple


class Slice(NamedTuple):
    # Metadata projected from the original menu and its joined cache record.
    window_id: str
    scenario_id: str
    sdc_id: int
    anchor: int
    pose: tuple
    roster: tuple
    outside: tuple
    superset_index: int
    # Independently isolated K31 history. Inactive columns have been erased.
    past: dict
    # None = no complete witness, empty Witness.pairs = certified empty.
    swaps: object


def actor(i):
    NEED(type(i) is int, "actor-id")
    return "toy:o" + str(i)


def pose_tag(row):
    NEED(type(row.pose) is tuple and len(row.pose) == 3 and all(map(port.number, row.pose)), "pose")
    return "toy:pose:" + ",".join(float(x).hex() for x in row.pose)


def project_tracks(data, prefix, ids):
    matrix, masks = (data[prefix + s] for s in ("_obj_trajs", "_obj_trajs_mask"))
    slots = prefix == "s0"
    n = 32 if slots else len(ids)
    NEED(type(matrix) is tuple and type(masks) is tuple and
         len(matrix) == len(masks) == n and len(ids) <= n, "axis")
    tracks = []
    for j, (frames, valid) in enumerate(zip(matrix, masks)):
        NEED(type(frames) is tuple and type(valid) is tuple and len(frames) == len(valid) == 21
             and all(type(v) is bool for v in valid), "mask")
        ego = slots and j == 0
        samples = []
        for i, (frame, ok) in enumerate(zip(frames, valid)):
            NEED(type(frame) is tuple and len(frame) == 39, "width")
            # No unapproved columns or padded history are accepted by this projection.
            used = ((0, 1, 32, 33, 34) if ego else (0, 1, 32)) if ok else ()
            NEED(all(v is None or k in used for k, v in enumerate(frame)), "projected-only")
            if not ok:
                samples.append(None)
                continue
            NEED(port.number(frame[32]) and abs(frame[32] - TIMES[i]) <= 1e-10, "time-grid")
            if ego:
                NEED((frame[33] is None) == (frame[34] is None), "heading-pair")
                point = hist.from_cl162(frame[0], frame[1], frame[33], frame[34])
            else:
                point = frame[:2]
            samples.append(point)
        tracks.append(port.Track(actor(ids[j]) if j < len(ids) else None, valid, tuple(samples)))
    return tuple(tracks)


def project(row, proof, batch):
    NEED(type(row) is Slice and port.token(row.window_id) and row.scenario_id == row.window_id,
         "toy-window")
    slots, outside = row.roster, row.outside
    NEED(type(slots) is tuple and slots and type(outside) is tuple and
         type(row.anchor) is int and row.anchor == 20 and row.sdc_id == slots[0], "anchor")
    ego = actor(row.sdc_id)
    ref = port.Record(row.window_id, row.scenario_id, row.superset_index, ego, pose_tag(row),
                      tuple(map(actor, slots[1:])), tuple(map(actor, outside)))
    data = row.past
    NEED(type(data) is dict and set(data) == {"id","pose","N","L","origin","speed","history"}
         and data["id"] == row.window_id and data["pose"] == row.pose, "past-binding")
    NEED(type(data["N"]) is int and type(data["L"]) is int and
         (data["N"], data["L"]) == (len(slots)-1+len(outside),len(outside)), "pre-count")
    h = data["history"]
    NEED(type(h) is dict and set(h) == {"slot_ids","cand_ids","s0_obj_trajs",
         "s0_obj_trajs_mask","cand_obj_trajs","cand_obj_trajs_mask"}, "past-fields")
    NEED((h["slot_ids"], h["cand_ids"]) == (slots, outside)
         and all(type(k) is int for k in h["slot_ids"] + h["cand_ids"]), "pool-order")
    NEED(proof.anchor_source or data["speed"] is None, "unproved-speed")
    past = port.Past(data["origin"], "toy:past-only:0-20:m:rad:seconds:anchor-origin",
                     row.window_id, row.scenario_id, ego, ref.pose, TIMES,
                     project_tracks(h, "s0", slots), project_tracks(h, "cand", outside),
                     "toy:confirmed-K31-anchor-mps" if proof.anchor_source else None, data["speed"])
    swaps = None
    if row.swaps is not None:
        NEED(proof.legal_basis and type(row.swaps) is Witness and type(row.swaps.pairs) is tuple, "unproved-R")
        NEED((row.swaps.key, row.swaps.batch) == (row.window_id, batch), "witness-binding")
        actions = []
        for k, action in enumerate(row.swaps.pairs):
            NEED(type(action) is tuple and len(action) == 4 and bool(outside), "physical-R")
            label, consumed, old, new = action
            i, j = divmod(k, len(outside))
            NEED(i + 1 < len(slots) and label == f"R:{i+1}:{j}" and
                 (old,new) == (slots[i+1],outside[j]) and type(consumed) is tuple, "R-order")
            actions.append(port.Swap("R", actor(old), actor(new), tuple(map(actor, consumed))))
        swaps = tuple(actions)
    return ref, past, port.ActionSet(row.window_id,batch,True if swaps is not None else None,swaps)


def unpack(base, delta):
    """Use the 28H logical fields. Split coarse speed only, never add parent and children."""
    out = {}
    def group(prefix, part, coarse=None):
        for key in ("n", "pool_x_status", "speed_x_peak", "speed_x_peak_ge"):
            out[prefix + "." + key] = part[key]
        for name, metric in part["metrics"].items():
            key = prefix + ".metrics." + name
            if coarse is not None and name == "speed":
                out["count." + coarse] = counts.speed_vector(part)
                out[key + ".valid+q+speed_bins_share"] = {
                    k: metric[k] for k in ("valid","q","speed_bins_share")}
            else:
                out[key] = metric
    for name in route.SUPPORT:
        group(name, base[name])
    for i, axis in enumerate(route.COARSE):
        for status in route.STATUS[:2]:
            suffix = axis + "." + status
            group("by_womd_count." + suffix, base["by_womd_count"][i][status], suffix)
    NEED(delta["supports"] == list(route.STATUS) and delta["coarse_supports"] == list(route.STATUS[2:]),
         "status-axis")
    for axis_key, labels, targets, states in (
        ("coarse_no_unknown", counts.COARSE, route.COARSE, route.STATUS[2:]),
        ("inside_gt31", counts.FINE, route.FINE, route.STATUS)):
        items = delta["counts"][axis_key]
        NEED(tuple(item[0] for item in items) == labels, "count-axis")
        for axis, (_, vectors) in zip(targets, items):
            NEED(len(vectors) == len(states), "support-axis")
            for status, vector in zip(states, vectors):
                out["count." + axis + "." + status] = vector
    return out


def connect(proof, authority, rows, offers=()):
    """Return aggregate-only bytes. Fields awaiting evidence are never replaced by zeros."""
    missing = set(route.absent(proof))
    routes = route.catalog(SCOPE)
    if missing & CORE:
        route.choose(SCOPE, proof, offers)  # still reject a foreign offer
        return counts.canonical({"state":"no-input","gaps":sorted(missing)})
    NEED(type(authority) is port.Authority and authority.fixture == "toy:A04:DenseTNT", "fixture")
    NEED(type(rows) is tuple and rows, "all-windows")
    native, past, swaps = zip(*(project(x,proof,authority.batch) for x in rows))
    ready = port.adapt(authority, native, past, swaps)
    c, history, menus = ready.common()
    # Cross the original, evaluation and lexical coordinates only at the certified join.
    NEED(tuple((r.key, p.superset_index, p.lexical) for r,p in zip(c.ordered, ready.positions))
         == authority.evaluated, "join-order")
    unknown = sum(m.legal is None for m in menus)
    missing_speed = sum(w.anchor_mps is None for w in history)
    effective = replace(proof, legal_basis=proof.legal_basis and unknown == 0)
    choice = route.choose(SCOPE, effective, offers)
    reused = {key for key,_,_ in choice.reuse}
    pending = dict(choice.pending)
    gaps = set(choice.gaps)
    for key, _, required in routes.values():
        missing_fields = gaps.intersection(required)
        if missing_fields:
            pending[key] = tuple(sorted(set(pending.get(key, ())) | missing_fields))
    todo = set(choice.missing) - pending.keys()
    result = {"state":"aggregate", "gaps":sorted(gaps), "reuse":sorted(reused), "pending":pending,
              "absent_windows":{"qualification":unknown,"anchor_mps":missing_speed}, "new":{}}
    if todo:
        base = summary.report(c, history, menus)
        delta = json.loads(counts.increment(c, history, menus, base))
        fields = unpack(base, delta)
        NEED(set(fields) == {key for key,_,_ in routes.values()}, "catalog")
        result["axes"] = {k:base[k] for k in ("domain","model","quantile_percent","acc_ge",
            "dist_le","speed_edges","near_lt","status_order","count_axis","distance_definition")}
        result["axes"].update({k:delta[k] for k in ("unit","pool","anchor_mps","supports")})
        result["new"] = {k:fields[k] for k in todo}
        if unknown:
            # Counts of directly observed statuses only. No implied complete eligible series.
            result["observed_status_only"] = base["all"]["pool_x_status"]
    NEED(reused.isdisjoint(pending) and reused.isdisjoint(todo) and
         len(reused)+len(pending)+len(todo) == len(routes), "partition")
    return counts.canonical(result)
