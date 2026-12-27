"""Summary of PAD.txt (pad_tail.py on 241) for CL1172 section 1 item 5. usage: python -I -B sum_pad.py PAD.txt ROWS_PER_S_FAST ROWS_PER_S_SLOW"""
import json
import sys
from pathlib import Path
rows = [(x.split(" ", 1)[0], json.loads(x.split(" ", 1)[1])) for x in Path(sys.argv[1]).read_text().splitlines()]
of = lambda k: [d for q, d in rows if q == k]
fast, slow = float(sys.argv[2]), float(sys.argv[3])
assert rows[-1][0] == "PAD_END"
Z = of("ZERO"); N = [d for d in Z if d["n1_rows"]]; big = [d for d in N if d["first_formal_batch"] == 128]; small = [d for d in N if d["first_formal_batch"] < 128]
eq = lambda q: sum(d["equal_rows_of_128"] == 128 for d in q)
print("PAD_ZERO windows with N1 rows %d, sampled windows %d" % (len(N), len(Z)))
print("PAD_ZERO first formal batch of 128: 128 zero rows equal S0 bit for bit in %d of %d windows" % (eq(big), len(big)))
print("PAD_ZERO first formal batch below 128: equal in %d of %d windows, sizes %s, largest six modes %s m" % (eq(small), len(small), sorted({d["first_formal_batch"] for d in small}), max([d["at_128"]["six_m"] for d in small], default=None)))
tail = [d for d in N if d["at_last_size"]]
print("PAD_ZERO at the registered last-batch size: %d windows, above 1e-3 m %d, above 1e-4 m %d, largest six modes %.6f m" % (len(tail), sum(d["at_last_size"]["six_m"] > 1e-3 for d in tail), sum(d["at_last_size"]["six_m"] > 1e-4 for d in tail), max(d["at_last_size"]["six_m"] for d in tail)))
full = of("FULL")
print("PAD_FULL reversed order of a full batch: %d of %d batches with all 128 rows the same bit for bit" % (sum(d["equal_rows_of_128"] == 128 for d in full), len(full)))


def line(name, q):
    own = sum(d["a_equals_b"] == d["a_equals_c"] == d["rows"] for d in q)
    print("PAD_%s last batches %d, rows %d: row depends on itself alone at 128 in %d of %d batches; stored against filled: six modes largest %.6f m, batches above 1e-3 m %d, above 1e-4 m %d, rows with another Top-1 %d, rows with other kept modes %d"
          % (name, len(q), sum(d["rows"] for d in q), own, len(q), max(d["stored_against_a"]["six_m"] for d in q), sum(d["stored_against_a"]["six_m"] > 1e-3 for d in q), sum(d["stored_against_a"]["six_m"] > 1e-4 for d in q),
             sum(d["stored_against_a"]["top1_differs"] for d in q), sum(d["stored_against_a"]["kept_differ"] for d in q)))


P = of("POS")
line("POS_ALL", P)
for k, a in sorted({(d["kind"], d["amplitude_m"]) for d in P}):
    line("POS_%s_%s" % (k, a), [d for d in P if (d["kind"], d["amplitude_m"]) == (k, a)])
for k in ("formal", "n2"):
    q = [d for d in of("LIST") if d["kind"] == k]
    line("LIST_" + k, q)
    line("LIST_%s_windows_with_N1" % k, [d for d in q if d["n_actions"] > 32])
t = of("COUNT")[0]
print("PAD_COUNT", json.dumps(t, sort_keys=True))
arms, ba, ro = 8, t["n1_last_batches"], t["n1_last_rows"]
for name, b, r in (("one arm of N1 or N1b of one seed", ba, ro), ("the eight positive N1 and N1b arms of three seeds", 24 * ba, 24 * ro), ("the zero arm N1 of three seeds", 3 * ba, 3 * ro), ("the N2 0.01 m arm of three seeds", 3 * t["list_last_batches"], 3 * t["list_last_rows"]), ("the formal action list of three seeds", 3 * t["list_last_batches"], 3 * t["list_last_rows"])):
    print("PAD_COST %s: last batches %d, rows to replace %d, rows forwarded with the fill %d, card hours %.2f to %.2f at %.0f and %.0f rows/s" % (name, b, r, 128 * b, 128 * b / fast / 3600, 128 * b / slow / 3600, fast, slow))
e = rows[-1][1]
print("PAD_SPEED %d batches of 128 in %.1f s: %.0f rows/s beside the twin" % (e["batches_128"], e["seconds_128"], 128 * e["batches_128"] / e["seconds_128"]))
