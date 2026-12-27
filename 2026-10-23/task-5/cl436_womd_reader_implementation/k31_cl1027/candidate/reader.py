"""CL1027 main scoring candidate. Only synthetic providers are enabled."""
from dataclasses import dataclass
from pathlib import Path
import hashlib
import json
import math
import os
import sys

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
DEV = ROOT.parent / "s12/records/cl885_candidate_and_A/candidate/dev35"
PC = ROOT.parents[1] / "cl829_mtr_formal_training_entry/exec/mtr_apply_20261212/r3/code"
sys.path[:0] = [str(DEV), str(DEV / "frozen"), str(DEV / "cl298"), str(PC)]
from womdr import draws, items18, common
import statistics_core
import cl253_core

@dataclass(frozen=True)
class Model:
    slots: int
    adapter: str
    modes: int
    site: str
    features: tuple
    order: bool
    seeds: tuple = common.SEEDS
    signed: bool = False

MODELS = {
    "AutoBot": Model(14, "dev35", 6, "S1", ("prob",), True),
    "NDPNet": Model(31, "sqlite", 6, "S5-draft", ("geometry", "sigmoid"), True),
    "DenseTNT": Model(31, "sqlite", 6, "S6-draft", ("geometry", "log"), True),
    "Wayformer": Model(31, "wf", 6, None, ("prob",), False),
    "MTR": Model(31, "queries", 64, None, (), False),
}


def require(valid, reason):
    if not valid:
        raise ValueError(reason)


def encode(obj):
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, allow_nan=False).encode("utf8")


def sha(data):
    return hashlib.sha256(data).hexdigest()


def publish(path, obj):
    data = encode(obj)
    with path.open("xb") as stream:
        stream.write(data)
        stream.flush()
        os.fsync(stream.fileno())
    return sha(data)


def menu(slots, outside, model):
    n = len(slots) - 1
    require(0 <= n <= model.slots and (not outside or n == model.slots), "occupancy")
    ids = slots + outside
    require(len(set(ids)) == len(ids) and None not in ids, "duplicate actor")
    yield "S0", -1, -1
    for i in range(1, n + 1):
        yield "D", i, -1
    for i in range(1, n + 1):
        for j in range(len(outside)):
            yield "R", i, j
    if model.order:
        for i in range(1, n + 1):
            yield "O", i, -1


def sql_rows(db, meta, model_name, seed):
    """Stream a window by physical action, independent of WITHOUT ROWID lexical order."""
    rows = {}
    slots, outside = meta["slots"], meta["outside"]
    for row in db.execute("SELECT * FROM predictions WHERE window_id=?", (meta["id"],)):
        m, s, ck, wid, ego, anchor, action, consumed, outgoing, incoming, top, xy, score = row
        require((m, s, ck, wid, ego, anchor) == (model_name, seed, meta["checkpoint"], meta["id"], slots[0], 20),
                "source identity")
        require(action not in rows, "duplicate action")
        rows[action] = (json.loads(consumed), outgoing, incoming, top, xy, score)
    for key in menu(slots, outside, MODELS[model_name]):
        kind, i, j = key
        action = ":".join(str(x) for x in key if x != -1)
        used, out, inc, top, xy, score = rows.pop(action)
        old = slots[i] if i >= 0 else None
        new = outside[j] if j >= 0 else (old if kind == "O" else None)
        expected = slots if i < 0 else slots[:i] + slots[i+1:]
        if new is not None:
            expected = expected + [new]
        require((out, inc, used) == (old, new, expected), "physical identity")
        yield key, np.frombuffer(xy, "<f8").reshape(6, 60, 2)[:, :30], np.frombuffer(score, "<f8"), top
    require(not rows, "extra actions")


def npz_rows(z, meta, model_name, seed):
    model = MODELS[model_name]
    slots, outside = meta["slots"], meta["outside"]
    keys = list(menu(slots, outside, model))
    if model.adapter == "wf":
        index = meta["index"]
        require(index["key"]["recording_id"] == meta["id"] and index["key"]["center_id"] == slots[0]
                and index["slot_ids"] == slots + [None] * (32 - len(slots))
                and index["candidate_ids"] == outside, "window identity")
        expected = [dict(kind=k, slot=i, candidate=j, object_id=slots[i] if i >= 0 else None,
                         candidate_id=outside[j] if j >= 0 else None) for k, i, j in keys]
        require(index["actions"] == expected, "physical identity")
        traj, score = z["trajectory"], z["probability"]
        require(traj.shape == (len(keys), 6, 60, 5), "wf shape")
    else:
        side = json.loads(z["side_json"].tobytes())
        require(side["window_id"] == meta["id"] and side["seed"] == seed
                and side["checkpoint_sha256"] == meta["checkpoint"]
                and side["slot_ids"] == slots + [None] * (32-len(slots))
                and side["cand_ids"] == outside, "query identity")
        require(list(zip(z["a_type"], z["o_slot"], z["i_index"])) ==
                [("S0 D R".split().index(k), i, j) for k, i, j in keys], "query actions")
        traj, score = z["traj"], z["probs"]
        require(traj.shape == (len(keys), 64, 30, 2), "query shape")
    top = z["top1"]
    require(score.shape == (len(keys), model.modes) and top.shape == (len(keys),), "scores")
    for a, key in enumerate(keys):
        yield key, traj[a, :, :30, :2], score[a], int(top[a])


