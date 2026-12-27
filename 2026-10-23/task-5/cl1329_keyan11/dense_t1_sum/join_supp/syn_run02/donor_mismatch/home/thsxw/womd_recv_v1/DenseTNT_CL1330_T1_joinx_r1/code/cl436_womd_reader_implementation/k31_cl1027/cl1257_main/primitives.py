"""Shared R9 input primitives. Verbatim CL1084 ledger.py and reader_r2.py blocks."""
import json,math
from pathlib import Path
from types import SimpleNamespace
from dataclasses import dataclass
import numpy as np
import hashlib
common=SimpleNamespace(SEEDS=(20261006,20261007,20261008))
K=31

def need(condition, reason):
    if not condition:
        raise ValueError(reason)

def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for b in iter(lambda:stream.read(1024*1024),b""):
            h.update(b)
    return h.hexdigest()

def roster(native, cache):
    with cache.open(encoding="utf8") as f:
        c = [json.loads(x) for x in f]
    by = {m["window_id"]:m for m in c}
    with native.open(encoding="utf8") as f:
        a = [json.loads(x) for x in f]
    need(len(by)==len(c)==len(a)==len(set(x["window_id"] for x in a))>0, "coverage")
    out = {}
    for row in a:
        w = row["window_id"]
        m = by[w]
        need(row["scenario_id"]==m["scenario_id"]==w and m["status"]=="cached", "cache join")
        slots, outside = row["roster"],row["outside"]
        n,L = len(slots)-1,len(outside)
        need(K==31 and 0<=n<=K and (not L or n==K) and row["actions"]==1+2*n+K*L, "K31")
        need(row["sdc_id"]==slots[0] and row["anchor"]==20 and len(set(slots+outside))==1+n+L
             and all(type(i) is int for i in slots+outside), "physical identity")
        need(len(row["pose"])==3 and np.isfinite(row["pose"]).all(), "pose")
        idx = m["superset_index"]
        need(type(idx) is int and idx>=0, "index")
        out[w]=dict(id=w,index_number=idx,slots=slots,outside=outside,origin=row["pose"][:2],
                    heading=row["pose"][2],actions=row["actions"])
    need(len(set(x["index_number"] for x in out.values()))==len(out), "duplicate index")
    for u,w in enumerate(sorted(out,key=lambda x:x.encode())):
        out[w]["lexical"]=u
    return out


def physical(r):
    slots, outside = r["slots"],r["outside"]
    yield ("S0",-1,-1),"S0",slots,None,None
    for kind in ("D","R","O"):
        for i in range(1,len(slots)):
            prefix=slots[:i]+slots[i+1:]
            if kind=="R":
                for j,actor in enumerate(outside):
                    yield (kind,i,j),f"R:{i}:{j}",prefix+[actor],slots[i],actor
            elif kind=="D":
                yield (kind,i,-1),f"D:{i}",prefix,slots[i],None
            else:
                yield (kind,i,-1),f"O:{i}",prefix+[slots[i]],slots[i],slots[i]


@dataclass(frozen=True)
class Model:
    slots: int
    adapter: str
    modes: int
    site: str
    features: tuple
    order: bool
    seeds: tuple = common.SEEDS

MODELS = {"DenseTNT": Model(31,"sqlite",6,"S6",("geometry","log"),True),
          "NDPNet": Model(31,"sqlite",6,"S5",("geometry","sigmoid"),True)}

def require(valid, reason):
    if not valid:
        raise ValueError(reason)


def encode(obj):
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, allow_nan=False).encode("utf8")


def sha(data):
    return hashlib.sha256(data).hexdigest()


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


@dataclass(frozen=True)
class Inputs:
    roster: list
    predictions: object
    train: object
    checkpoint: str


def finite(value, shape):
    a = np.array(value, dtype=float, copy=True)
    require(a.shape == shape and np.isfinite(a).all(), "nonfinite or shape")
    return a


def prepare_scene(meta, rows, model):
    expected = list(menu(meta["slots"], meta["outside"], model))
    angle = meta["heading"] if model.adapter == "sqlite" else 0.
    c, s = math.cos(angle), math.sin(angle)
    rot = np.array([[c, -s], [s, c]])
    origin = meta["origin"] if model.adapter == "sqlite" else np.zeros(2)
    checked = []
    for pos, (key, xy, scores, top) in enumerate(rows):
        require(pos < len(expected) and key == expected[pos], "menu identity")
        xy = finite(xy, (model.modes, 30, 2))
        scores = finite(scores, (model.modes,))
        require(isinstance(top, (int, np.integer)) and not isinstance(top, bool)
                and top == int(scores.argmax()), "top1")
        if model.adapter == "wf":
            require(scores.min() >= 0 and abs(scores.sum()-1) <= 1e-6, "probability sum")
        if "sigmoid" in model.features:
            require(scores.min() >= 0 and scores.max() <= 1 and scores.sum() > 0, "sigmoid")
        if pos == 0:
            native = (xy - origin) @ rot
            X = {v: finite(features(meta, native, scores, v), (29 if v == "geometry" else 36,))
                 for v in model.features}
        checked.append((key, xy, scores, int(top)))
    require(len(checked) == len(expected), "incomplete menu")
    return checked, origin, rot, native, X




def fold(key):
    return int(sha(("womd-fold-v1|"+key).encode()),16)%5
