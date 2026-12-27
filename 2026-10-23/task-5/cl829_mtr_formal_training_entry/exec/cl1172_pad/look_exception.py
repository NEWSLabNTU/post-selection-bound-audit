"""The LIST batches of PAD_241_01.txt whose rows are not the same with other companions at 128, and the sizes of their windows; the one POS and LIST batch with another Top-1. usage: python -I -B look_exception.py PAD.txt"""
import json, sys
from pathlib import Path
rows = [(x.split(" ", 1)[0], json.loads(x.split(" ", 1)[1])) for x in Path(sys.argv[1]).read_text().splitlines()]
for k, d in rows:
    if k in ("POS", "LIST") and not d["a_equals_b"] == d["a_equals_c"] == d["rows"]:
        print("NOT_ALONE", k, json.dumps(d, sort_keys=True))
bad = {d["ordinal"] for k, d in rows if k in ("POS", "LIST") and not d["a_equals_b"] == d["a_equals_c"] == d["rows"]}
for k, d in rows:
    if d.get("ordinal") in bad and k not in ("POS", "LIST"):
        print("SAME_WINDOW", k, json.dumps(d, sort_keys=True))
for k, d in rows:
    if k in ("POS", "LIST") and d["stored_against_a"]["top1_differs"]:
        print("TOP1", k, json.dumps(d, sort_keys=True))
small = [d for k, d in rows if k == "ZERO" and d.get("n1_rows") and d["first_formal_batch"] < 128]
for d in small:
    print("SMALL_FIRST", json.dumps(d, sort_keys=True))
L = [d for k, d in rows if k == "LIST" and d["n_actions"] <= 32]
print("LIST windows of at most 32 actions: batches", len(L), "above 1e-3 m", sum(d["stored_against_a"]["six_m"] > 1e-3 for d in L), "largest", max(d["stored_against_a"]["six_m"] for d in L))
for lo, hi in ((1, 32), (33, 64), (65, 95), (96, 111), (112, 127), (128, 128)):
    q = [d for k, d in rows if k in ("POS", "LIST") and lo <= d["rows"] <= hi]
    if q: print("TAIL %d to %d rows: batches %d, above 1e-3 m %d, any difference %d, largest six modes %.6f m" % (lo, hi, len(q), sum(d["stored_against_a"]["six_m"] > 1e-3 for d in q), sum(d["stored_against_a"]["six_m"] > 0 for d in q), max(d["stored_against_a"]["six_m"] for d in q)))