def features(meta, paths, scores, view):
    k = int(scores.argmax())
    geom = np.r_[paths[k, [9, 19, 29]].ravel(), paths[:, 29].std(axis=0)]
    if view != "geometry":
        weights = scores.copy()
        if view == "log":
            weights = np.exp(weights - weights.max())
        require(weights.min() >= 0 and weights.sum() > 0, "bad weights")
        if view == "prob":
            require(abs(weights.sum() - 1) <= 1e-6, "probability sum")
        else:
            weights /= weights.sum()
        geom = np.r_[weights, weights[k] - np.sort(weights)[-2], geom]
    length = len(meta["outside"])
    require(len(meta["context"]) == 18, "context width")
    return np.r_[meta["context"], (len(meta["slots"])-1 + length)/100, length/100, meta["speed"], geom]


def score_scene(meta, rows, gt, model, ordinal):
    slots, outside = meta["slots"], meta["outside"]
    expected = list(menu(slots, outside, model))
    angle = meta["heading"] if model.adapter == "sqlite" else 0.
    c, s = math.cos(angle), math.sin(angle)
    rot = np.array([[c, -s], [s, c]])
    origin = meta["origin"] if model.adapter == "sqlite" else np.zeros(2)
    require(gt.shape == (30, 2) and np.isfinite(gt).all(), "label shape")
    ade, order, paths, kind = [], [], [], []
    for pos, (key, xy, scores, top) in enumerate(rows):
        require(pos < len(expected) and key == expected[pos], "menu identity")
        xy, scores = np.asarray(xy, float), np.asarray(scores, float)
        require(xy.shape == (model.modes, 30, 2) and scores.shape == (model.modes,)
                and np.isfinite(xy).all() and np.isfinite(scores).all() and top == int(scores.argmax()), "top1")
        J = float(1000 * np.linalg.norm(xy[top] - gt, axis=1).mean())
        if key[0] == "O":
            order.append(J)
            continue
        if pos == 0:
            native = (xy - origin) @ rot
            winning = top
            X = {v: features(meta, native, scores, v) for v in model.features}
        paths.append((xy[top] - origin) @ rot)
        kind.append(("S0", "D", "R").index(key[0]))
        ade.append(J)
    require(len(ade) + len(order) == len(expected), "incomplete menu")
    n, L = len(slots)-1, len(outside)
    D = (ade[0] - np.asarray(ade[n+1:])).reshape(model.slots, L)
    deletion = ade[0] - np.asarray(ade[1:n+1])
    best = max(0., float(D.max())) if L else 0.
    winner = None
    if best > 0:
        i, j = min(np.argwhere(D == best), key=lambda ij: (ij[0], str(outside[ij[1]]).encode()))
        winner = [int(i)+1, int(j)]
    cv = float(1000*np.linalg.norm(meta["cv"] - gt, axis=1).mean()) if meta["cv"] is not None else None
    base = dict(E=ade[0], H=best, Hdel=max(0., float(deletion.max())) if L else 0.,
                model_minus_CV=None if cv is None else ade[0]-cv, W=max(0., -float(D.min())) if L else 0.)
    base["Hcomb"] = max(best, base["Hdel"])
    base.update(statistics_core.additive(D, ordinal)[0])
    base.update(statistics_core.candidate_alignment(D, deletion, ordinal))
    public = dict(id=meta["id"], index=meta["index_number"], fold=common.fold_of(meta["id"]),
                  slots=slots, outside=outside, ade=ade, order_ade=order,
                  winner=winner, U32=base.get("alignment_abstain_U32"))
    action = dict(Y=np.array(paths), kind=np.array(kind), M6=native, k0=winning, row_offset=0)
    return public, base, action, X, (gt-origin) @ rot


def fit(rows, actions, targets, speeds, design, train):
    import adapters
    import cl243_core
    import cl259_core
    import cl298_core
    from cl162 import core
    from stand_in import scenario_agg
    from analysis_core import CorrectionTable

    folds = np.array([r["fold"] for r in rows])
    lengths = np.array([len(r["outside"]) for r in rows])
    ids = [r["id"] for r in rows]
    dev = adapters.womd_table(ids, folds, np.asarray(speeds), lengths, np.array([r["index"] for r in rows]))
    y0 = np.stack([a["Y"][0] for a in actions])
    acts = {i: a for i, a in enumerate(actions) if lengths[i]}
    donor = cl259_core.first_donor(cl243_core.stratum_p3(dev.v0), dev.day, dev.v0, ids, dev.repl)
    result = cl298_core.score_ext(dev, design, y0, y0-np.stack(targets), acts, donor, core, scenario_agg,
        lambda fold: folds != fold, strict_tables=True, workers=1, log=lambda _: None,
        external=CorrectionTable(*train) if train is not None else None, n6_1se_units=cl298_core.scenario_units)
    return result


