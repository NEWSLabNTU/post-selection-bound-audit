"""WF WOMD P12. No path opener, CLI, model loader, scoring code or fallback.
The calling custodian owns authorization, object identity and the single buffer.
The keys below are logical member IDs, never filesystem paths supplied by a shard.
"""
from dataclasses import dataclass
from hashlib import sha256
from io import BytesIO
import json
import math
import re
import zipfile

import numpy as np

SEEDS = ("20261006", "20261007", "20261008")
# Digest of [original first-read F pin, physical.CI, deep WF_LEDGERS].
CODE_LOCK = "9dfc84d23782b6098ca5df21d269168131eec270262bfcdf057ff128bf53fefd"
HEX = re.compile("[0-9a-f]{64}")
AGENT = ("obj_trajs", "obj_trajs_mask", "obj_trajs_pos", "obj_trajs_last_pos")
MAP = ("map_polylines", "map_polylines_mask", "track_index_to_predict")
HIST = tuple(tag + k for tag in ("s0_", "cand_") for k in AGENT) + MAP
PRED = ("trajectory", "probability", "top1")
BASE = "window_id key vehicle_day slot_ids candidate_ids shard_sha256"
ACTION = "kind slot candidate object_id candidate_id"
ORIGIN = "h5_sha256 window_manifest_sha256 projection_sha256 source_sha256"


class Hold(ValueError):
    """Only a fixed reason may cross this boundary."""


def need(test, reason):
    if not test:
        raise Hold(reason)


def uid(value):
    return type(value) is str and bool(value) and not any(0xD800 <= ord(c) <= 0xDFFF for c in value)


def pin(value):
    return type(value) is str and HEX.fullmatch(value) is not None


def exact(row, keys, code):
    need(type(row) is dict and row.keys() == set(keys.split()), code)


def canon(value, ascii_only=False):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=ascii_only,
                      allow_nan=False).encode("utf-8")


def sha(raw):
    return sha256(raw).hexdigest()


def reject_number(_):
    raise Hold("JSON_NUMBER")


def real(s):
    v = float(s)
    need(math.isfinite(v), "JSON_NUMBER")
    return v


def unique(pairs):
    result = dict(pairs)
    need(len(result) == len(pairs), "JSON_DUPLICATE")
    return result


@dataclass(frozen=True, repr=False)
class Bound:
    """Values supplied by an independently authenticated original-domain parent.

    population: tuple of (superset_index, sid, source_sdc, anchor, excluded).
    exclusions: tuple of (index,sid) already matched to the original events/build.
    ledger_dirs: absolute ledger origins in SEEDS order, used for comparison only.
    roster_pin: first-read roster digest or an independently attested equivalent.
    """
    f_pin: str
    cache_pin: str
    ledger_dirs: tuple
    population: tuple
    exclusions: tuple
    roster_pin: str


class Members:
    """Every read needs prior positive evidence for this complete original object.
    parent.prove_member(role, logical_id, expected_sha) must establish exact membership,
    full-object label freedom, source and stable identity BEFORE read_once.
    """
    def __init__(self, b, parent, code_lock):
        need(type(b) is Bound and type(b.ledger_dirs) is tuple and len(b.ledger_dirs) == 3
             and all(uid(x) and x.endswith("/ledger") for x in b.ledger_dirs)
             and len(set(b.ledger_dirs)) == 3 and all(map(pin, (b.f_pin, b.cache_pin, b.roster_pin))),
             "BINDING")
        roots = dict(zip(SEEDS, b.ledger_dirs))
        need(sha(canon([b.f_pin, b.cache_pin, roots], True)) == code_lock, "ORIGINAL_BINDING")
        need(parent.attest_originals(b) is True, "ORIGINAL_AUTHORITY")
        self.parent = parent
        self.used = set()

    def _bytes(self, role, name, h):
        need(pin(h), "MEMBER_PIN")
        need(name not in self.used, "MEMBER_REPEAT")
        self.used.add(name)
        need(self.parent.prove_member(role, name, h) is True, "WHOLE_MEMBER_DENIED")
        raw = self.parent.read_once(role, name, h)
        need(type(raw) is bytes and sha(raw) == h, "MEMBER_DIGEST")
        return raw

    def document(self, role, name, h):
        fixed = {"F.json": "configuration", "cache/INDEX.json": "history-index"}
        for seed in SEEDS:
            fixed[seed + "/ledger/INDEX.json"] = "ledger-index"
            fixed[seed + "/ledger/HEADER.json"] = "ledger-header"
        need(name in fixed and fixed[name] == role, "MEMBER_ID")
        raw = self._bytes(role, name, h)
        return json.loads(raw.decode("utf-8"), object_pairs_hook=unique,
                          parse_constant=reject_number, parse_float=real)

    def arrays(self, seed, wid, h):
        need(pin(wid) and (seed is None or seed in SEEDS), "MEMBER_ID")
        if seed is None:
            role, name, fields = "history", "cache/" + wid + ".npz", HIST
        else:
            role, name, fields = "trajectory", seed + "/ledger/" + wid + ".npz", PRED
        raw = self._bytes(role, name, h)
        with zipfile.ZipFile(BytesIO(raw), "r") as z:
            items = z.infolist()
            need(len(items) == len(fields) and {x.filename for x in items} ==
                 {f + ".npy" for f in fields}, "NPZ_FIELDS")
            result = {}
            for k in fields:
                with z.open(k + ".npy", "r") as stream:
                    v = np.lib.format.read_array(stream, allow_pickle=False)
                    need(not stream.read(1) and not v.dtype.hasobject, "NPZ_BODY")
                    result[k] = v
            return result


