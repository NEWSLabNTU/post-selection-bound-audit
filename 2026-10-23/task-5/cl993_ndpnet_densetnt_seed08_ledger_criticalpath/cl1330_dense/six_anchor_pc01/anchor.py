"""In-memory candidate. Caller owns authorization, authenticated pins, custody and I/O.
No file paths, transport, registration, scoring or table export.
"""
from dataclasses import dataclass
from hashlib import sha256
from hmac import compare_digest
import json
import math
import re
import struct

ATTEMPT = "DenseTNT-CL1330-T1-a01"
SEEDS = (20261006, 20261007, 20261008)
GROUPS = tuple(("seed", (s,)) for s in SEEDS) + (("joint", SEEDS),)
MODEL, VIEW, UNIT = "DenseTNT", "F0-29", "mm"
LABEL = "3 of three registered seeds pass"
SCOPE = "T1 original input only. A04 noise and curves separated under T1-T4. No such reads here."
ORDER = ("B", "W3", "B_minus_W3", "W4", "N6_S0", "W2", "W1", "S_S0")
LABELS = ("B", "W3", "B-W3", "W4", "B+W4", "W2", "W1", "B+W1")
FIELDS = ("C_eval", "N6", "S", "W1", "W2", "W4")
TAGS = ("B", "N6_S0", "S_S0", "W1", "W2", "W4")


class Hold(ValueError):
    """Only the static field name is suitable for returning."""


def _need(ok, field):
    if not ok:
        raise Hold(field)


def _pin(h, field):
    _need(type(h) is str and re.fullmatch("[0-9a-f]{64}", h) and int(h, 16), field)


def _wire(obj):
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, allow_nan=False).encode("utf8")


def _sha(raw):
    return sha256(raw).hexdigest()


def _decode(raw, field):
    _need(type(raw) is bytes, field)
    def unique(pairs):
        result = dict(pairs)
        _need(len(result) == len(pairs), field)
        return result
    def invalid(_):
        raise Hold(field)
    obj = json.loads(raw.decode("utf8"), object_pairs_hook=unique, parse_constant=invalid)
    _need(type(obj) is dict, field)
    return obj


@dataclass(frozen=True)
class Pins:
    # From the prior authenticated administrative handoff, never from data under test.
    receipt: str
    complete: str
    go: str
    reader: str
    config: str

    def ordered(self):
        for name in ("receipt", "complete", "go", "reader", "config"):
            _pin(getattr(self, name), name)
        return [self.receipt, self.complete, self.go, self.reader, self.config]


@dataclass(frozen=True)
class Closed:
    # Custodian projection for one exact closed-<seed> and its prior verified marker.
    attempt: str
    grant: str
    config: str
    stage: str
    body: str
    done: bool


def _bits(value, field):
    # Both original producers explicitly emit Python floats.
    _need(type(value) is float and math.isfinite(value), field)
    return struct.pack(">d", value).hex()


def _digest(pins, blocks):
    _need(len(blocks) == len(GROUPS), "groups")
    data = ["DT-T1-six-v1", ATTEMPT, pins.ordered(), MODEL, VIEW, UNIT, list(FIELDS),
            [[kind, list(ids), [_bits(values[f], f) for f in FIELDS]]
             for (kind, ids), values in zip(GROUPS, blocks)]]
    return _sha(json.dumps(data, ensure_ascii=True, separators=(",", ":"),
                           allow_nan=False).encode("ascii"))