def contrasts(c_eval, n6, selection, c_train=None):
    values = dict(W4=n6-c_eval, W2=selection-n6, W1=selection-c_eval)
    if c_train is not None:
        values["W3"] = c_train
    return values


def run_seed(folder, model_name, seed, roster, source, predictions, train=None):
    model = MODELS[model_name]
    if model.adapter == "dev35":
        from womdr.seed_main import run_seed as frozen
        return frozen(seed, roster, "standin", str(folder), hooks=source)
    require(seed in model.seeds and source.synthetic is True, "standin only")
    folder.mkdir(parents=True, exist_ok=True)
    for earlier in model.seeds[:model.seeds.index(seed)]:
        require((folder / f"{earlier}.complete").exists(), "seed order")
    identity = dict(model=model_name, seed=seed, purpose="main", source=source.identity)
    receipt = publish(folder / f"{seed}.access", identity)
    scenes, actions, bases, targets, speeds, designs, census = [], [], [], [], [], [], []
    ordered = sorted(roster, key=lambda m: m["index_number"])
    require(len({r["id"] for r in ordered}) == len({r["index_number"] for r in ordered}) == len(ordered), "roster")
    for meta in ordered:
        wid = meta["id"]
        label_seed, label_id, valid, gt = source.read(seed, wid)
        require((label_seed, label_id) == (seed, wid) and valid.shape == (30,) and valid.dtype == bool, "pairing")
        census.append([wid, bool(valid.all())])
        if not valid.all():
            continue
        public, base, act, X, target = score_scene(meta, predictions(meta), gt, model, len(scenes))
        scenes.append(public)
        bases.append(base)
        actions.append(act)
        targets.append(target)
        speeds.append(meta["speed"])
        designs.append(X)
    require(len(scenes) > common.SUPPRESS_AT, "small cohort")
    matrix = draws.build_matrix(len(scenes))
    stats = items18.cl197_bootstrap(bases, matrix[:common.PREFIX_ROWS])
    gate = items18.usability_gate(stats)
    for view in model.features:
        result = fit(scenes, actions, targets, speeds, np.stack([d[view] for d in designs]), train)
        for i, row in enumerate(scenes):
            row[view] = contrasts(float(result.baseline[i]), float(result.totals["N6|F0"][i]),
                                  float(result.totals["S|F0"][i]),
                                  None if train is None else float(result.external[i]))
    summary = {k: v if v.get("n", len(scenes)) > common.SUPPRESS_AT else {"n": v["n"]} for k, v in stats.items()}
    if gate["n"] <= common.SUPPRESS_AT:
        gate = dict(n=gate["n"], **{"pass": False})
    product = dict(**identity, receipt=receipt, gate=gate, census=census, scenes=scenes, summary=summary)
    digest = publish(folder / f"{seed}.json", product)
    publish(folder / f"{seed}.complete", dict(**identity, state="complete", digest=digest))


def joint(folder, model_name):
    model = MODELS[model_name]
    tables = []
    for seed in model.seeds:
        status = json.loads((folder / f"{seed}.complete").read_bytes())
        data = (folder / f"{seed}.json").read_bytes()
        doc = json.loads(data)
        require(status["state"] == "complete" and sha(data) == status["digest"], "incomplete")
        access = (folder / f"{seed}.access").read_bytes()
        require(sha(access) == doc["receipt"], "receipt")
        for item in (doc, status, json.loads(access)):
            require((item["model"], item["seed"], item["purpose"]) == (model_name, seed, "main"), "seed identity")
        def alignment(d):
            return [(r["id"], r["index"], r["fold"], r["slots"], r["outside"]) for r in d["scenes"]]
        if tables:
            require(alignment(doc) == alignment(tables[0]) and doc["census"] == tables[0]["census"], "scene order")
        tables.append(doc)
    passed = [d for d in tables if d["gate"]["pass"]]
    output = dict(passers=[d["seed"] for d in passed], views={})
    if len(passed) >= 2 and model.features:
        n = len(passed[0]["scenes"])
        delta = np.mean([[r["ade"][0] for r in d["scenes"]] for d in passed]) / 100
        output["delta_mm"] = float(delta)
        D = draws.Draws(draws.build_matrix(n))
        for view in model.features:
            results = {}
            for name in passed[0]["scenes"][0][view]:
                gain = np.mean([[r[view][name] for r in d["scenes"]] for d in passed], axis=0)
                means = draws.mean_draws(D, gain, common.TOTAL_ROWS)[0]
                band, _ = draws.strict_band(means, "A95")
                point = float(gain.mean())
                results[name] = dict(point=point, band=band, state=cl253_core.state(point, *band, delta) if band else None)
            output["views"][view] = results
    publish(folder / "joint.json", output)
    return output