def roster(b, counts):
    total, skipped, kept = counts[:3]
    need(type(b.population) is tuple and len(b.population) == total and
         type(b.exclusions) is tuple and len(b.exclusions) == skipped, "POPULATION")
    all_ids, keep, removed = [], [], set()
    for i, row in enumerate(b.population):
        need(type(row) is tuple and len(row) == 5, "IDENTITY_ROW")
        rank, sid, ego, anchor, omit = row
        need(type(rank) is int and i == rank and uid(sid) and uid(ego) and type(anchor) is int
             and anchor == 20 and type(omit) is bool, "IDENTITY_ROW")
        all_ids.append(sid)
        if omit:
            removed.add((i, sid))
        else:
            keep.append((sid, ego, i))
    need(all(type(e) is tuple and len(e) == 2 and type(e[0]) is int and uid(e[1])
             for e in b.exclusions), "EXCLUSIONS")
    need(len(set(all_ids)) == total and len(keep) == kept and set(b.exclusions) == removed,
         "EXCLUSIONS")
    lex = {sid: i for i, sid in enumerate(sorted(all_ids, key=str.encode))}
    return tuple((sid, ego, i, lex[sid]) for sid, ego, i in keep)


def menu(row):
    slots, out = row["slot_ids"], row["candidate_ids"]
    need(type(slots) is list and type(out) is list and len(slots) == 32, "SLOTS")
    live = [x for x in slots if x is not None]
    need(live and slots == live + [None] * (32 - len(live)) and all(map(uid, live + out))
         and len(set(live + out)) == len(live) + len(out) and
         (not out or len(live) == 32), "SLOTS")
    need(out == sorted(out, key=str.encode), "POOL_ORDER")
    m = len(live) - 1
    return (("S0", -1, -1, None, None),) + tuple(
        ("D", j, -1, live[j], None) for j in range(1, m + 1)) + tuple(
        ("R", j, k, live[j], x) for j in range(1, m + 1) for k, x in enumerate(out))


def history_index(io, b, population, counts):
    doc = io.document("history-index", "cache/INDEX.json", b.cache_pin)
    exact(doc, "schema K slots bindings windows", "CACHE_FIELDS")
    need(doc["schema"] == "cl787-history-v1" and type(doc["K"]) is type(doc["slots"]) is int
         and doc["K"] == 31 and doc["slots"] == 32, "CACHE_HEADER")
    exact(doc["bindings"], ORIGIN, "CACHE_PROVENANCE")
    need(all(map(pin, doc["bindings"].values())), "CACHE_PROVENANCE")
    windows = doc["windows"]
    need(type(windows) is list and len(windows) == counts[2], "CACHE_LENGTH")
    axis = tuple(x[0] for x in population)
    expected = sorted(axis, key=str.encode)
    egos = {x[0]: x[1] for x in population}
    positions, sums = {}, [0, 0, 0]
    for i, r in enumerate(windows):
        exact(r, BASE + " coverage history_sha256", "CACHE_ROW")
        k, sid = r["key"], r["vehicle_day"]
        exact(k, "recording_id anchor_us center_id", "KEY")
        need(sid == expected[i] and k["recording_id"] == sid and type(k["anchor_us"]) is int
             and r["window_id"] == sha(canon(k)) and r["coverage"] == "original", "CACHE_ORDER")
        need(pin(r["shard_sha256"]) and pin(r["history_sha256"]), "CACHE_SHA")
        menu(r)
        need(k["center_id"] == r["slot_ids"][0] == egos[sid], "EGO")
        positions[sid] = i
        m, n = sum(v is not None for v in r["slot_ids"]) - 1, len(r["candidate_ids"])
        sums[0] += m
        sums[1] += m*n
        sums[2] += n
    need(tuple(sums) == counts[3:], "ORIGINAL_TOTALS")
    store = tuple(positions[s] for s in axis)
    need(sha(canon([axis, [r[2] for r in population], [r[3] for r in population], store], True))
         == b.roster_pin, "ORIGINAL_ORDER")
    return windows, axis, store


