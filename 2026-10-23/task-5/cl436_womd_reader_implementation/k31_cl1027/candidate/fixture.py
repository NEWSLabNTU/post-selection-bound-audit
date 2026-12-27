"""In-memory CL1027 fixtures. No real provider or production paths."""
import json
import sqlite3
import numpy as np
from reader import MODELS, menu, sql_rows, npz_rows, common

MARK = 86421.125


def roster(seed):
    # Gapped stored indices and deliberately non-lexical IDs, with six replaceable rows per fold.
    groups = [[] for _ in range(5)]
    i = 0
    while min(map(len, groups)) < 8:
        wid = "case-" + str(10000 - i)
        fold = common.fold_of(wid)
        if len(groups[fold]) < 8:
            groups[fold].append(wid)
        i += 1
    out = []
    for j in range(8):
        for f in range(5):
            idx = j * 5 + f
            L = 0 if j == 6 else (32 if idx == 0 else 1 + j % 3)
            rng = np.random.default_rng(4100 + idx)
            out.append(dict(id=groups[f][j], index_number=idx*3+2, slots=list(range(32 if L else 4)),
                            outside=list(range(100, 100+L)), checkpoint=f"synthetic-{seed}", heading=0.,
                            origin=np.array([MARK, 0.]), context=rng.normal(size=18), speed=1.0 + j,
                            cv=np.tile([MARK+8., 0.], (30, 1)), number=idx))
    return out[::-1]


class Source:
    synthetic = True
    identity = "cl1027-planted"
    def __init__(self, folder, fail=False):
        self.folder = folder
        self.calls = 0
        self.fail = fail

    def read(self, seed, wid):
        receipt = json.loads((self.folder / f"{seed}.access").read_bytes())
        assert receipt["purpose"] == "main" and receipt["seed"] == seed
        self.calls += 1
        if self.fail:
            raise RuntimeError("planted interruption")
        valid = np.ones(30, bool)
        if self.calls > 35:
            valid[0] = False
        return seed, wid, valid, np.tile([MARK, 0.], (30, 1))


def error(meta, seed, key):
    kind, i, j = key
    base = 2 + (seed-20261006)/8 + meta["number"]/64
    if kind == "R":
        return base + (16-i)/64 + j/1024
    if kind == "D":
        return base + i/64
    return base


def sql_fixture(meta, name, seed):
    db = sqlite3.connect(":memory:")
    try:
        db.execute("""CREATE TABLE predictions(model TEXT,seed INTEGER,checkpoint_sha256 TEXT,window_id TEXT,
            sdc_id INTEGER,anchor INTEGER,action TEXT,consumed_ids TEXT,outgoing INTEGER,incoming INTEGER,
            top_index INTEGER,xy60 BLOB,scores BLOB,PRIMARY KEY(window_id,action)) WITHOUT ROWID""")
        base = meta["slots"]
        for kind, i, j in reversed(list(menu(base, meta["outside"], MODELS[name]))):
            action = kind + (f":{i}" if i > 0 else "") + (f":{j}" if j >= 0 else "")
            used = list(base)
            old = used.pop(i) if i > 0 else None
            new = meta["outside"][j] if j >= 0 else (old if kind == "O" else None)
            if new is not None:
                used.append(new)
            xy = np.zeros((6, 60, 2), "<f8")
            xy[:, :, 0] = MARK + error(meta, seed, (kind, i, j))
            xy[0, :, 1] = 0.75
            xy[:, 30:] = 999.
            scores = np.array([.1, .9, .9, .2, .3, .4], "<f8")
            if name == "DenseTNT":
                scores = np.log(scores)
            db.execute("INSERT INTO predictions VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)",
                       (name, seed, meta["checkpoint"], meta["id"], 0, 20, action, json.dumps(used),
                        old, new, 1, xy.tobytes(), scores.tobytes()))
        yield from sql_rows(db, meta, name, seed)
    finally:
        db.close()


def npz_fixture(meta, name, seed):
    model = MODELS[name]
    slots = meta["slots"]
    keys = list(menu(slots, meta["outside"], model))
    n = len(keys)
    scores = np.zeros((n, model.modes), np.float32)
    scores[:, -1] = 1
    z = dict(top1=np.full(n, model.modes-1, np.int16))
    if name == "Wayformer":
        meta["index"] = dict(key=dict(recording_id=meta["id"], center_id=slots[0]),
            slot_ids=slots, candidate_ids=meta["outside"], actions=[
                dict(kind=k, slot=i, candidate=j, object_id=slots[i] if i >= 0 else None,
                     candidate_id=meta["outside"][j] if j >= 0 else None) for k, i, j in keys])
        z.update(trajectory=np.zeros((n, 6, 60, 5), np.float32), probability=scores)
        paths = z["trajectory"]
    else:
        side = dict(window_id=meta["id"], seed=seed, checkpoint_sha256=meta["checkpoint"],
                    slot_ids=slots, cand_ids=meta["outside"])
        z.update(side_json=np.frombuffer(json.dumps(side).encode(), np.uint8), probs=scores,
                 traj=np.zeros((n, 64, 30, 2), np.float32), kept_traj=np.ones((n, 6, 30, 2), np.float32),
                 a_type=[["S0","D","R"].index(k) for k,i,j in keys],
                 o_slot=[i for k,i,j in keys], i_index=[j for k,i,j in keys])
        paths = z["traj"]
    paths[:, -1, :, 0] = np.arange(n)[:, None] / 16
    return npz_rows(z, meta, name, seed)
