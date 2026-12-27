"""PC proposal for an in-memory K6 arithmetic check, after Check.joint only.
No IO, runtime activation, T1 receiver or authority. Never return table values.
The caller must bind the same approved modules as the reader before use.
"""
import csv
from io import StringIO
from math import isfinite

SEEDS = (20261006, 20261007, 20261008)
VIEW = "F0-29"
MODEL = "NDPNet"
FIELDS = ("B", "W3", "W4", "N6_S0", "W2", "W1", "S_S0", "B_minus_W3")


def require(value):
    if not value:
        raise ValueError("K6 projection mismatch")


def check_columns(header, rows, core):
    require(len(header) == len(set(header)) == 33 and len(rows) == len(core))
    for r, (members, w2) in zip(rows, core.items()):
        require(len(r) == len(header))
        member = "mean" if len(members) > 1 else str(members[0])
        require(r[:3] == [MODEL, "WOMD", member])
        require(isfinite(w2) and float(r[3]) == w2)
        require(r[-1] == "same_read" or r[-1].startswith("absent:"))


def inspect_joint(verifier, products, joint):
    """Only with the in-scope synthetic products that just passed the oracle.
    No reuse of a T1 capability. A future host must retain missing evidence.
    """
    require(verifier.runtime.scope == "E9" and verifier.finished)
    require(tuple(verifier.checked) == tuple((s, v) for s in SEEDS for v in verifier.main.VIEWS))
    require(joint["model"] == MODEL and joint["scope"].startswith("K6 synthetic outcomes only."))
    require(tuple(p["seed"] for p in products) == SEEDS)
    require(all(p["scope"] == "E9" and p["model"] == MODEL and p["binding"] == verifier.pin
                and p["W3_status"] == "pending" for p in products))
    require(joint["gates"] == [p["gate"] for p in products])
    passing = tuple(p["seed"] for p in products if p["gate"]["pass"])
    require(tuple(joint["passing"]) == passing)
    # Keep every source and T1-only gate intact. Only call the common pure arithmetic.
    import paper1309
    verifier.main.align(MODEL, products)
    key = tuple((r["id"], r["index"], r["fold"]) for r in products[0]["scenes"])
    require(len(key) == len({k[0] for k in key}) > 0)
    require(tuple(k[0] for k in key) == tuple(w for w, ok in products[0]["census"] if ok))
    require(all(tuple((r["id"], r["index"], r["fold"]) for r in p["scenes"]) == key
                for p in products))
    sink = paper1309.PaperSummary(verifier.pin, MODEL)
    require(sink(verifier.pin, paper1309.build(joint, joint["_private_decomp"])) is True)
    members = [(s,) for s in passing] + ([passing] if len(passing) >= 2 else [])
    require([(r[5], r[7]) for r in sink.rows] == [(m, k) for m in members for k in FIELDS])
    for row in sink.rows:
        require((row[0], row[2], row[3]) == (MODEL, VIEW, "mm"))
        if row[7] in ("W3", "B_minus_W3"):
            require(row[8:12] == (None,) * 4 and row[12] == "training unavailable")
    core = {r[5]: r[8] for r in sink.rows if r[7] == "W2"}
    require(list(core) == members)
    # Every displayed W2 is already compared to the oracle in Check.joint.
    for group in members:
        ref = joint if len(group) > 1 else joint["per_seed"][str(group[0])]
        require(core[group] == ref["views"][VIEW]["W2"]["point"])
    primary = dict(group=verifier.group, scope="E9", passing=passing,
                   primary_rows=len(sink.rows), training="pending_control")
    try:
        state = _supplement(products, joint, passing, key, core)
    except Exception as exc:
        # Do not propagate exception text, source rows, or partial tables.
        state = dict(status="error", kind=type(exc).__name__)
    return dict(primary=primary, supplement=state)


def _supplement(products, joint, passing, key, core):
    import gain20, tables21, tables29, paper23, paper24, paper29
    streams, points = {}, {}
    fields = ("W1", "W4", "W2")
    for p in products:
        s = p["seed"]
        if s in passing:
            v = joint["per_seed"][str(s)]["views"][VIEW]
            streams[s] = [tuple(r[VIEW][k] for k in fields) for r in p["scenes"]]
            points[s] = tuple(v[k]["point"] for k in fields)
    base = gain20.collect(passing, streams, [1. / len(key)] * len(key), points, 1e-9)
    side = tables21.layout(MODEL, passing, base, {s: points[s][2] for s in passing})
    side["executed_mm"], side["executed_status"] = tables29.executed(side, products, joint, 1e-9)
    original = paper23.tsv(paper23.project(MODEL, side, core))
    candidate = paper29.safe(paper24.tabulate(original), MODEL, side)
    header, *rows = csv.reader(StringIO(candidate), delimiter="\t")
    require(tuple(header) == paper23.HEAD + paper24.EXTRA + paper29.SIGNED)
    check_columns(header, rows, core)
    # Record blank columns separately. An absent cell must not look like a verified value.
    missing = tuple((r[2], tuple(k for k, value in zip(header, r) if not value)) for r in rows)
    executed = tuple("same_read" if r[-1] == "same_read" else "absent" for r in rows)
    status = ("no_passing" if not passing else
              "incomplete" if "absent" in executed or any(c for _, c in missing) else "complete")
    return dict(status=status, supplement_rows=len(rows), columns=len(header),
                missing=missing, executed=executed)