def configuration(io, b):
    data = io.document("configuration", "F.json", b.f_pin)
    exact(data, " ".join(SEEDS), "F_SEEDS")
    for seed, root in zip(SEEDS, b.ledger_dirs):
        f = data[seed]
        need(type(f) is dict and set("seed batch path model cache code header".split()) <= f.keys(),
             "F_REQUIRED")
        need(type(f["seed"]) is int and f["seed"] == int(seed) and type(f["batch"]) is int
             and f["batch"] == 128 and f["cache"] == b.cache_pin and pin(f["code"])
             and uid(f["path"]) and f["path"] + "/ledger" == root, "F_ORIGIN")
        head = f["header"]
        need(type(head) is dict and all(pin(head.get("ledger/" + k + ".json"))
                                       for k in ("HEADER", "INDEX")), "F_HEADERS")
        model = f["model"]
        exact(model, "model epoch checkpoint_sha256 config_sha256 source_sha256 device precision deterministic torch",
              "MODEL_FIELDS")
        need(model["model"] == "Wayformer" and type(model["epoch"]) is int and model["epoch"] == 150
             and model["precision"] == "float32/highest" and model["deterministic"] is True
             and uid(model["device"]) and uid(model["torch"]) and
             all(pin(model[k + "_sha256"]) for k in ("checkpoint", "config", "source")), "MODEL")
    return data


def index_for(io, seed, f, cache, first):
    prefix = seed + "/ledger/"
    hf = f["header"]
    head = io.document("ledger-header", prefix+"HEADER.json", hf["ledger/HEADER.json"])
    expected = dict(schema="cl787-ledger-v1", packing="formal", batch_size=128,
                    model=f["model"], cache_sha256=f["cache"], code_sha256=f["code"],
                    K=31, slots=32, store="full")
    need(canon(head) == canon(expected), "LEDGER_HEADER")
    index = io.document("ledger-index", prefix+"INDEX.json", hf["ledger/INDEX.json"])
    exact(index, "header_sha256 windows", "LEDGER_FIELDS")
    windows = index["windows"]
    need(index["header_sha256"] == hf["ledger/HEADER.json"] and type(windows) is list
         and len(windows) == len(cache), "INDEX_LINK")
    compact = []
    for i, row in enumerate(windows):
        exact(row, BASE + " actions input_sha256 batches", "LEDGER_ROW")
        c = cache[i]
        need(pin(row["shard_sha256"]) and all(row[a] == c[a] for a in
             ("window_id", "vehicle_day", "slot_ids", "candidate_ids"))
             and canon(row["key"]) == canon(c["key"]), "LEDGER_KEY")
        actions, pins, physical = row["actions"], row["input_sha256"], menu(c)
        n = len(physical)
        need(type(actions) is list and len(actions) == n, "ACTION_COUNT")
        for x, p in zip(actions, physical):
            exact(x, ACTION, "ACTION_FIELDS")
            need(type(x["slot"]) is type(x["candidate"]) is int and
                 (x["kind"], x["slot"], x["candidate"], x["object_id"], x["candidate_id"]) == p,
                 "ACTION_ORDER")
        need(canon(row["batches"]) == canon([[j, min(j+128, n)] for j in range(0, n, 128)]),
             "BATCH")
        need(type(pins) is list and len(pins) == n and all(map(pin, pins)), "INPUT_PINS")
        proof = (pins[0], sha(canon(pins)))
        if first is not None:
            need(proof == first[i][1], "SEED_INPUTS")
        compact.append((row["shard_sha256"], proof))
    return tuple(compact)


def array_hash(values):
    h = sha256()
    for key, v in sorted(values.items()):
        h.update(canon((key, v.dtype.str, v.shape)) + b"\n")
        h.update(v.tobytes(order="C"))
    return h.hexdigest()


def history(io, c, s0_pin):
    z = io.arrays(None, c["window_id"], c["shard_sha256"])
    s0 = {k: z["s0_" + k] for k in AGENT}
    pool = {k: z["cand_" + k] for k in AGENT}
    maps = {k: z[k] for k in MAP}
    a = len(c["candidate_ids"])
    for field, tail in zip(AGENT, ((21, 39), (21,), (21, 3), (3,))):
        p, q = s0[field], pool[field]
        need(p.shape == (32,)+tail and q.shape == (a,)+tail and p.dtype == q.dtype and
             (p.dtype == np.bool_ if field == AGENT[1] else p.dtype.kind == "f"), "HISTORY_SHAPE")
    m = sum(x is not None for x in c["slot_ids"])
    mask = s0[AGENT[1]]
    need(mask[0, 20] and mask[:m].any(axis=1).all() and not mask[m:].any()
         and pool[AGENT[1]].any(axis=1).all(), "HISTORY_MASK")
    road, rm, index = (maps[k] for k in MAP)
    need(road.shape == (384,30,29) and road.dtype.kind == "f" and rm.shape == (384,30)
         and rm.dtype == np.bool_ and index.shape == () and index.dtype.kind in "iu"
         and int(index) == 0, "MAP_SHAPE")
    combined = {prefix + k: v for prefix, group in (("s0/", s0), ("candidate/", pool),
                                                      ("map/", maps)) for k, v in group.items()}
    need(array_hash(combined) == c["history_sha256"], "HISTORY_HASH")
    need(sha(canon((c["slot_ids"], array_hash(s0), array_hash(maps)))) == s0_pin, "S0_HASH")
    return s0[AGENT[0]], mask