def _pc(raw, pins):
    pins.ordered()
    _need(type(raw) is bytes and _sha(raw) == pins.receipt, "receipt")
    doc = _decode(raw, "receipt")
    _need(_wire(doc) == raw, "receipt")
    rc, ret, detach = doc["exit"], doc["returned"], doc["detach"]
    _need(doc["status"] == "closed" and type(rc["rc"]) is int and rc["rc"] == 0, "exit")
    _need(ret["release"] is False and ret["stage"] == "241" and
          ret["receipt"] == pins.complete and rc["returned"] == _sha(_wire(ret)), "returned")
    _need(rc["pid"] == ret["parent"] == detach["pid"] and
          detach["reader"] == pins.reader and detach["go"] == pins.go, "detach")
    paper = doc["paper"]
    _need(type(paper.get("supplement")) is dict, "supplement")
    main = paper["primary"]
    _need(_wire(main["passing"]) == _wire(SEEDS), "passing")
    rows = main["rows"]
    _need(type(rows) is list and len(rows) == 32, "rows")
    blocks = []
    for i, (kind, ids) in enumerate(GROUPS):
        by = {}
        for j, tag in enumerate(ORDER):
            label, row = rows[8*i+j]
            _need(label == LABELS[j] and type(row) is list and len(row) == 13 and
                  _wire(row[:6]) == _wire([MODEL, LABEL, VIEW, UNIT, kind, ids]) and
                  row[7] == tag, "row_identity")
            if tag in TAGS:
                by[tag] = row[8]
        blocks.append(dict(zip(FIELDS, (by[t] for t in TAGS))))
    return _digest(pins, blocks)


def _summary(doc):
    _need(doc["model"] == MODEL and doc["scope"] == SCOPE and
          doc["status"] == "joint" and doc["label"] == LABEL, "identity")
    _need(type(doc["n_passing"]) is int and doc["n_passing"] == 3 and
          _wire(doc["passing"]) == _wire(SEEDS) and len(doc["gates"]) == 3 and
          all(g["pass"] is True for g in doc["gates"]), "passing")
    per = doc["per_seed"]
    _need(set(per) == set(map(str, SEEDS)), "per_seed")
    blocks = []
    for group in [per[str(s)] for s in SEEDS] + [doc]:
        view = group["views"][VIEW]
        blocks.append({f: view[f]["point"] for f in FIELDS})
    return blocks


def _site(expected, pins, summary_raw, joint_raw, seed_raw, closed):
    pins.ordered()
    _pin(expected, "six_sha256")
    _need(type(seed_raw) in (list, tuple) and type(closed) in (list, tuple) and
          len(seed_raw) == len(closed) == 3, "count")
    joint = _decode(joint_raw, "joint")
    receipts = joint["receipts"]
    _need(set(receipts) == set(map(str, SEEDS)), "receipts")
    for s, raw, c in zip(SEEDS, seed_raw, closed):
        _need(type(c) is Closed and c.attempt == ATTEMPT and c.grant == pins.reader and
              c.config == pins.config and c.stage == "closed-" + str(s) and
              c.done is True, "closed_identity")
        _pin(c.body, "closed_body")
        _need(type(raw) is bytes and _sha(raw) == c.body == receipts[str(s)], "seed_sha256")
        doc = _decode(raw, "seed")
        _need(type(doc["seed"]) is int and doc["seed"] == s and doc["model"] == MODEL and
              doc["scope"] == "T1" and doc["binding"] == pins.config and
              doc["gate"]["pass"] is True, "seed_identity")
    a = _summary(joint)
    b = _summary(_decode(summary_raw, "restricted_summary"))
    for left, right in zip(a, b):
        for f in FIELDS:
            _need(_bits(left[f], f) == _bits(right[f], f), f)
    _need(compare_digest(_digest(pins, a), expected), "six_sha256")
    return True


def _guard(fn, *args):
    try:
        return fn(*args)
    except Hold:
        raise
    except Exception:
        raise Hold("schema") from None


def pc_digest(receipt_raw, pins):
    """Return one hex digest. The prior main and supplemental acceptance is external."""
    return _guard(_pc, receipt_raw, pins)


def match241(expected, pins, summary_raw, joint_raw, seed_raw, closed):
    """Return True or raise Hold(field). Never publish exceptions or raw locals."""
    return _guard(_site, expected, pins, summary_raw, joint_raw, seed_raw, closed)
