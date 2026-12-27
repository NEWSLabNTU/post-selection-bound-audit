"""Second summary: the windows by the size of their first formal batch, the last batches of long action lists, and the two windows measured again (TWO). usage: python -I -B sum_more.py PAD.txt SEND_TWO.txt"""
import json, sys
from pathlib import Path
rows = [(x.split(" ", 1)[0], json.loads(x.split(" ", 1)[1])) for x in Path(sys.argv[1]).read_text().splitlines()]
Z = [d for k, d in rows if k == "ZERO" and d["n1_rows"]]
zero = lambda q: q["six_m"] == 0 and q["all64_m"] == 0
low, high = [d for d in Z if d["first_formal_batch"] < 96], [d for d in Z if d["first_formal_batch"] >= 96]
assert all(d["n1_rows"] < 96 and d["last_batch"] == d["n1_rows"] for d in low)
print("RULE first formal batch of at least 96 rows, filled to 128: trajectories of the zero rows equal to S0 in %d of %d windows" % (sum(zero(d["at_128"]) for d in high), len(high)))
print("RULE first formal batch below 96 rows, left as registered: trajectories equal to S0 in %d of %d windows, largest probability difference %.1e" % (sum(zero(d["at_last_size"]) for d in low), len(low), max(d["at_last_size"]["prob"] for d in low)))
for name in ("formal", "n2"):
    q = [d for k, d in rows if k == "LIST" and d["kind"] == name and d["n_actions"] > 128]
    print("LONG_LIST %s: windows of more than 128 actions %d, rows %d, stored against filled: batches above 1e-3 m %d, largest six modes %.6f m, rows with another Top-1 %d"
          % (name, len(q), sum(d["rows"] for d in q), sum(d["stored_against_a"]["six_m"] > 1e-3 for d in q), max(d["stored_against_a"]["six_m"] for d in q), sum(d["stored_against_a"]["top1_differs"] for d in q)))
t = [d for k, d in rows if k == "COUNT"][0]
print("LONG_LIST windows of more than 128 actions in one seed: %d" % (t["windows_with_n1"] - t["windows_with_n1_and_first_formal_batch_below_128"]))
two = [json.loads(x[4:]) for x in Path(sys.argv[2]).read_text(encoding="utf-8").splitlines() if x.startswith("TWO ")]
bad = [d for d in two if d["b_against_a"]["all64_m"] > 0 or d["c_against_a"]["all64_m"] > 0]
print("TWO rows %d, not the same with other companions %d, all of them the unchanged scene S0: %s, largest six modes %.6f m, Top-1 differs %d ; position in the batch matters in %d ; the same batch twice gives the same in %d of %d"
      % (len(two), len(bad), all(d["row"] == 0 for d in bad), max(d["b_against_a"]["six_m"] for d in bad), sum(d["b_against_a"]["top1_differs"] for d in bad), sum(d["c_against_b"]["all64_m"] > 0 for d in two), sum(d["b_again_equal"] for d in two), len(two)))
P = [d for k, d in rows if k == "POS"]
print("POS_SHARE rows %d of %d N1 rows of one arm in the sampled windows" % (sum(d["rows"] for d in P) // 4, sum(d["n1_rows"] for d in Z)))
