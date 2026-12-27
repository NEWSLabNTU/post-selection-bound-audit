"""PC-only terminal column check for the two existing synthetic CV branches.
Consumes only the original directed joint in memory and emits no point estimates.
"""
from k6_projection_r2 import require, MODEL, SEEDS, VIEW, FIELDS


def inspect_directed(products, report, expected):
    import paper1309
    require(report["scope"].startswith("K6 synthetic outcomes only."))
    require(tuple(p["seed"] for p in products) == SEEDS and report["model"] == MODEL)
    pin = products[0]["binding"]
    require(all(p["model"] == MODEL and p["scope"] == "E9" and p["binding"] == pin
                and p["W3_status"] == "pending" for p in products))
    require(expected in (SEEDS[:1], SEEDS[:2]))
    require(tuple(p["seed"] for p in products if p["gate"]["pass"]) == expected)
    require(tuple(report["passing"]) == expected and report["gates"] == [p["gate"] for p in products])
    recipient = paper1309.PaperSummary(pin, MODEL)
    require(recipient(pin, paper1309.build(report, report["_private_decomp"])))
    members = [(s,) for s in expected] + ([expected] if len(expected) == 2 else [])
    keys = [(m, field) for m in members for field in FIELDS]
    points = {}
    for m in members:
        src = report if len(m)>1 else report["per_seed"][str(m[0])]
        for name in ("W2", "W4"):
            points[m, name] = src["views"][VIEW][name]["point"]

    def compare(rows):
        require([(r[5], r[7]) for r in rows] == keys)
        for row in rows:
            k = row[5], row[7]
            if k in points:
                require(row[8] == points[k])

    rows = recipient.rows
    compare(rows)
    # Keep the original report fault in Coverage intact. Change just one field
    # at the final projection in this separate guard. Do not infer power on ties.
    m = members[-1]
    evidence = "not_separated"
    if points[m, "W4"] != points[m, "W2"]:
        i = keys.index((m,"W2"))
        bad = list(rows)
        bad[i] = (*rows[i][:8], points[m,"W4"], *rows[i][9:])
        try:
            compare(bad)
        except ValueError as e:
            if e.args != ("K6 projection mismatch",):
                raise
            evidence = "rejected"
        else:
            raise ValueError("terminal column fault accepted")
    return dict(passing=expected, rows=len(rows), last_member=m, W2_fault=evidence)
